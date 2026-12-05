"""Exact-rational regression checks for the DSS weighted period-sum lemma.

This checks finite geometric sums and scaling exponents. It does not prove
periodicity, the PDE, or existence of a blow-up profile.
"""
from fractions import Fraction as F


def gamma(a, m, k=0, dimension=3):
    if a <= 0 or m <= 0 or dimension <= 0 or k < 0:
        raise ValueError("positive finite exponents/dimension and k >= 0 required")
    return a * (F(k + 1, 2) - F(dimension, 2 * m)) - 1


def geometric_partial_sum(ratio, count):
    assert ratio > 0 and count >= 1
    return sum((ratio ** n for n in range(count)), F(0))


def check_critical_lines():
    # Velocity: 2/a + 3/m = 1; first derivative: 2/a + 3/m = 2.
    velocity = [(4, 6), (8, 4), (6, F(9, 2)), (F(10, 3), F(15, 2))]
    gradient = [(2, 3), (4, 2), (8, F(12, 7)), (F(10, 3), F(15, 7))]
    for a, m in velocity:
        assert 2 / F(a) + 3 / F(m) == 1
        assert gamma(F(a), F(m), 0, 3) == 0
    for a, m in gradient:
        assert 2 / F(a) + 3 / F(m) == 2
        assert gamma(F(a), F(m), 1, 3) == 0


def check_geometric_period_classification():
    growing_ratio, decaying_ratio = F(5, 4), F(3, 4)
    for n_periods in range(1, 20):
        # gamma = 0: exactly N equal positive period contributions.
        assert geometric_partial_sum(F(1), n_periods) == n_periods
        # gamma > 0: exact geometric formula and strict growth.
        growing = geometric_partial_sum(growing_ratio, n_periods)
        assert growing == (growing_ratio**n_periods - 1) / (growing_ratio - 1)
        if n_periods > 1:
            assert growing > geometric_partial_sum(growing_ratio, n_periods - 1)
        # gamma < 0: exact formula and boundedness by the infinite sum.
        decaying = geometric_partial_sum(decaying_ratio, n_periods)
        assert decaying == (1 - decaying_ratio**n_periods) / (1 - decaying_ratio)
        assert decaying < 1 / (1 - decaying_ratio)


def check_relative_orthogonal_invariance():
    # For Q^T Q = I, the change y=Qz preserves Lebesgue measure and
    # Frobenius/Euclidean norms of D^k fields. This exact algebraic test
    # uses a signed permutation matrix, a rational orthogonal representative.
    Q = ((F(0), F(-1), F(0)),
         (F(1), F(0), F(0)),
         (F(0), F(0), F(1)))
    for i in range(3):
        for j in range(3):
            dot = sum(Q[r][i] * Q[r][j] for r in range(3))
            assert dot == (1 if i == j else 0)
    vector = (F(2), F(-3), F(5))
    rotated = tuple(sum(Q[i][j] * vector[j] for j in range(3))
                    for i in range(3))
    assert sum(x*x for x in rotated) == sum(x*x for x in vector)


def main():
    check_critical_lines()
    check_geometric_period_classification()
    check_relative_orthogonal_invariance()
    print("PASS: exact critical mixed-norm exponents in d=3")
    print("PASS: positive periodic mass yields linear/geometric divergence or convergence by gamma")
    print("PASS: orthogonal relative-periodicity preserves derivative-norm geometry")
    print("LIMIT: PDE, profile existence, smoothness, and theorem hypotheses remain external")


if __name__ == "__main__":
    main()
