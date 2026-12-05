#!/usr/bin/env python3
"""Algebraic regression for relative-periodic Navier-Stokes profile scaling.

This deliberately uses synthetic smooth profiles. It checks only the
similarity-variable identities and blow-up sequence; it is not a PDE solver,
a profile-existence proof, or a numerical certificate.
"""
from __future__ import annotations

from math import cos, exp, isclose, log, pi, sqrt
from typing import Iterable

Vector = tuple[float, float, float]


def rotate_z(angle: float, x: Vector) -> Vector:
    from math import cos, sin

    c, s = cos(angle), sin(angle)
    return (c * x[0] - s * x[1], s * x[0] + c * x[1], x[2])


def norm(x: Iterable[float]) -> float:
    return sqrt(sum(value * value for value in x))


def base_profile(y: Vector) -> Vector:
    """A smooth, nonzero test field; no Navier-Stokes claim is made."""
    r2 = sum(value * value for value in y)
    g = exp(-r2)
    return (g * (1.0 + 0.2 * y[0]), g * (0.3 + y[1]), g * (-0.2 + y[2]))


def relative_profile(s: float, y: Vector, period: float, angle: float) -> Vector:
    """W(s+S,y) = R_angle W(s,R_angle^{-1} y)."""
    phase = angle * s / period
    time_factor = 1.0 + 0.2 * cos(2.0 * pi * s / period)
    rotated = rotate_z(phase, base_profile(rotate_z(-phase, y)))
    return tuple(time_factor * value for value in rotated)


def physical_field(t: float, x: Vector, terminal_time: float,
                   period: float, angle: float) -> Vector:
    tau = terminal_time - t
    if tau <= 0.0:
        raise ValueError("physical_field is defined only for t < T")
    s = log(terminal_time / tau)
    y = tuple(value / sqrt(tau) for value in x)
    profile_value = relative_profile(s, y, period, angle)
    return tuple(value / sqrt(tau) for value in profile_value)


def assert_close_vectors(left: Vector, right: Vector, *, tol: float = 2e-11) -> None:
    for a, b in zip(left, right):
        assert isclose(a, b, rel_tol=tol, abs_tol=tol), (left, right)


def check_relative_periodicity() -> None:
    for period in (0.23, 0.7, 1.4):
        for angle in (2.0 * pi / 5.0, sqrt(2.0)):
            s = 0.31 * period
            y = (0.21, -0.37, 0.48)
            rotated_y = rotate_z(angle, y)
            lhs = relative_profile(s + period, rotated_y, period, angle)
            rhs = rotate_z(angle, relative_profile(s, y, period, angle))
            assert_close_vectors(lhs, rhs)


def check_rotating_blowup_sequence() -> None:
    terminal_time = 1.7
    y0 = (0.21, -0.37, 0.48)
    s0_fraction = 0.31

    # Exercise both a finite-order rotation and an infinite-order rotation.
    # No finite-order assumption is used by the sequence identity.
    for period, angle in ((0.23, 2.0 * pi / 5.0), (0.7, sqrt(2.0))):
        s0 = s0_fraction * period
        w0 = relative_profile(s0, y0, period, angle)
        assert norm(w0) > 0.0
        previous_time = 0.0
        previous_amplitude = 0.0
        previous_radius = float("inf")
        previous_tau = float("inf")

        for n in range(7):
            sn = s0 + n * period
            tau_n = terminal_time * exp(-sn)
            tn = terminal_time - tau_n
            yn = rotate_z(n * angle, y0)
            xn = tuple(sqrt(tau_n) * value for value in yn)
            observed = physical_field(tn, xn, terminal_time, period, angle)
            expected = tuple(exp(sn / 2.0) / sqrt(terminal_time) * value
                             for value in rotate_z(n * angle, w0))
            assert_close_vectors(observed, expected)
            assert isclose(norm(observed) * sqrt(tau_n), norm(w0),
                           rel_tol=2e-11, abs_tol=2e-11)
            assert norm(xn) < previous_radius
            assert tau_n < previous_tau
            assert tn > previous_time
            assert norm(observed) > previous_amplitude
            previous_radius = norm(xn)
            previous_tau = tau_n
            previous_time = tn
            previous_amplitude = norm(observed)

        assert previous_time < terminal_time
        assert previous_radius < sqrt(terminal_time) * norm(y0)


def check_unrotated_dss_law() -> None:
    terminal_time = 2.3
    x = (0.4, -0.2, 0.7)
    for period in (0.23, 0.7, 1.4):
        lam = exp(period / 2.0)
        for tau in (-0.17, -0.9, -2.1):
            left = physical_field(terminal_time + tau, x, terminal_time, period, 0.0)
            scaled_x = tuple(lam * value for value in x)
            scaled_tau = lam * lam * tau
            right_raw = physical_field(
                terminal_time + scaled_tau, scaled_x, terminal_time, period, 0.0
            )
            right = tuple(lam * value for value in right_raw)
            assert_close_vectors(left, right)


def main() -> None:
    check_relative_periodicity()
    check_rotating_blowup_sequence()
    check_unrotated_dss_law()
    print("PASS: relative periodicity, rotating blow-up sequence, and unrotated DSS law")


if __name__ == "__main__":
    main()
