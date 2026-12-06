#!/usr/bin/env python3
"""Exact-rational audit of the corrected weighted DSS energy pairing."""
from fractions import Fraction as F
from random import Random

LAMBDA = F(6479, 57600)
OLD_GAP = F(11, 144)
A0 = F(7, 16)


def require(condition: bool, label: str) -> None:
    if not condition:
        raise RuntimeError(f"FAILED: {label}")


def check(x: F) -> None:
    one = F(1)
    rho = one / (one + x)
    lap_rho = (
        -2 / (one + x) ** 2
        + 8 * x / (one + x) ** 3
        - 4 / (one + x) ** 2
    )
    require(lap_rho == 2 * (x - 3) / (one + x) ** 3, "radial Laplacian")
    require(lap_rho / (2 * rho) == (x - 3) / (one + x) ** 2,
            "Laplacian divided by weight")

    drift = (x - 1) / (4 * (one + x))
    full_potential = drift - (x - 3) / (one + x) ** 2
    expected_b = (x * x - 4 * x + 11) / (4 * (one + x) ** 2)
    require(full_potential == expected_b, "complete weighted potential")
    require(
        full_potential - F(7, 64)
        == (3 * x - 13) ** 2 / (64 * (one + x) ** 2),
        "pointwise fallback square",
    )

    schrodinger_potential = full_potential - 3 / (one + x) ** 2
    require(
        schrodinger_potential
        == (x * x - 4 * x - 1) / (4 * (one + x) ** 2),
        "ground-state Schrödinger potential",
    )

    minus_lap_phi0 = 6 * A0 / (one + x) - (
        4 * A0 * (A0 + 1) * x / (one + x) ** 2
    )
    h = minus_lap_phi0 + schrodinger_potential
    square_form = LAMBDA + (89 * x - 361) ** 2 / (
        57600 * (one + x) ** 2
    )
    require(h == square_form, "exact ground-state square identity")
    require(h >= LAMBDA, "ground-state lower bound")


def main() -> None:
    require(LAMBDA > OLD_GAP > 0, "improved positive rational gap")
    samples = [F(0), F(1), F(3), F(13, 3), F(361, 89), F(100)]
    rng = Random(20261206)
    for _ in range(500):
        samples.append(F(rng.randrange(0, 10001), rng.randrange(1, 1001)))
    for x in samples:
        check(x)
    print(
        "PASS: corrected diffusion-weight pairing, exact ground-state "
        f"square, {len(samples)} rational samples; gap={LAMBDA} > {OLD_GAP}"
    )


if __name__ == "__main__":
    main()
