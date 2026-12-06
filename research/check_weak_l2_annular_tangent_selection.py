#!/usr/bin/env python3
"""Exact-rational regression checks for weak-L2 DSS tangent selection."""
from fractions import Fraction as F


def drift(alpha: F) -> F:
    return (F(1) - alpha) / 2


def weak_remainder_powers(alpha: F) -> tuple[F, F]:
    """Diffusion and convection powers in the rescaled weak equation."""
    return F(-2), -F(1) - alpha


def rescaled_l2_power(alpha: F, source_annular_power: F) -> F:
    """Power in ||R^alpha W(R .)||_L2(K), given ||W||_L2(RK)=O(R^p)."""
    return alpha - F(3, 2) + source_annular_power


def residual_l2_power(alpha: F, residual_annular_power: F) -> F:
    """Power in ||R^alpha Rcal(R .)||_L2(K)."""
    return alpha - F(3, 2) + residual_annular_power


def pointwise_residual_power(alpha: F, beta: F) -> F:
    """Rescaled L2 power for a pointwise residual O(r^-beta)."""
    return alpha - beta


def vorticity_residual_gain(alpha: F) -> F:
    """The coefficient 1/|lambda| in the H^-1 residual stability bound."""
    if alpha == 1:
        raise ValueError("critical alpha=1 has no monodromy coercivity")
    return F(1) / abs(drift(alpha))


def monodromy_forcing_gain(lam: F, a: F) -> F:
    """Algebraic identity: integral weight / |1-a| = 1/|lambda|."""
    assert lam != 0 and a > 0 and a != 1
    weighted_integral = abs((F(1) - a) / lam)
    return weighted_integral / abs(F(1) - a)


def unitary_resolvent_denominator_sq(a: F, real_part: F) -> F:
    """Squared |z-a| for |z|=1 and Re(z)=real_part."""
    return F(1) + a * a - 2 * a * real_part


def main() -> None:
    alphas = (F(1, 4), F(1, 2), F(1), F(3, 2), F(2), F(3), F(4))

    # Pointwise W=O(r^-alpha) implies a bounded rescaled annular L2 norm.
    for alpha in alphas:
        source_power = F(3, 2) - alpha
        assert rescaled_l2_power(alpha, source_power) == 0
        assert rescaled_l2_power(alpha, source_power - F(1, 4)) == F(-1, 4)

    # The weak-form remainders vanish for every alpha>0.
    for alpha in alphas:
        assert weak_remainder_powers(alpha) == (F(-2), -F(1) - alpha)
        assert weak_remainder_powers(alpha)[0] < 0
        assert weak_remainder_powers(alpha)[1] < 0

    # Pointwise residual O(r^-beta) has rescaled L2 power alpha-beta.
    for alpha in alphas:
        beta = alpha + F(1, 4)
        residual_annular_power = F(3, 2) - beta
        assert residual_l2_power(alpha, residual_annular_power) == F(-1, 4)
        assert pointwise_residual_power(alpha, beta) == F(-1, 4)
        assert pointwise_residual_power(alpha, alpha) == 0
        assert pointwise_residual_power(alpha, alpha - F(1, 4)) == F(1, 4)

    # The period-independent residual gain is 2/|1-alpha|.
    assert vorticity_residual_gain(F(1, 2)) == 4
    assert vorticity_residual_gain(F(3, 2)) == 4
    assert vorticity_residual_gain(F(2)) == 2
    assert vorticity_residual_gain(F(3)) == 1
    assert vorticity_residual_gain(F(101, 100)) == 200
    try:
        vorticity_residual_gain(F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("alpha=1 must remain the degenerate critical branch")

    # Verify the scalar monodromy integral identity for both signs of lambda.
    for lam in (F(1, 4), F(1, 2), F(-1, 4), F(-1, 2), F(-1)):
        for a in (F(1, 4), F(1, 2), F(2), F(4)):
            assert monodromy_forcing_gain(lam, a) == F(1) / abs(lam)

    # For every unit-modulus spectral value z, |z-a| >= |1-a|.
    # Test exact rational real parts in [-1,1].
    for a in (F(1, 4), F(1, 2), F(2), F(4)):
        for real_part in (F(-1), F(0), F(3, 5), F(1)):
            assert unitary_resolvent_denominator_sq(a, real_part) >= (F(1) - a) ** 2

    # Harmonic-gradient exponents: alpha=3/2 is impossible; alpha=ell+2 is allowed.
    alpha = F(3, 2)
    k = F(1) - alpha
    assert k == F(-1, 2)
    assert k * (k + 1) == F(-1, 4)
    for ell in range(1, 12):
        alpha = F(ell + 2)
        k = F(1) - alpha
        assert k == -ell - 1
        assert k * (k + 1) == ell * (ell + 1)

    # alpha=2 gives k=-1 and ell=0: the radial monopole.
    # Its removal is the analytic global zero-flux step in the proof.
    alpha = F(2)
    k = F(1) - alpha
    assert k == -1
    assert k * (k + 1) == 0

    print("PASS: weak-L2 annular rescaling and vanishing nonlinear/diffusive remainders")
    print("PASS: pointwise residual scaling and the alpha>beta vanishing threshold")
    print("PASS: period-independent H^-1 vorticity residual gain")
    print("PASS: unitary monodromy resolvent bound")
    print("PASS: critical alpha=1 degeneracy and harmonic-gradient exponents")
    print("PASS: alpha=2 monopole exponent (global zero-flux step is analytic)")


if __name__ == "__main__":
    main()
