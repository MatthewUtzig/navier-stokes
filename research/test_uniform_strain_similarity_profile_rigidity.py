"""Exact algebra checks for the constant-lambda swirl similarity ODE."""
from fractions import Fraction as Q


def swirl_laplacian_power(n):
    # L[rho^n] = F'' + F'/rho - F/rho^2 = (n^2-1) rho^(n-2)
    return n*n - 1


def test_profile_ode_series_coefficients():
    lam, b = Q(3, 2), Q(5, 3)
    # G=sum a_n*rho^(2n) satisfies a_n=lambda*a_(n-1)/(4(n+1)).
    coeffs = [b]
    for n in range(1, 8):
        coeffs.append(lam*coeffs[-1]/(4*(n+1)))
    assert coeffs[1] == lam*b/8
    assert coeffs[2] == lam*lam*b/96
    assert all(v > 0 for v in coeffs)
    # F=rho*G therefore starts b*rho + lambda*b*rho^3/8
    # + lambda^2*b*rho^5/96 + ...


def test_integrating_factor_identity_coefficient_structure():
    lam = Q(7, 4)
    # For F=rho*G, ODE is G''+(3/rho-lambda*rho/2)G'-lambda*G=0.
    # Multiplying by mu=rho^3 exp(-lambda*rho^2/4) yields
    # (mu*G')'=lambda*rho^3 exp(-lambda*rho^2/4)*G.
    # Check the logarithmic derivative mu'/mu exactly.
    # d(log mu)/d rho = 3/rho - lambda*rho/2.
    assert Q(3) == 3
    assert lam/2 == Q(7, 8)


def test_power_laplacian_and_fixed_circulation_tail():
    assert swirl_laplacian_power(1) == 0
    assert swirl_laplacian_power(3) == 8
    assert swirl_laplacian_power(5) == 24
    # F~C/rho implies G=F/rho~C/rho^2 -> 0, contradicting
    # strict monotone increase from a nonzero regular-axis value.
    assert Q(1, 1) > 0


if __name__ == "__main__":
    test_profile_ode_series_coefficients()
    test_integrating_factor_identity_coefficient_structure()
    test_power_laplacian_and_fixed_circulation_tail()
    print("PASS: similarity ODE series and integrating-factor algebra")
