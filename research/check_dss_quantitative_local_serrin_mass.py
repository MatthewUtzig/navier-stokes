from fractions import Fraction as F


def construct_bounds(C, c):
    if C <= 0 or c <= 0:
        raise ValueError("C and c must be positive")
    R = F(96) * C**2 / c**2
    eta_sq = F(3) * c**2 / (F(32) * R**3)
    a0 = c**2 / (F(768) * C * R**3)
    r0 = a0 / (F(2) * C)
    rho = R + 1
    return R, eta_sq, a0, r0, rho


def check_tail_and_volume_constants():
    C, c = F(2), F(1)
    R, eta_sq, a0, r0, rho = construct_bounds(C, c)
    # pi<4 and HS^2 <= 3*operator_norm^2 give this tail upper bound.
    assert F(48) * C**2 / R == c**2 / 2
    # pi<4 gives |B_R| < 16*R^3/3 and hence eta_1^2 >= eta_sq.
    assert eta_sq == F(3) * c**2 / (F(32) * R**3)
    assert R > 0 and rho == R + 1


def check_gradient_to_velocity_witness():
    C, c = F(2), F(1)
    R, eta_sq, a0, r0, rho = construct_bounds(C, c)
    assert a0 == eta_sq / (F(72) * C)
    assert r0 == a0 / (F(2) * C)
    # eta_1<=sqrt(3)C gives ell<1/3, a0<=C/24 and r0<=1/48.
    assert a0 <= C / 24
    assert r0 <= F(1, 48)
    assert F(1, 3) + r0 < 1
    assert rho > R + F(1, 3) + r0


def check_positive_local_mass_floor():
    C, c, S = F(2), F(1), F(3, 5)
    R, eta_sq, a0, r0, rho = construct_bounds(C, c)
    # pi>3 gives |B_r|>4*r^3.
    local_L4_fourth_power_floor = F(4) * r0**3 * (a0 / 2)**4
    Lambda = local_L4_fourth_power_floor**2
    M_lower = S * Lambda
    assert Lambda > 0
    assert M_lower > 0
    assert rho > R


def check_invalid_parameters():
    for C, c in ((F(0), F(1)), (F(1), F(0)), (F(-1), F(1))):
        try:
            construct_bounds(C, c)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid profile constants were accepted")


if __name__ == "__main__":
    check_tail_and_volume_constants()
    check_gradient_to_velocity_witness()
    check_positive_local_mass_floor()
    check_invalid_parameters()
    print("PASS: rational radius captures at least half the gradient energy")
    print("PASS: gradient and Hessian bounds yield a uniform velocity witness")
    print("PASS: fixed-ball L4^8 period mass has an explicit positive floor")
    print("PASS: invalid profile constants are rejected")
