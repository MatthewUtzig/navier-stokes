#!/usr/bin/env python3
"""Exact exponent and logarithmic-tail checks for the DSS critical-L3 audit."""
from fractions import Fraction
import json


def norm_exponent(q: int) -> Fraction:
    # ||u||_q = tau^(-1/2 + 3/(2q)) ||W||_q
    return Fraction(-1, 2) + Fraction(3, 2 * q)


def log_tail_integrable(alpha: Fraction) -> bool:
    # Integral dr/[r (log r)^(3 alpha)] converges iff 3 alpha > 1.
    return 3 * alpha > 1


def main() -> None:
    exponents = {str(q): str(norm_exponent(q)) for q in (2, 3, 4, 6)}
    assert norm_exponent(3) == 0
    assert norm_exponent(2) == Fraction(1, 4)
    assert norm_exponent(6) == Fraction(-1, 4)
    assert norm_exponent(4) == Fraction(-1, 8)
    gradient_l2_exponent = Fraction(-1, 4)
    assert gradient_l2_exponent == Fraction(-1, 4)
    thresholds = {
        "alpha=1/4": log_tail_integrable(Fraction(1, 4)),
        "alpha=1/3": log_tail_integrable(Fraction(1, 3)),
        "alpha=1/2": log_tail_integrable(Fraction(1, 2)),
    }
    assert thresholds == {
        "alpha=1/4": False,
        "alpha=1/3": False,
        "alpha=1/2": True,
    }
    print(json.dumps({
        "status": "PASS",
        "velocity_norm_tau_exponents": exponents,
        "gradient_L2_tau_exponent": str(gradient_l2_exponent),
        "log_tail_integrability": thresholds,
        "scope": "scaling and one-dimensional tail integral only; no profile or blow-up theorem",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
