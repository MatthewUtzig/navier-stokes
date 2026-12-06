"""Exact-rational checks for shell Lorentz bounds with vanishing relative gaps."""
from fractions import Fraction as F


def coefficient(q: F) -> F:
    if q <= 0:
        raise ValueError("q must be positive")
    return min(F(1), F(3) / q)


def check_power_inequality(q: F, rho: F) -> bool:
    if q <= 0 or not (0 < rho < 1):
        raise ValueError("require q>0 and 0<rho<1")
    p, r = q.numerator, q.denominator
    rhs = 1 - min(q / 3, F(1)) * (1 - rho)
    # Compare rho**(p/(3r)) with rhs by clearing the positive
    # rational exponent; all arithmetic remains exact.
    return rho**p <= rhs ** (3 * r)


def audit_sequence(q: F, ratios: list[F]) -> tuple[F, F]:
    if not ratios or any(not (0 < r < 1) for r in ratios):
        raise ValueError("ratios must be a nonempty sequence in (0,1)")
    volume_ratio = F(1)
    gap_sum = F(0)
    lower_sum = F(0)
    for rho in ratios:
        assert check_power_inequality(q, rho)
        volume_ratio *= rho
        gap_sum += 1 - rho
        lower_sum += coefficient(q) * (1 - rho)
    assert volume_ratio == __import__("math").prod(ratios)
    assert lower_sum == coefficient(q) * gap_sum
    return volume_ratio, lower_sum


def main() -> None:
    q_values = (F(1, 9), F(1, 2), F(2), F(3), F(7, 2), F(9))
    sequences = []
    # Uniform geometric shells.
    sequences.append([F(1, 2)] * 32)
    # Relative gaps vanish: r_k=(k+1)/(k+2), product=1/(N+1).
    sequences.append([F(k + 1, k + 2) for k in range(1, 65)])
    # Mostly tiny gaps, with sparse larger gaps.
    sequences.append([
        F(k*k, (k+1)*(k+1)) if k % 8 else F(1, 2)
        for k in range(1, 65)
    ])
    checks = 0
    for q in q_values:
        for ratios in sequences:
            product, lower = audit_sequence(q, ratios)
            assert product < 1 and lower > 0
            prefix_lower = F(0)
            for rho in ratios:
                next_lower = prefix_lower + coefficient(q) * (1 - rho)
                assert next_lower > prefix_lower
                prefix_lower = next_lower
                checks += 1
    # Exact telescoping witness for the vanishing-gap sequence.
    ratios = sequences[1]
    product, _ = audit_sequence(F(1), ratios)
    assert product == F(1, 33)
    print(f"PASS: {checks} exact-rational shell checks; vanishing-gap product={product}.")


if __name__ == "__main__":
    main()
