"""Exact-rational audit of the energy-assisted weak-L3 pressure receipt."""

from fractions import Fraction


def verify_bounds():
    sqrt3_lower = Fraction(5, 3)
    sqrt2_upper = Fraction(10, 7)
    cube_root_upper = Fraction(13, 8)

    # NS-24 rank-one pressure-flux constant:
    # 8/sqrt(3) * (4 pi/3)^(1/3) < 39/5 < 8.
    c_vel_upper = 8 / sqrt3_lower * cube_root_upper
    assert c_vel_upper == Fraction(39, 5)
    assert c_vel_upper < 8

    # Example decay exponent sigma=3/4 (epsilon=1/4):
    # 2^(-2 epsilon) = 2^(-1/2) < 3/4, since 1/2 < 9/16.
    assert Fraction(1, 2) < Fraction(9, 16)
    sum_e2_over_tau_factor = Fraction(1, 1) / (1 - Fraction(3, 4))
    assert sum_e2_over_tau_factor == 4

    # 2^(-sigma) = 2^(-3/4) < 3/5 because (5/3)^4 < 8.
    assert Fraction(625, 81) < 8
    sum_e_factor = Fraction(1, 1) / (1 - Fraction(3, 5))
    assert sum_e_factor == Fraction(5, 2)

    # Dyadic physical time scales sum to 2 tau_0.
    sum_tau_factor = Fraction(2, 1)

    return {
        "C_vel_flux_upper": c_vel_upper,
        "sigma_example": Fraction(3, 4),
        "sum_e2_over_tau_factor": sum_e2_over_tau_factor,
        "sum_e_factor": sum_e_factor,
        "sum_tau_factor": sum_tau_factor,
    }


if __name__ == "__main__":
    import json

    print(json.dumps({key: str(value) for key, value in verify_bounds().items()}, indent=2))
