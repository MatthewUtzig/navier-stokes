#!/usr/bin/env python3
"""Regression witness for binary64 collisions in float-based equality."""
from decimal import Decimal


def main() -> None:
    left = Decimal("1")
    right = Decimal("1.0000000000000000000000000000000000001")
    assert left != right
    assert float(left) == float(right)

    tiny = Decimal("1e-400")
    assert tiny != 0
    assert float(tiny) == 0.0

    print("PASS: distinct high-precision values can compare equal after float conversion")
    print("PASS: nonzero decimal values can underflow to binary64 zero")
    print("SCOPE: demonstrates the precision hazard; does not run python-flint")


if __name__ == "__main__":
    main()
