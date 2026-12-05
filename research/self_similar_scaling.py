#!/usr/bin/env python3
"""Exact scaling ledger for a 3D backward self-similar Navier-Stokes core.

For tau=T-t and u(t,x)=tau^(-1/2) W(x/sqrt(tau)):
  ||u||_Lp = tau^(3/(2p)-1/2) ||W||_Lp,
  ||u||_{dot H^s} = tau^(1/4-s/2) ||W||_{dot H^s}.

The tail calculations model W(r,omega) ~ r^(-1) A(omega) on an expanding
inner region 1 << r << R(tau), with physical outer cutoff R(tau)=L/sqrt(tau).
They are exact exponent and integral-class calculations, not a PDE solution.
"""
from fractions import Fraction
import argparse
import json


def Q(value):
    return value if isinstance(value, Fraction) else Fraction(value)


def lp_scaling_exponent(p, dimension=3):
    """Exponent beta in ||u||_Lp = tau^beta ||W||_Lp; p=None means infinity."""
    if p is None:
        return Fraction(-1, 2)
    p = Q(p)
    if p <= 0:
        raise ValueError("p must be positive")
    return Fraction(dimension, 1) / (2 * p) - Fraction(1, 2)


def sobolev_l2_scaling_exponent(s):
    """Exponent beta in ||u||_{dot H^s} = tau^beta ||W||_{dot H^s}."""
    return Fraction(1, 4) - Q(s) / 2


def radial_tail_growth_exponent(alpha, p, dimension=3):
    """q=d-alpha*p; the radial integral grows as R^q, log R, or converges."""
    alpha, p = Q(alpha), Q(p)
    if alpha <= 0 or p <= 0:
        raise ValueError("alpha and p must be positive")
    return Fraction(dimension, 1) - alpha * p


def radial_tail_behavior(alpha, p, dimension=3):
    q = radial_tail_growth_exponent(alpha, p, dimension)
    if q > 0:
        return {"kind": "power_growth", "power": str(q)}
    if q == 0:
        return {"kind": "logarithmic_growth", "power": "0"}
    return {"kind": "convergent", "power": str(q)}


def outer_cutoff_scaled_power(alpha, p, dimension=3, tau_prefactor=Fraction(1, 2)):
    """Power of tau in tau^tau_prefactor * integral_0^{L/sqrt(tau)} r^(d-1-alpha*p)dr."""
    q = radial_tail_growth_exponent(alpha, p, dimension)
    if q <= 0:
        raise ValueError("this helper expects a power-divergent radial tail")
    return Q(tau_prefactor) - q / 2


def fourier_tail_radial_exponent(beta, s, dimension=3):
    """Exponent of rho in the radial dot-H^s integral near rho=0.

    If |W_hat(rho)| ~ rho^(-beta), the integrand is
    rho^(dimension - 1 + 2*s - 2*beta).
    """
    return Fraction(dimension - 1, 1) + 2 * Q(s) - 2 * Q(beta)


def fourier_tail_behavior(beta, s, dimension=3):
    exponent = fourier_tail_radial_exponent(beta, s, dimension)
    if exponent > -1:
        return "integrable_at_zero"
    if exponent == -1:
        return "logarithmic_divergence"
    return "power_divergence"


def build_report():
    lp = {
        "p=2": str(lp_scaling_exponent(2)),
        "p=3": str(lp_scaling_exponent(3)),
        "p=6": str(lp_scaling_exponent(6)),
        "p=infinity": str(lp_scaling_exponent(None)),
    }
    sobolev = {
        "s=0": str(sobolev_l2_scaling_exponent(0)),
        "s=1/2": str(sobolev_l2_scaling_exponent(Fraction(1, 2))),
        "s=1": str(sobolev_l2_scaling_exponent(1)),
        "s=2": str(sobolev_l2_scaling_exponent(2)),
    }
    velocity_tail = {
        "p=2": radial_tail_behavior(1, 2),
        "p=3": radial_tail_behavior(1, 3),
        "p=6": radial_tail_behavior(1, 6),
    }
    gradient_tail = {
        "p=2": radial_tail_behavior(2, 2),
    }
    enstrophy_exponent = 2 * sobolev_l2_scaling_exponent(1)
    energy_outer_power = outer_cutoff_scaled_power(1, 2)
    return {
        "schema": "navier_stokes.self_similar_scaling_report.v1",
        "ansatz": "u(t,x)=tau^(-1/2) W(x/sqrt(tau)), tau=T-t",
        "formal_Lp_exponents": lp,
        "formal_homogeneous_Sobolev_L2_exponents": sobolev,
        "velocity_tail_alpha_1_over_r": velocity_tail,
        "gradient_tail_alpha_2_over_r_squared": gradient_tail,
        "outer_matching_model": {
            "physical_outer_radius": "L",
            "rescaled_outer_radius": "R(tau)=L/sqrt(tau)",
            "kinetic_energy_tail_tau_power": str(energy_outer_power),
            "kinetic_energy_tail_interpretation": "bounded order-one contribution for a 1/r velocity tail",
            "critical_L3_cube_growth": "(C_3/2)*log(1/tau) + O(1), C_3=integral_S2 |A(omega)|^3 d omega",
            "critical_L3_norm_growth": "constant*(log(1/tau))^(1/3)",
        },
        "dissipation_model": {
            "gradient_L2_norm_power": str(sobolev_l2_scaling_exponent(1)),
            "enstrophy_power": str(enstrophy_exponent),
            "time_integrable_near_T": enstrophy_exponent > -1,
            "integral_model": "integral_0^epsilon tau^(-1/2) d tau = 2*sqrt(epsilon)",
        },
        "critical_H12_tail_model": {
            "assumed_fourier_tail": "nonzero homogeneous degree -1 vector tail: W_hat(rho,omega)=rho^(-2) B(omega) on R^(-1)<<rho<<1",
            "radial_integrand_exponent": str(fourier_tail_radial_exponent(2, Fraction(1, 2))),
            "truncated_norm_squared_growth": "log R",
            "truncated_norm_growth": "sqrt(log R)",
            "with_R_L_over_sqrt_tau": "sqrt(log(1/tau))",
            "caveat": "the actual vector tail must have a nonzero homogeneous Fourier angular coefficient; verify its divergence-free angular structure",
        },
        "regularity_obstruction": {
            "strong_L3_criterion": "a uniform L^infinity_t L^3_x bound implies regularity under the Escauriaza-Seregin-Sverak hypotheses",
            "exact_self_similar_profile_in_L3": "would have constant L3 norm and is incompatible with blowup under that criterion",
            "1_over_r_tail": "is not in strong L3; the expanding-cutoff model has logarithmically growing L3 norm",
            "weak_L3": "borderline weak-L3 behavior is not the same as the strong-L3 hypothesis; other endpoint criteria still require review",
        },
        "proof_obligations": [
            "extract and prove the actual candidate profile's far-field asymptotics",
            "derive the outer matching scale from the finite-energy solution, not assume it",
            "control the matching error while keeping the forcing identically zero",
            "prove the critical L3 growth or another continuation-norm obstruction",
            "check all applicable Lorentz-space endpoint regularity criteria",
            "compute the actual vector profile low-frequency Fourier coefficient and dot-H^(1/2) behavior",
            "verify the applicable Fujita-Kato critical-norm continuation hypotheses",
            "verify the pressure and energy flux in the matched inner/outer solution",
        ],
        "status": "scaling consistency audit only; not a blowup construction or proof",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    print(json.dumps(build_report(), sort_keys=True,
                     separators=(",", ":") if args.compact else None,
                     indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
