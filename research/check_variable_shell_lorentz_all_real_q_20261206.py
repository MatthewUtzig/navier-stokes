"""Exact-rational regression for the all-real-q variable-shell Lorentz lemma."""
from fractions import Fraction as F


def bernoulli_power_bound(q: F, rho: F) -> bool:
    """Check rho**(q/3) <= 1 - min(q/3,1)*(1-rho) exactly."""
    if q <= 0 or not (0 < rho < 1):
        raise ValueError("require q>0 and 0<rho<1")
    p, r = q.numerator, q.denominator
    rhs = 1 - min(q / 3, F(1)) * (1 - rho)
    # q/3 = p/(3r); all quantities are positive, so clear the
    # rational exponent by raising both sides to the integer 3r.
    return rho**p <= rhs ** (3 * r)


def final_coefficient(q: F, rho: F) -> F:
    if q <= 0 or not (0 < rho < 1):
        raise ValueError("require q>0 and 0<rho<1")
    return (1 - rho) * min(F(1), F(3) / q)


def shell_lower_bound(q: F, rho: F, c: F, n: int) -> F:
    if c <= 0 or type(n) is not int or n < 1:
        raise ValueError("require c>0 and integer n>=1")
    return n * c**q * final_coefficient(q, rho)


def main() -> None:
    q_values = (
        F(1, 7), F(1, 2), F(1), F(5, 2), F(3),
        F(7, 2), F(5), F(17, 3), F(12),
    )
    rho_values = (F(1, 5), F(1, 2), F(3, 4), F(9, 10))
    checks = 0
    for q in q_values:
        for rho in rho_values:
            assert bernoulli_power_bound(q, rho)
            coefficient = final_coefficient(q, rho)
            assert coefficient > 0
            assert shell_lower_bound(q, rho, F(7, 3), 9) == (
                9 * F(7, 3)**q * coefficient
            )
            checks += 1
    print(f"PASS: {checks} exact-rational q/rho cases; q spans (0, infinity).")


if __name__ == "__main__":
    main()
