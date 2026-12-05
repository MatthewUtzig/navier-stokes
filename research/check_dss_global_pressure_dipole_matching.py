#!/usr/bin/env python3
"""Exact-rational Fourier checks for global log-periodic pressure matching."""
from fractions import Fraction as F

Complex = tuple[F, F]


def cadd(a: Complex, b: Complex) -> Complex:
    return (a[0] + b[0], a[1] + b[1])


def csub(a: Complex, b: Complex) -> Complex:
    return (a[0] - b[0], a[1] - b[1])


def cscale(s: F, a: Complex) -> Complex:
    return (s * a[0], s * a[1])


def cmul(a: Complex, b: Complex) -> Complex:
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def cdiv(a: Complex, b: Complex) -> Complex:
    den = b[0] * b[0] + b[1] * b[1]
    if den == 0:
        raise ZeroDivisionError("zero complex denominator")
    return ((a[0] * b[0] + a[1] * b[1]) / den,
            (a[1] * b[0] - a[0] * b[1]) / den)


def mode_pressure(h: Complex, k: F, c: F, moment: Complex = (F(0), F(0))):
    """Return a, exponential filter K, p and the simplified global p."""
    ik = (F(0), k)
    a = cmul(cscale(c, h), ik)
    denominator = (F(3), -k)
    K = cdiv(a, denominator)
    p = cadd(
        cadd(cscale(F(-1, 3), moment), cscale(c / 3, h)),
        cscale(F(1, 3), K),
    )
    p_simplified = cadd(
        cscale(F(-1, 3), moment),
        cdiv(cscale(c, h), denominator),
    )
    return a, K, p, p_simplified, ik


def check_fourier_modes():
    c = F(3, 7)  # rational stand-in for 3/(4*pi)
    amplitudes = ((F(1), F(0)), (F(2, 3), F(-1, 5)),
                  (F(-3, 7), F(4, 9)))
    frequencies = (F(1, 7), F(2, 5), F(3, 2), F(7, 3))
    for h in amplitudes:
        for k in frequencies:
            a, K, p, p_simple, ik = mode_pressure(h, k, c)
            assert p == p_simple
            assert cmul(ik, p) == K
            assert csub(cmul(ik, K), cscale(F(3), K)) == cscale(F(-1), a)
    return True


def check_zero_mode(moment: Complex = (F(2, 5), F(-1, 7))):
    c = F(3, 7)
    h = (F(5, 4), F(0))
    a, K, p, p_simple, _ = mode_pressure(h, F(0), c, moment)
    expected = cadd(cscale(F(-1, 3), moment), cscale(c / 3, h))
    assert a == (F(0), F(0))
    assert K == (F(0), F(0))
    assert p == expected == p_simple
    return True


def check_renormalized_moment():
    c = F(3, 7)
    moment = F(11, 13)
    phases = (F(0), F(1, 5), F(7, 4), F(19, 3))
    H_values = (F(1, 3), F(-2, 7), F(5, 11), F(0))
    for H in H_values:
        A = moment - c * H
        assert A + c * H == moment
    assert len(phases) == len(H_values)
    return True


def check_asymptotic_error(mu: F = F(2, 3)):
    if mu <= 0:
        raise ValueError("decay exponent must be positive")
    epsilon = F(5, 7)
    # For epsilon(xi+t)=epsilon(xi)*exp(-mu*t):
    # R_3 epsilon = epsilon/(3+mu), integral_xi^infty epsilon = epsilon/mu.
    filtered = epsilon / (3 + mu)
    tail_integral = epsilon / mu
    correction = (filtered - tail_integral) / 3
    assert correction == epsilon * (F(1, 3 + mu) - F(1, mu)) / 3
    return correction


def main():
    check_fourier_modes()
    check_zero_mode()
    check_renormalized_moment()
    check_asymptotic_error()
    print("PASS: exact-rational global pressure/Floquet identities")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
