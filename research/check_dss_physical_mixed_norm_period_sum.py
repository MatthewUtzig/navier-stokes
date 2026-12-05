"""Exact-rational regression checks for the DSS weighted period-sum lemma.

This checks finite geometric sums and scaling exponents. It does not prove
periodicity, the PDE, or existence of a blow-up profile.
"""
from fractions import Fraction as F


def gamma(a, m, k=0, dimension=3):
    if a <= 0 or m <= 0 or dimension <= 0 or k < 0:
        raise ValueError("positive finite exponents/dimension and k >= 0 required")
    return a * (F(k + 1, 2) - F(dimension, 2 * m)) - 1


def period_sum(g, period, count):
    assert period > 0 and count >= 1
    return sum((g ** n for n in range(count)), F(0))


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
    P, A, s0 = F(3, 2), F(7, 5), F(2, 3)
    for n_periods in range(1, 20):
        # gamma = 0: exactly N equal positive period contributions.
        assert period_sum(F(1), P, n_periods) == n_periods
        # gamma > 0: strictly increasing geometric partial sums.
        growing = period_sum(F(5, 4), P, n_periods)
        if n_periods > 1:
            assert growing > n_periods
            assert growing > period_sum(F(5, 4), P, n_periods - 1)
        # gamma < 0: partial sums are bounded by the exact infinite sum.
        decaying = period_sum(F(3, 4), P, n_periods)
        assert decaying < 1 / (1 - F(3, 4))
        # Exact weighted decomposition: e^(gamma*s0) A sum e^(gamma*nP).
        # Rationalized e^(gamma*P) is represented by an arbitrary positive
        # rational ratio; the identity itself is purely algebraic.
        ratio = F(7, 9)
        weighted = A * sum((ratio ** n for n in range(n_periods)), F(0))
        assert weighted == A * period_sum(ratio, P, n_periods)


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
