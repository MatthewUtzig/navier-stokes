#!/usr/bin/env python3
"""Exact-rational checker for a certificate-to-gradient lower-bound receipt.

This checks only the arithmetic in a receipt. It does NOT parse the
Alpöge--Buckmaster certificate, verify interval arithmetic, or prove the
analytic hypotheses in Theorems 7.1 and 1.1.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any, Mapping


def _fraction(value: Any, name: str) -> Fraction:
    """Accept exact integer/rational text only; reject floats and booleans."""
    if isinstance(value, bool):
        raise ValueError(f"{name} must not be boolean")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value, 1)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"{name} is not valid exact rational text") from exc
    raise ValueError(f"{name} must be an int or exact rational string; floats are forbidden")


def verify_receipt(receipt: Mapping[str, Any]) -> dict[str, str]:
    """Verify a rational lower-bound receipt and return the strict eta bound.

    Required keys:
      epsilon_upper: upper bound for epsilon_c
      weight_lower: positive lower bound for w_*
      profile_gradient_lower: lower bound A_*^- for the normalized-period
          L2((0,1) x R^3) norm of grad W^a_alpha, uniformly over the parameter box
      sqrt_weight_lower: rational q with 0 < q < sqrt(weight_lower)

    The checker verifies:
      q^2 < weight_lower,
      profile_gradient_lower^2 * weight_lower > 4 * epsilon_upper^2,
      profile_gradient_lower * q > 2 * epsilon_upper.

    The last inequality gives the explicit positive rational
      eta_lower = A_*^- - 2 epsilon_upper / q.
    """
    if not isinstance(receipt, Mapping):
        raise ValueError("receipt must be a mapping")

    required = (
        "epsilon_upper",
        "weight_lower",
        "profile_gradient_lower",
        "sqrt_weight_lower",
    )
    missing = [key for key in required if key not in receipt]
    if missing:
        raise ValueError("missing receipt fields: " + ", ".join(missing))

    eps = _fraction(receipt["epsilon_upper"], "epsilon_upper")
    weight = _fraction(receipt["weight_lower"], "weight_lower")
    grad = _fraction(receipt["profile_gradient_lower"], "profile_gradient_lower")
    q = _fraction(receipt["sqrt_weight_lower"], "sqrt_weight_lower")

    if eps < 0:
        raise ValueError("epsilon_upper must be nonnegative")
    if weight <= 0:
        raise ValueError("weight_lower must be positive")
    if grad <= 0:
        raise ValueError("profile_gradient_lower must be positive")
    if q <= 0 or q * q >= weight:
        raise ValueError("sqrt_weight_lower must satisfy 0 < q and q^2 < weight_lower")

    if grad * grad * weight <= 4 * eps * eps:
        raise ValueError("certificate nontriviality margin is not strictly positive")
    if grad * q <= 2 * eps:
        raise ValueError("rational square-root bound does not certify a positive eta")

    eta = grad - 2 * eps / q
    if eta <= 0:
        raise ValueError("computed eta lower bound is not positive")

    return {
        "eta_lower": str(eta),
        "physical_gradient_exponent": str(physical_gradient_exponent()),
        "classification": "rational-receipt-arithmetic-only",
    }


def physical_gradient_exponent() -> Fraction:
    """Return the L2 gradient exponent under 3D backward parabolic scaling."""
    pointwise_gradient_exponent = Fraction(-1, 1)
    volume_jacobian_exponent = Fraction(3, 2)
    squared_l2_exponent = 2 * pointwise_gradient_exponent + volume_jacobian_exponent
    return squared_l2_exponent / 2


def synthetic_receipt() -> dict[str, str]:
    """A deliberately synthetic fixture; it is not the paper's certificate."""
    return {
        "epsilon_upper": "1/100",
        "weight_lower": "39/50",
        "profile_gradient_lower": "3/100",
        "sqrt_weight_lower": "22/25",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "receipt",
        nargs="?",
        help="JSON file containing exact rational strings; omit for synthetic self-check",
    )
    args = parser.parse_args()

    if args.receipt is None:
        payload = synthetic_receipt()
        label = "synthetic fixture only; not a certificate verification"
    else:
        payload = json.loads(Path(args.receipt).read_text(encoding="utf-8"))
        label = "supplied receipt arithmetic only; provenance is not verified"

    result = verify_receipt(payload)
    result["notice"] = label
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
