"""Exact minimum physical peak compatible with interval mass bounds."""
import json
import sys
from fractions import Fraction

import check_dss_bkm_two_sided_intervals as two


def exact(value):
    return value if type(value) is Fraction else two.rational(value)


def augment(data, peak):
    points, _ = two.graph(data)
    peak = exact(peak)
    if peak < 0:
        raise ValueError("negative peak")
    caps = [{"start": str(a), "end": str(b), "mass": str(peak*(b-a))}
            for a, b in zip(points, points[1:])]
    return {"lower": data["lower"], "upper": data["upper"] + caps}


def cycle_coefficients(data, cycle):
    points, original = two.graph(data)
    _, edges = two.graph(augment(data, Fraction(0)))
    if not isinstance(cycle, list) or not cycle:
        raise ValueError("missing cycle")
    if any(type(i) is not int or not 0 <= i < len(edges) for i in cycle):
        raise ValueError("invalid cycle edge")
    start = edges[cycle[0]][0]
    v, a, b = start, Fraction(0), Fraction(0)
    for i in cycle:
        j, k, w = edges[i]
        if j != v:
            raise ValueError("disconnected cycle")
        v = k
        if i < len(original):
            a += w
        else:
            b += points[j]-points[k]
    if v != start or b < 0:
        raise ValueError("invalid closed walk")
    return a, b


def verify_peak(data, result):
    if not isinstance(result, dict):
        raise ValueError("invalid result")
    if result.get("status") == "intrinsic_inconsistency":
        if set(result) != {"status", "cycle"}:
            raise ValueError("invalid contradiction")
        return two.verify(data, {"status": "inconsistent", "cycle": result["cycle"]})
    if result.get("status") != "optimal" or set(result) != {
        "status", "peak", "witness_cycle", "mass_certificate"
    }:
        raise ValueError("invalid peak certificate")
    peak = exact(result["peak"])
    if peak < 0:
        raise ValueError("negative peak")
    if peak == 0:
        if result["witness_cycle"] != []:
            raise ValueError("noncanonical zero witness")
    else:
        a, b = cycle_coefficients(data, result["witness_cycle"])
        if b <= 0 or a != peak*b:
            raise ValueError("invalid peak lower witness")
    cert = result["mass_certificate"]
    if not isinstance(cert, dict) or cert.get("status") != "feasible":
        raise ValueError("missing feasible upper witness")
    return two.verify(augment(data, peak), cert)


def solve_peak(data, max_steps=1000):
    if type(max_steps) is not int or max_steps < 1:
        raise ValueError("invalid step limit")
    original = two.solve(data)
    if original["status"] == "inconsistent":
        result = {"status": "intrinsic_inconsistency", "cycle": original["cycle"]}
        verify_peak(data, result)
        return result
    peak, witness = Fraction(0), []
    for _ in range(max_steps):
        trial = two.solve(augment(data, peak))
        if trial["status"] == "feasible":
            result = {"status": "optimal", "peak": peak,
                      "witness_cycle": witness, "mass_certificate": trial}
            verify_peak(data, result)
            return result
        witness = trial["cycle"]
        a, b = cycle_coefficients(data, witness)
        if b <= 0 or a <= peak*b:
            raise ArithmeticError("inconsistent parametric cycle")
        peak = a/b
    raise RuntimeError("step limit reached: optimum not certified")


def main():
    try:
        print(json.dumps(solve_peak(json.load(sys.stdin)), default=str, indent=2))
    except (ValueError, TypeError, KeyError, ZeroDivisionError, ArithmeticError,
            RuntimeError) as exc:
        print("REJECT: " + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
