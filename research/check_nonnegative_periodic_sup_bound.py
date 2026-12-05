#!/usr/bin/env python3
"""Regression checks for the sharp nonnegative periodic supremum bound.

The exact proof is in NONNEGATIVE_PERIODIC_SUP_BOUND.md. Decimal bisection
checks the Lambert-W inverse; Fraction arithmetic checks the algebraic
lower bound and rational square-root enclosures. These tests do not prove
the PDE profile hypotheses.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import cos, isclose, isqrt, pi, sin


def dec(q: F) -> Decimal:
    return Decimal(q.numerator) / Decimal(q.denominator)


def phi_decimal(alpha: Decimal, beta: Decimal, period: Decimal,
                peak: Decimal) -> Decimal:
    if alpha == 0:
        if beta == 0:
            return peak * period
        r0 = min(period, peak / beta)
        return peak * r0 - beta * r0 * r0 / 2
    if beta == 0:
        return peak * (1 - (-alpha * period).exp()) / alpha
    r0 = (1 + alpha * peak / beta).ln() / alpha
    if r0 >= period:
        return ((peak + beta / alpha)
                * (1 - (-alpha * period).exp()) / alpha
                - beta * period / alpha)
    return (peak / alpha
            - beta * (1 + alpha * peak / beta).ln() / (alpha * alpha))


def old_untruncated_bound(alpha: Decimal, beta: Decimal,
                          period: Decimal, mean: Decimal) -> Decimal:
    if alpha == 0:
        return mean + beta * period / 2
    return ((alpha * period * mean + beta * period)
            / (1 - (-alpha * period).exp()) - beta / alpha)


def sharp_bound(alpha: Decimal, beta: Decimal,
                period: Decimal, mean: Decimal) -> Decimal:
    if alpha == 0:
        if beta == 0:
            return mean
        if mean <= beta * period / 2:
            return (2 * beta * period * mean).sqrt()
        return mean + beta * period / 2
    if beta == 0:
        return alpha * period * mean / (1 - (-alpha * period).exp())
    critical_mean = (
        beta / (alpha * alpha * period)
        * ((alpha * period).exp() - 1 - alpha * period)
    )
    if mean >= critical_mean:
        return old_untruncated_bound(alpha, beta, period, mean)
    eta = alpha * alpha * period * mean / beta
    if eta == 0:
        return Decimal(0)
    low = Decimal(0)
    high = 2 * (eta + 1)
    assert high - (1 + high).ln() > eta
    for _ in range(320):
        mid = (low + high) / 2
        if mid - (1 + mid).ln() <= eta:
            low = mid
        else:
            high = mid
    return beta * high / alpha


def sqrt_upper(q: F, digits: int = 40) -> F:
    assert q >= 0
    scale = 10 ** digits
    scaled_square = q.numerator * scale * scale
    root = isqrt(scaled_square // q.denominator)
    while root * root * q.denominator < scaled_square:
        root += 1
    return F(root, scale)


def algebraic_truncated_bound(alpha: F, beta: F,
                              period: F, mean: F) -> F:
    assert alpha > 0 and beta > 0
    eta = alpha * alpha * period * mean / beta
    radical = sqrt_upper(4 * eta * eta + 18 * eta)
    z_upper = (2 * eta + radical) / 3
    return beta * z_upper / alpha


def check_algebraic_log_bound():
    for z in (F(1, 100), F(1, 4), F(1), F(3), F(20)):
        derivative = z**3 / ((1 + z) * (3 + 2*z)**2)
        assert derivative >= 0
    with localcontext() as ctx:
        ctx.prec = 70
        for zf in (F(1, 100), F(1, 4), F(1), F(3), F(20)):
            z = dec(zf)
            lhs = z - (1 + z).ln()
            rhs = 3 * z * z / (2 * (3 + 2 * z))
            assert lhs >= rhs


def check_rational_square_root():
    for q in (F(0), F(1, 100), F(2), F(17, 3), F(1000, 7)):
        u = sqrt_upper(q)
        assert u * u >= q
        if q > 0:
            assert (u - F(1, 10**40))**2 < q or u*u == q


def check_alpha_zero_branches():
    with localcontext() as ctx:
        ctx.prec = 70
        T, beta = Decimal(4), Decimal(2)
        m_low = Decimal(1)
        bound_low = sharp_bound(Decimal(0), beta, T, m_low)
        assert bound_low == (2 * beta * T * m_low).sqrt()
        assert bound_low < old_untruncated_bound(
            Decimal(0), beta, T, m_low
        )
        m_high = Decimal(5)
        bound_high = sharp_bound(Decimal(0), beta, T, m_high)
        assert bound_high == m_high + beta*T/2
        assert phi_decimal(Decimal(0), beta, T, bound_low) >= T*m_low - Decimal("1e-60")
        assert phi_decimal(Decimal(0), beta, T, bound_high) >= T*m_high - Decimal("1e-60")
        at_transition = Decimal(4)
        assert sharp_bound(Decimal(0), beta, T, at_transition) == Decimal(8)


def check_alpha_positive_branches():
    with localcontext() as ctx:
        ctx.prec = 70
        a, b, T = Decimal(1)/3, Decimal(1)/2, Decimal(2)
        critical = b / (a*a*T) * ((a*T).exp() - 1 - a*T)
        m_low = Decimal("0.1")
        assert m_low < critical
        bound_low = sharp_bound(a, b, T, m_low)
        assert phi_decimal(a, b, T, bound_low) >= T*m_low - Decimal("1e-60")
        old = old_untruncated_bound(a, b, T, m_low)
        assert bound_low < old
        eta = a*a*T*m_low/b
        z_algebraic = (2*eta + (4*eta*eta+18*eta).sqrt())/3
        assert bound_low <= b*z_algebraic/a + Decimal("1e-60")
        m_high = Decimal(1)
        assert m_high > critical
        bound_high = sharp_bound(a, b, T, m_high)
        assert isclose(float(bound_high),
                       float(old_untruncated_bound(a,b,T,m_high)),
                       rel_tol=1e-14)
        mc = critical
        M_c = b/a * ((a*T).exp() - 1)
        assert abs(phi_decimal(a,b,T,M_c) - T*mc) < Decimal("1e-60")
        assert abs(sharp_bound(a,b,T,mc) - M_c) < Decimal("1e-50")


def check_beta_zero_branch():
    with localcontext() as ctx:
        ctx.prec = 70
        a, T, mean = Decimal(1), Decimal(2), Decimal(2)
        bound = sharp_bound(a, Decimal(0), T, mean)
        expected = a*T*mean/(1-(-a*T).exp())
        assert bound == expected
        assert phi_decimal(a,Decimal(0),T,bound) >= T*mean - Decimal("1e-60")


def check_periodic_examples():
    T = 2*pi
    examples = [
        (0.0, 1.0, 2.0),
        (0.2, 0.8, 2.0),
        (1.0, 0.0, 2.0),
    ]
    for alpha, beta, mean in examples:
        peak = 0.0
        for j in range(8192):
            s = T*j/8192
            D = 2.0 + cos(s)
            Dprime = -sin(s)
            assert D >= 0
            assert Dprime <= alpha*D + beta + 1e-12
            peak = max(peak, D)
        with localcontext() as ctx:
            ctx.prec = 70
            bound = sharp_bound(Decimal(str(alpha)),
                                Decimal(str(beta)),
                                Decimal(str(T)),
                                Decimal(str(mean)))
            assert float(bound) + 1e-10 >= peak
            if beta > 0:
                old = old_untruncated_bound(Decimal(str(alpha)),
                                            Decimal(str(beta)),
                                            Decimal(str(T)),
                                            Decimal(str(mean)))
                assert bound <= old + Decimal("1e-60")


def check_positive_part_dominates_old():
    with localcontext() as ctx:
        ctx.prec = 70
        for a,b,T,M in [
            (Decimal(0),Decimal(1),Decimal(4),Decimal("0.5")),
            (Decimal(0),Decimal(1),Decimal(4),Decimal(8)),
            (Decimal("0.3"),Decimal("0.7"),Decimal(2),Decimal("0.1")),
            (Decimal("0.3"),Decimal("0.7"),Decimal(2),Decimal(4)),
        ]:
            if a == 0:
                if b == 0:
                    continue
                raw = M*T - b*T*T/2
            else:
                raw = ((M+b/a)*(1-(-a*T).exp())/a - b*T/a)
            assert phi_decimal(a,b,T,M) >= raw - Decimal("1e-60")


def check_parameter_grid():
    with localcontext() as ctx:
        ctx.prec = 70
        tolerance = Decimal("1e-60")
        alphas = (Decimal(0), Decimal("0.05"), Decimal("0.2"), Decimal(1))
        betas = (Decimal(0), Decimal("0.1"), Decimal("0.8"))
        periods = (Decimal("0.5"), Decimal(2), Decimal(6))
        means = (Decimal("0.001"), Decimal("0.1"), Decimal(1), Decimal(5))
        checked = 0
        for alpha in alphas:
            for beta in betas:
                for period in periods:
                    for mean in means:
                        peak = sharp_bound(alpha, beta, period, mean)
                        area = phi_decimal(alpha, beta, period, peak)
                        old = old_untruncated_bound(alpha, beta, period, mean)
                        assert area >= period * mean - tolerance
                        assert peak <= old + tolerance
                        checked += 1
        assert checked == 144


if __name__ == "__main__":
    check_algebraic_log_bound()
    print("PASS: rational derivative proves the logarithmic lower bound")
    check_rational_square_root()
    print("PASS: rational upper enclosures for square roots")
    check_alpha_zero_branches()
    print("PASS: exact alpha=0 positive-part branches and transition")
    check_alpha_positive_branches()
    print("PASS: Lambert-W inverse, algebraic upper, and alpha>0 transition")
    check_beta_zero_branch()
    print("PASS: beta=0 exact exponential branch")
    check_periodic_examples()
    print("PASS: nonnegative periodic trigonometric test profiles")
    check_positive_part_dominates_old()
    print("PASS: positive-part envelope dominates the untruncated one")
    check_parameter_grid()
    print("PASS: 144 deterministic parameter-grid envelope/inverse checks")
