from fractions import Fraction as F

def weight_exponent(a, m, k=0, dimension=3):
    """Exponent gamma for D^k u in L^a_t L^m_x in spatial dimension d."""
    if a is None or m is None or a <= 0 or m <= 0 or dimension <= 0:
        raise ValueError("finite positive a,m,dimension required")
    return a * (F(k + 1, 2) - F(dimension, 2*m)) - 1

def critical(a, m, k=0, dimension=3):
    return F(2, a) + F(dimension, m) == k + 1

def check_periodic_weighted_geometric_sum():
    # Exact block accumulation for q = exp(gamma P), represented by a
    # positive rational. The PDE supplies q through gamma and P; this test
    # checks the finite geometric identity and its three regimes.
    M = F(1, 1)
    for q in (F(1, 2), F(1), F(3, 2)):
        # C_gamma is a positive one-period weighted mass. At gamma=0 it
        # equals M; away from zero it is a separate positive constant.
        C = M if q == 1 else F(5, 7)
        for periods in range(1, 8):
            block_sum = sum((q ** n) * C for n in range(periods))
            if q == 1:
                assert block_sum == periods * M
            else:
                assert block_sum == C * (q ** periods - 1) / (q - 1)
        if q < 1:
            assert C / (1 - q) > 0
        elif q == 1:
            assert periods * M == 7 * M
        else:
            assert q ** periods > 1


def check():
    check_periodic_weighted_geometric_sum()
    print("PASS: exact rational geometric accumulation in subcritical, critical, and supercritical regimes")
    # Velocity Serrin line: 2/a + 3/m = 1.
    for a, m in [(4, 6), (8, 4), (6, F(9,2)), (F(10,3), F(15,2))]:
        assert critical(a, m, 0)
        assert weight_exponent(a, m, 0) == 0
    # First derivative critical line: 2/a + 3/m = 2.
    for a, m in [(2, 3), (4, 2), (8, F(12,7)), (F(10,3), F(15,7))]:
        assert critical(a, m, 1)
        assert weight_exponent(a, m, 1) == 0
    # Subcritical/supercritical sides have the expected exponential weight.
    assert weight_exponent(4, 4, 0) < 0  # 1/2 + 3/4 > 1
    assert weight_exponent(4, 12, 0) > 0  # 1/2 + 1/4 < 1
    # Dimension-d generalization: 2/a + d/m = k+1.
    for dimension, k, a, m in [(2, 0, 4, 4), (4, 0, 4, 8), (5, 1, 2, 5), (2, 2, 1, 2)]:
        assert critical(a, m, k, dimension)
        assert weight_exponent(a, m, k, dimension) == 0
    assert weight_exponent(4, 2, 0, 2) < 0
    assert weight_exponent(4, 12, 0, 2) > 0
    try:
        weight_exponent(0, 4)
    except ValueError:
        pass
    else:
        raise AssertionError("nonpositive time exponent must be rejected")
    # Exhaust a rational grid of dimensions, derivative orders, and spatial
    # exponents. For each admissible m, solve exactly for the critical a.
    cases = 0
    for dimension in range(2, 9):
        for derivative_order in range(4):
            for spatial_denominator in range(2, 31):
                reciprocal_a = (F(derivative_order + 1)
                                - F(dimension, spatial_denominator))
                if reciprocal_a <= 0:
                    continue
                a = F(2, 1) / reciprocal_a
                m = F(spatial_denominator)
                assert critical(a, m, derivative_order, dimension)
                assert weight_exponent(a, m, derivative_order, dimension) == 0
                cases += 1
    assert cases > 0
    print(f"PASS: {cases} exact rational points across dimensions 2..8 and k=0..3")
    print("PASS: exact criticality and similarity-time weight identities in d dimensions")

if __name__ == "__main__":
    check()
