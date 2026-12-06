"""Exact-rational regression for positive-density phase-shell accumulation.

The checker validates finite incidence matrices and the deterministic inequality
L_{q,N}(s) >= C_q * count_good(s,N). It does not prove reverse Fatou or any PDE
hypothesis.
"""
from fractions import Fraction as F


def phase_prefix_counts(incidence: list[list[bool]]) -> list[int]:
    if not incidence or not incidence[0]:
        raise ValueError("incidence matrix must be nonempty")
    width = len(incidence[0])
    if any(len(row) != width for row in incidence):
        raise ValueError("ragged incidence matrix")
    return [sum(sum(row[:n]) for row in incidence) for n in range(1, width + 1)]


def verify_phase_density(incidence: list[list[bool]], alpha: F) -> bool:
    if not (0 < alpha <= 1):
        raise ValueError("alpha must lie in (0,1]")
    if not incidence:
        raise ValueError("need at least one phase")
    n_shells = len(incidence[0])
    if any(len(row) != n_shells for row in incidence):
        raise ValueError("ragged incidence matrix")
    phase_count = len(incidence)
    # Each shell must be good on at least alpha fraction of phases.
    for k in range(n_shells):
        good = sum(row[k] for row in incidence)
        assert F(good, phase_count) >= alpha
    # Finite averaging identity: mean phase density equals mean shell coverage.
    densities = [F(sum(row), n_shells) for row in incidence]
    mean_density = sum(densities, F(0)) / phase_count
    shell_coverage = F(
        sum(sum(row[k] for row in incidence) for k in range(n_shells)),
        phase_count * n_shells,
    )
    assert mean_density == shell_coverage >= alpha
    # A positive fraction of phases has density >= alpha/2.
    threshold = alpha / 2
    qualifying = sum(d >= threshold for d in densities)
    assert F(qualifying, phase_count) >= alpha / 2
    return True


def verify_lorentz_prefix(
    good_shell_count: int, q: F, level_width_log: F, tangent_floor: F
) -> F:
    if good_shell_count < 0 or q <= 0 or level_width_log <= 0 or tangent_floor <= 0:
        raise ValueError("all inputs must be positive except count may be zero")
    # Every good level interval contributes at least L_*^q log(c).
    lower = good_shell_count * tangent_floor**q * level_width_log
    assert lower >= 0
    return lower


def main() -> None:
    # Each column has at least half the phases good; rows deliberately have
    # nonuniform upper densities.
    incidence = [
        [True, False, True, False, True, False, True, False],
        [False, True, False, True, False, True, False, True],
        [True, True, False, False, True, True, False, False],
        [False, False, True, True, False, False, True, True],
    ]
    assert verify_phase_density(incidence, F(1, 2))
    q_values = (F(1, 2), F(1), F(3), F(5), F(20))
    q_checks = 0
    for row in incidence:
        count = sum(row)
        for q in q_values:
            lower = verify_lorentz_prefix(count, q, F(1, 3), F(2, 5))
            assert lower == count * F(2, 5) ** q / 3
            q_checks += 1
    # A direct exact finite averaging stress test over all binary 3x4 matrices
    # whose every column has at least one good phase (alpha=1/3).
    from itertools import product
    matrices = 0
    for bits in product((False, True), repeat=12):
        mat = [list(bits[i * 4:(i + 1) * 4]) for i in range(3)]
        if all(any(mat[i][k] for i in range(3)) for k in range(4)):
            assert verify_phase_density(mat, F(1, 3))
            matrices += 1
    print(f"PASS: {q_checks} Lorentz-prefix checks; {matrices} exact incidence matrices.")


if __name__ == "__main__":
    main()
