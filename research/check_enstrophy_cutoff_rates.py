#!/usr/bin/env python3
"""Exact power-counting audit for radial cutoff errors in the enstrophy identity."""
from dataclasses import dataclass
from fractions import Fraction as F
import json


@dataclass(frozen=True)
class TailExponents:
    alpha: F  # |U| = O(r^-alpha)
    beta: F   # |curl U| = O(r^-beta)
    gamma: F  # |grad curl U| = O(r^-gamma)
    delta: F  # |grad U| = O(r^-delta)


def analyze(t: TailExponents) -> dict:
    powers = {
        "velocity_energy_shell": F(3) - 2 * t.alpha,
        "drift_cutoff": F(3) - 2 * t.beta,
        "transport_cutoff": F(2) - t.alpha - 2 * t.beta,
        "diffusion_cutoff": F(2) - t.beta - t.gamma,
        "stretching_tail": F(3) - 2 * t.beta - t.delta,
        "vorticity_l2_tail": F(3) - 2 * t.beta,
        "gradient_vorticity_l2_tail": F(3) - 2 * t.gamma,
    }
    conditions = {
        "vorticity_l2": t.beta > F(3, 2),
        "gradient_vorticity_l2": t.gamma > F(3, 2),
        "drift_boundary_vanishes": powers["drift_cutoff"] < 0,
        "transport_boundary_vanishes": powers["transport_cutoff"] < 0,
        "diffusion_boundary_vanishes": powers["diffusion_cutoff"] < 0,
        "stretching_integrable": powers["stretching_tail"] < 0,
    }
    return {
        "exponents": {
            "alpha": str(t.alpha), "beta": str(t.beta),
            "gamma": str(t.gamma), "delta": str(t.delta),
        },
        "powers": {name: str(power) for name, power in powers.items()},
        "conditions": conditions,
        "enstrophy_cutoff_closes": all(conditions.values()),
        "velocity_l2_guaranteed": t.alpha > F(3, 2),
    }


def main() -> None:
    candidate = TailExponents(F(1), F(2), F(3), F(2))
    result = analyze(candidate)
    if not result["enstrophy_cutoff_closes"]:
        raise AssertionError("critical candidate exponents should close enstrophy cutoff")
    if result["velocity_l2_guaranteed"]:
        raise AssertionError("r^-1 velocity decay must not be reported as L2-guaranteed")
    expected = {
        "velocity_energy_shell": "1",
        "drift_cutoff": "-1",
        "transport_cutoff": "-3",
        "diffusion_cutoff": "-3",
        "stretching_tail": "-3",
        "vorticity_l2_tail": "-1",
        "gradient_vorticity_l2_tail": "-3",
    }
    if result["powers"] != expected:
        raise AssertionError("unexpected exact power table: " + repr(result["powers"]))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
