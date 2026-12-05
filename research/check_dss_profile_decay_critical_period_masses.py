from fractions import Fraction as F


def radial_coefficient(p):
    """Coefficient A(p) in integral_R3 (1+|y|)^(-p) dy = pi*A(p)."""
    if p <= 3:
        raise ValueError("radial integral is finite only for p>3")
    return F(8, 1) / ((p - 1) * (p - 2) * (p - 3))


def check_critical_scaling_pairs():
    cases = (
        (0, F(8), F(4), F(4), F(4, 3)),
        (1, F(2), F(3), F(6), F(2, 15)),
        (2, F(2), F(3, 2), F(9, 2), F(64, 105)),
    )
    for k, q, m, p, expected_pi_coefficient in cases:
        assert F(2, 1) / q + F(3, 1) / m == F(k + 1)
        assert m * (k + 1) == p
        assert p > 3
        assert radial_coefficient(p) == expected_pi_coefficient


def check_radial_integral_coefficients():
    assert radial_coefficient(F(4)) == F(4, 3)
    assert radial_coefficient(F(6)) == F(2, 15)
    assert radial_coefficient(F(9, 2)) == F(64, 105)


def check_integrability_threshold():
    for p in (F(1), F(2), F(3)):
        try:
            radial_coefficient(p)
        except ValueError:
            pass
        else:
            raise AssertionError("nonintegrable radial exponent was accepted")
    for p in (F(31, 10), F(4), F(9, 2), F(6), F(10)):
        assert radial_coefficient(p) > 0


def check_profile_mass_power_bookkeeping():
    # Each L^m decay integral contributes C^m; raising its norm to q
    # contributes C^q for the selected critical pair.
    cases = (
        (0, F(8), F(4), F(4)),
        (1, F(2), F(3), F(6)),
        (2, F(2), F(3, 2), F(9, 2)),
    )
    for k, q, m, p in cases:
        assert p == m * (k + 1)
        assert q == F(2, 1) / (F(k + 1) - F(3, 1) / m)
        assert q > 0


if __name__ == "__main__":
    check_critical_scaling_pairs()
    check_radial_integral_coefficients()
    check_integrability_threshold()
    check_profile_mass_power_bookkeeping()
    print("PASS: all three derivative norms lie on critical scaling lines")
    print("PASS: exact radial integral coefficients 4/3, 2/15, 64/105")
    print("PASS: strict p>3 spatial integrability threshold")
    print("PASS: critical period-observable power bookkeeping")
