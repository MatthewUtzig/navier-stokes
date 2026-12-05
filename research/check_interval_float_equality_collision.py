#!/usr/bin/env python3
"""Demonstrate why binary64 endpoint equality is not Arb interval equality."""
from decimal import Decimal


def main() -> None:
    lo = Decimal("1.0000000000000000001")
    hi = Decimal("1.0000000000000000002")
    assert lo != hi
    assert float(lo) == float(hi) == 1.0
    print("PASS: distinct high-precision endpoints collapse to the same "
          "binary64 value; float(endpoint) equality is unsound here")


if __name__ == "__main__":
    main()
