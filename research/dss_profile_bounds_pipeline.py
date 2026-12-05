#!/usr/bin/env python3
"""Exact-rational DSS profile bound pipeline.

This propagates caller-supplied profile/stability enclosures. It does not verify
that the enclosures come from a valid Navier–Stokes profile or certificate.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path


INPUT_KEYS = {
    "witness_velocity_lower",
    "gradient_decay_upper",
    "period_upper",
    "vorticity_tail_upper",
    "tail_onset_radius_upper",
    "stability_error_upper",
    "stability_rate_lower",
    "stability_start_time_lower",
}


def no_duplicate_keys(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate JSON key: {key}")
        out[key] = value
    return out


def exact_rational(value, label):
    if not isinstance(value, str):
        raise ValueError(f"{label}: expected canonical rational string")
    try:
        q = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label}: invalid rational") from exc
    if str(q) != value:
        raise ValueError(f"{label}: rational is not canonical")
    return q


def ceil_fraction(q):
    if q < 0:
        raise ValueError("ceil_fraction expects nonnegative input")
    return (q.numerator + q.denominator - 1) // q.denominator


def sqrt_lower(q, bits):
    if q < 0:
        raise ValueError("negative square root")
    n = (q.numerator << (2 * bits)) // q.denominator
    return Fraction(isqrt(n), 1 << bits)


def sqrt_upper(q, bits):
    if q < 0:
        raise ValueError("negative square root")
    scale = 1 << (2 * bits)
    n = (q.numerator * scale) // q.denominator
    k = isqrt(n)
    if Fraction(k * k, scale) < q:
        k += 1
    return Fraction(k, 1 << bits)


def load_input(path):
    def reject_constant(token):
        raise ValueError(f"non-finite JSON number rejected: {token}")

    raw = json.loads(
        Path(path).read_text(encoding="utf-8"),
        object_pairs_hook=no_duplicate_keys,
        parse_float=lambda token: (_ for _ in ()).throw(ValueError("JSON floats are forbidden")),
        parse_constant=reject_constant,
    )
    if not isinstance(raw, dict) or set(raw) != {"schema", "inputs"}:
        raise ValueError("top-level object must contain exactly schema and inputs")
    if raw["schema"] != "dss-profile-bounds-input-v1":
        raise ValueError("unsupported input schema")
    inputs = raw["inputs"]
    if not isinstance(inputs, dict) or set(inputs) != INPUT_KEYS:
        raise ValueError("inputs must contain exactly the documented fields")
    return {k: exact_rational(v, k) for k, v in inputs.items()}


def derive(inputs, bits=64):
    if isinstance(bits, bool) or not isinstance(bits, int) or not 16 <= bits <= 256:
        raise ValueError("bits must be an integer from 16 through 256")
    if not isinstance(inputs, dict) or set(inputs) != INPUT_KEYS:
        raise ValueError("derived inputs must contain exactly the documented fields")
    if any(not isinstance(v, Fraction) for v in inputs.values()):
        raise ValueError("derived inputs must be exact Fraction values")

    a = inputs["witness_velocity_lower"]
    L = inputs["gradient_decay_upper"]
    P = inputs["period_upper"]
    Cw = inputs["vorticity_tail_upper"]
    R0 = inputs["tail_onset_radius_upper"]
    Cg = inputs["stability_error_upper"]
    kappa = inputs["stability_rate_lower"]
    s0 = inputs["stability_start_time_lower"]

    if min(a, L, P, R0, kappa) <= 0:
        raise ValueError("witness, gradient, period, tail radius and stability rate must be positive")
    if min(Cw, Cg, s0) < 0:
        raise ValueError("tail/stability errors and start time must be nonnegative")

    # C_S=4 from the L1 Sobolev/Loomis–Whitney proof.
    B0 = Fraction(3) * a**3 / (256 * L * (1 + 2 * L * P))
    profile_lower = sqrt_lower(B0, bits)
    profile_upper = sqrt_upper(Fraction(88, 21) * L**2, bits)
    if profile_lower <= 0:
        raise ValueError("increase dyadic precision to resolve positive profile lower bound")

    # Tail radius sufficient to leave at least half the enstrophy inside B_R.
    tail_radius = Fraction(176, 7) * Cw**2 / B0
    integer_radius = max(ceil_fraction(R0), ceil_fraction(tail_radius))
    local_gradient_lower = sqrt_lower(B0 / 4, bits)

    # e^(-kappa*s) <= 1/(1+kappa*s).
    onset_from_error = max(Fraction(0), (2 * Cg / profile_lower - 1) / kappa)
    onset = max(s0, onset_from_error)
    physical_lower = profile_lower / 2
    physical_upper = profile_upper + Cg
    if physical_lower > physical_upper:
        raise ValueError("inconsistent lower/upper physical rate enclosures")

    return {
        "input_status": "caller_supplied_not_independently_verified",
        "sobolev_constant": "4",
        "profile_enstrophy_lower": str(B0),
        "profile_gradient_lower_dyadic": str(profile_lower),
        "profile_gradient_upper_dyadic": str(profile_upper),
        "local_ball_radius_integer": integer_radius,
        "local_gradient_lower_dyadic": str(local_gradient_lower),
        "stability_similarity_time_onset": str(onset),
        "physical_gradient_lower_coefficient": str(physical_lower),
        "physical_gradient_upper_coefficient": str(physical_upper),
        "dyadic_bits": bits,
        "assumptions_not_verified": [
            "existence and smoothness of the profile",
            "profile PDE and pressure recovery",
            "relative-periodic enstrophy identity",
            "pointwise witness and gradient envelope",
            "vorticity-tail coefficient and onset radius",
            "profile-to-solution exponential stability estimate",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json")
    parser.add_argument("--bits", type=int, default=64)
    args = parser.parse_args()
    result = derive(load_input(args.input_json), args.bits)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
