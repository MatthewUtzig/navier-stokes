#!/usr/bin/env python3
"""Exact-rational checks for the canonical axisymmetric pressure dipole.

The general moment identity is proved in RESONANT_R3_PRESSURE_DIPOLE_MOMENT.md.
This checker independently evaluates its angular boundary integral for
finite poloidal Legendre sums, tests the adjacent-mode formula, and feeds
the P1+P2 result into the previously audited full two-mode P3 coefficient.
It is a coefficient regression, not a Navier-Stokes profile construction.
"""
from __future__ import annotations

from fractions import Fraction as F
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_dss_pressure_l3_resonance_two_mode as two_mode


def trim(poly: dict[int, F]) -> dict[int, F]:
    return {power: value for power, value in poly.items() if value}


def add(left: dict[int, F], right: dict[int, F]) -> dict[int, F]:
    out = dict(left)
    for power, value in right.items():
        out[power] = out.get(power, F(0)) + value
    return trim(out)


def scale(poly: dict[int, F], factor: F) -> dict[int, F]:
    return trim({power: factor * value for power, value in poly.items()})


def mul(left: dict[int, F], right: dict[int, F]) -> dict[int, F]:
    out: dict[int, F] = {}
    for i, x in left.items():
        for j, y in right.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return trim(out)


def deriv(poly: dict[int, F]) -> dict[int, F]:
    return trim({power - 1: power * value for power, value in poly.items() if power})


def integral_minus1_1(poly: dict[int, F]) -> F:
    return sum(
        (value * F(2, power + 1) for power, value in poly.items() if power % 2 == 0),
        F(0),
    )


def legendre_polys(max_degree: int) -> list[dict[int, F]]:
    values = [{0: F(1)}]
    if max_degree == 0:
        return values
    values.append({1: F(1)})
    for ell in range(1, max_degree):
        c_times = {power + 1: value for power, value in values[ell].items()}
        numerator = add(
            scale(c_times, F(2 * ell + 1)),
            scale(values[ell - 1], F(-ell)),
        )
        values.append(scale(numerator, F(1, ell + 1)))
    return values


def canonical_beta_from_modes(amplitudes: dict[int, F]) -> F:
    """Evaluate beta = 1/2 int[c*N_r - A(A*c-(1-c^2)B)] dc exactly."""
    if not amplitudes:
        return F(0)
    if any(ell < 1 for ell in amplitudes):
        raise ValueError("only positive poloidal degrees are supported")

    legendre = legendre_polys(max(amplitudes))
    A: dict[int, F] = {}
    B: dict[int, F] = {}
    for ell, amplitude in amplitudes.items():
        A = add(A, scale(legendre[ell], amplitude))
        B = add(B, scale(deriv(legendre[ell]), -amplitude / F(ell * (ell + 1))))

    one_minus_c2 = {0: F(1), 2: F(-1)}
    N_r = scale(mul(A, A), F(-1))
    N_r = add(N_r, scale(mul(mul(one_minus_c2, B), deriv(A)), F(-1)))
    N_r = add(N_r, scale(mul(mul(one_minus_c2, B), B), F(-1)))

    c_N_r = mul({1: F(1)}, N_r)
    A_times_bracket = mul(
        A,
        add(mul(A, {1: F(1)}), scale(mul(one_minus_c2, B), F(-1))),
    )
    integrand = add(c_N_r, scale(A_times_bracket, F(-1)))
    return integral_minus1_1(integrand) / 2


def beta_from_global_stress_formula(amplitudes: dict[int, F]) -> F:
    """Evaluate beta = -1/2 int[c*|A|^2 + 2*A*(1-c^2)*B] dc."""
    if not amplitudes:
        return F(0)
    if any(ell < 1 for ell in amplitudes):
        raise ValueError("only positive poloidal degrees are supported")
    legendre = legendre_polys(max(amplitudes))
    A: dict[int, F] = {}
    B: dict[int, F] = {}
    for ell, amplitude in amplitudes.items():
        A = add(A, scale(legendre[ell], amplitude))
        B = add(B, scale(deriv(legendre[ell]), -amplitude / F(ell * (ell + 1))))
    one_minus_c2 = {0: F(1), 2: F(-1)}
    magnitude_squared = add(mul(A, A), mul(one_minus_c2, mul(B, B)))
    integrand = add(
        mul({1: F(1)}, magnitude_squared),
        scale(mul(A, mul(one_minus_c2, B)), F(2)),
    )
    return -integral_minus1_1(integrand) / 2


def adjacent_mode_formula(amplitudes: dict[int, F]) -> F:
    if not amplitudes:
        return F(0)
    return sum(
        (
            -F(2 * (ell * ell + 2 * ell + 2), (ell + 1) * (2 * ell + 1) * (2 * ell + 3))
            * amplitudes.get(ell, F(0))
            * amplitudes.get(ell + 1, F(0))
            for ell in range(1, max(amplitudes))
        ),
        F(0),
    )


def check_pair_selection() -> int:
    checked = 0
    for ell in range(1, 11):
        for other in range(1, 11):
            amplitudes = {ell: F(1), other: F(1)}
            observed = canonical_beta_from_modes(amplitudes)
            stress_moment = beta_from_global_stress_formula(amplitudes)
            assert observed == stress_moment, (ell, other, observed, stress_moment)
            if abs(ell - other) == 1:
                lower = min(ell, other)
                expected = -F(
                    2 * (lower * lower + 2 * lower + 2),
                    (lower + 1) * (2 * lower + 1) * (2 * lower + 3),
                )
            else:
                expected = F(0)
            assert observed == expected, (ell, other, observed, expected)
            checked += 1
    return checked


def check_multimode_sums() -> int:
    checked = 0
    for max_degree in range(2, 13):
        amplitudes = {
            ell: F((-1) ** ell * (ell + 1), ell + 2)
            for ell in range(1, max_degree + 1)
        }
        observed = canonical_beta_from_modes(amplitudes)
        stress_moment = beta_from_global_stress_formula(amplitudes)
        expected = adjacent_mode_formula(amplitudes)
        assert observed == stress_moment == expected, (max_degree, observed, stress_moment, expected)
        checked += 1

    # A sparse P1+P2+P4 tail has no P3 neighbor, so P4 does not alter beta.
    amplitudes = {1: F(2, 3), 2: F(-5, 7), 4: F(11, 13)}
    sparse_beta = canonical_beta_from_modes(amplitudes)
    assert sparse_beta == beta_from_global_stress_formula(amplitudes)
    assert sparse_beta == -amplitudes[1] * amplitudes[2] / 3
    checked += 1
    return checked


def check_two_mode_resonance() -> int:
    samples = (
        (F(1), F(1), F(1)),
        (F(1, 2), F(-2, 3), F(3, 2)),
        (F(3, 2), F(-1), F(1, 2)),
        (F(2, 5), F(7, 4), F(5, 3)),
        (F(-3, 7), F(5, 9), F(11, 6)),
    )
    for a1, a2, nu in samples:
        beta = canonical_beta_from_modes({1: a1, 2: a2})
        assert beta == -a1 * a2 / 3
        full = two_mode.check_case(a1, a2, nu, beta)
        reduced = -a1 * (279 * a1**2 + 247 * a2**2 - 1296 * nu * a2) / 30
        assert full == reduced, (a1, a2, nu, beta, full, reduced)

    # The P2/P4 dipole coupling -6 beta a2 - 20 beta a4 gets a canonical value.
    for a1, a2, a4 in (
        (F(1), F(2), F(3)),
        (F(-2, 3), F(5, 7), F(-4, 9)),
        (F(7, 5), F(-3, 8), F(2, 11)),
    ):
        beta = canonical_beta_from_modes({1: a1, 2: a2, 4: a4})
        coupling = -6 * beta * a2 - 20 * beta * a4
        expected = 2 * a1 * a2**2 + F(20, 3) * a1 * a2 * a4
        assert coupling == expected
    return len(samples) + 3


def check_cancellation_locus() -> None:
    # A rational point on the canonical no-log locus: a1=a2=1, nu=263/648.
    a1, a2, nu = F(1), F(1), F(263, 648)
    beta = canonical_beta_from_modes({1: a1, 2: a2})
    assert beta == F(-1, 3)
    assert two_mode.check_case(a1, a2, nu, beta) == 0

    # For a1=nu and a2=kappa*nu, kappa solves
    # 247*kappa^2 - 1296*kappa + 279 = 0.
    discriminant = 1296**2 - 4 * 247 * 279
    assert discriminant == 1_403_964 == 36 * 38_999
    # Verify kappa=(648 +/- 3*sqrt(38999))/247 in Q(sqrt(38999)).
    rational_part = 648**2 + 9 * 38_999 - 1296 * 648 + 279 * 247
    radical_part = 2 * 648 * 3 - 1296 * 3
    assert rational_part == 0 and radical_part == 0

    # Pure-mode limits: pure P1 retains its log; pure P2 has no P3 source here.
    for amplitude in (F(1, 2), F(1), F(-3, 2)):
        assert two_mode.check_case(amplitude, F(0), F(5, 4), F(0)) == -F(93, 10) * amplitude**3
        assert two_mode.check_case(F(0), amplitude, F(5, 4), F(0)) == 0


def main() -> None:
    try:
        os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
    except (AttributeError, OSError, ValueError):
        pass

    pair_count = check_pair_selection()
    multimode_count = check_multimode_sums()
    resonance_count = check_two_mode_resonance()
    check_cancellation_locus()
    print(
        "PASS: canonical pressure dipole adjacent-mode identity; "
        f"{pair_count} degree-pair checks, {multimode_count} multi-mode checks, "
        f"{resonance_count} canonical resonance checks"
    )
    print("beta(P1+P2) = -a1*a2/3")
    print("g3_canonical = -a1*(279*a1^2 + 247*a2^2 - 1296*nu*a2)/30")
    print("canonical no-log locus has two positive kappa roots when a1=nu>0")


if __name__ == "__main__":
    main()
