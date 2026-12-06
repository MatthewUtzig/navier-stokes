#!/usr/bin/env python3
"""ctypes integration test for the runtime-swappable Zig ring kernel."""
from __future__ import annotations

import ctypes
import json
import math
import sys


def python_reference(rt: float, rs: float, h: float, n: int) -> tuple[float, float]:
    radial = 0.0
    axial = 0.0
    for i in range(n):
        phi = 2.0 * math.pi * (i + 0.5) / n
        c = math.cos(phi)
        d2 = rt * rt + rs * rs - 2.0 * rt * rs * c + h * h
        inv_d3 = 1.0 / (d2 * math.sqrt(d2))
        radial += c * inv_d3
        axial += (rs - rt * c) * inv_d3
    scale = (2.0 * math.pi / n) / (4.0 * math.pi)
    return rs * h * radial * scale, rs * axial * scale


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: test_moana_ring_kernel_ctypes.py /path/to/libmoana_ring.so")
        return 2
    lib = ctypes.CDLL(sys.argv[1])
    lib.moana_abi_version.restype = ctypes.c_uint32
    lib.moana_ring_kernel.argtypes = [
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_uint32,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
    ]
    lib.moana_ring_kernel.restype = ctypes.c_int32
    assert lib.moana_abi_version() == 1

    n = 4096
    cases = ((1.0, 1.0, 2.0), (1.0, 1.0, -2.0), (0.7, 1.3, 1.7), (2.0, 0.5, -3.0))
    max_error = 0.0
    for rt, rs, h in cases:
        radial = ctypes.c_double()
        axial = ctypes.c_double()
        rc = lib.moana_ring_kernel(rt, rs, h, n, ctypes.byref(radial), ctypes.byref(axial))
        assert rc == 0
        ref_r, ref_z = python_reference(rt, rs, h, n)
        max_error = max(max_error, abs(radial.value - ref_r), abs(axial.value - ref_z))
        assert math.isclose(radial.value, ref_r, rel_tol=2e-12, abs_tol=2e-14)
        assert math.isclose(axial.value, ref_z, rel_tol=2e-12, abs_tol=2e-14)

    rp, zp, rm, zm = ctypes.c_double(), ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    assert lib.moana_ring_kernel(1.0, 1.0, 2.0, n, ctypes.byref(rp), ctypes.byref(zp)) == 0
    assert lib.moana_ring_kernel(1.0, 1.0, -2.0, n, ctypes.byref(rm), ctypes.byref(zm)) == 0
    assert math.isclose(rp.value, -rm.value, rel_tol=2e-12, abs_tol=2e-14)
    assert math.isclose(zp.value, zm.value, rel_tol=2e-12, abs_tol=2e-14)

    # Fail-closed ABI controls.
    assert lib.moana_ring_kernel(1.0, 1.0, 0.0, n, None, None) == 1
    assert lib.moana_ring_kernel(1.0, 1.0, 1.0, 8, None, None) == 1
    assert lib.moana_ring_kernel(1.0, 1.0, 1.0, n, None, None) == 3

    print(json.dumps({
        "abi_version": 1,
        "quadrature_samples_per_case": n,
        "geometry_cases": len(cases),
        "max_abs_error_vs_python_reference": max_error,
        "invalid_geometry_control": "PASS",
        "undersampled_control": "PASS",
        "null_pointer_control": "PASS",
        "status": "PASS",
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
