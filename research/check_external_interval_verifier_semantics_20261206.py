"""Dependency-free probes for interval verifier audit findings."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class PartialInterval:
    lo: Fraction
    hi: Fraction

    def __lt__(self, other):
        # Models a conservative interval comparison: true only if disjoint and ordered.
        return self.hi < other.lo

    def __gt__(self, other):
        return self.lo > other.hi


def test_binary64_collapses_distinct_exact_128_bit_scale_values():
    a = Fraction(1, 1)
    b = Fraction(1, 1) + Fraction(1, 2**60)
    assert a != b
    assert float(a) == float(b)


def test_builtin_min_max_do_not_compute_hull_for_overlapping_intervals():
    a = PartialInterval(Fraction(0), Fraction(2))
    b = PartialInterval(Fraction(1), Fraction(3))
    assert not (a < b)
    assert not (b < a)
    # Python min/max retain the first item when neither comparison is true.
    assert min([a, b]) is a
    assert max([a, b]) is a
    # But the hull's upper endpoint is 3, not 2.
    assert max(a.hi, b.hi) == 3
    assert max([a, b]).hi != max(a.hi, b.hi)


def test_interval_endpoint_hull_uses_exact_endpoint_ordering():
    products = [
        PartialInterval(Fraction(-1), Fraction(2)),
        PartialInterval(Fraction(1), Fraction(4)),
        PartialInterval(Fraction(-3), Fraction(1)),
    ]
    lower = min(item.lo for item in products)
    upper = max(item.hi for item in products)
    assert (lower, upper) == (Fraction(-3), Fraction(4))


if __name__ == "__main__":
    for test in (
        test_binary64_collapses_distinct_exact_128_bit_scale_values,
        test_builtin_min_max_do_not_compute_hull_for_overlapping_intervals,
        test_interval_endpoint_hull_uses_exact_endpoint_ordering,
    ):
        test()
        print(f"PASS {test.__name__}")
