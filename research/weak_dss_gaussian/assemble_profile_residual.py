"""Finite-mode assembler for pressure-free DSS profile curl residuals.

The input modes are complex polynomial-Gaussian vector fields with exact
rational spatial coefficients and integer (angular weight, time index)
labels. Frequencies are supplied separately; the exact twist formula is
omega_(ell,j)=(2*pi*j-ell*alpha)/P.
"""
from dataclasses import dataclass
from fractions import Fraction

from hermite_laguerre_curl_basis import (
    c_scale,
    curl_gaussian_vector,
    mode_weight,
    potential_mode_polynomial,
)
from profile_spatial_operators import (
    advective_product,
    linear_profile_residual,
    time_derivative_polynomial,
    vector_add,
)
from dot_hminus2_gaussian import (
    l2_gaussian_sum_ball_exact,
)


@dataclass(frozen=True)
class ModeTerm:
    ell: int
    j: int
    decay: Fraction
    vector_poly: tuple


def basis_mode(m, n, k, sigma, j, amplitude=(Fraction(1), Fraction(0))):
    """Create one curl-Hermite mode with a rational complex amplitude."""
    ell = mode_weight(m, sigma)
    potential = potential_mode_polynomial(m, n, k, sigma)
    velocity = curl_gaussian_vector(potential, Fraction(1, 2))
    velocity = tuple(
        c_scale(component, real=amplitude[0], imag=amplitude[1])
        for component in velocity
    )
    return ModeTerm(ell, j, Fraction(1, 2), velocity)


def _add_block(blocks, key, value):
    if key in blocks:
        blocks[key] = vector_add(blocks[key], value)
    else:
        blocks[key] = value


def assemble_profile_residual(modes, omega_by_label):
    """Assemble F=partial_s W + W/2 + (y.grad)W/2 +(W.grad)W-Delta W.

    omega_by_label maps (ell,j) to a rational frequency approximation.
    Returned keys are (ell,j,Gaussian decay); all spatial coefficients
    remain exact Fractions.
    """
    blocks = {}

    for mode in modes:
        label = (mode.ell, mode.j)
        if label not in omega_by_label:
            raise KeyError(f"missing frequency for label {label}")
        linear = linear_profile_residual(mode.vector_poly, mode.decay)
        time = time_derivative_polynomial(
            mode.vector_poly, Fraction(omega_by_label[label])
        )
        _add_block(blocks, (mode.ell, mode.j, mode.decay), vector_add(linear, time))

    for left in modes:
        for right in modes:
            nonlinear, combined_decay = advective_product(
                left.vector_poly,
                right.vector_poly,
                left.decay,
                right.decay,
            )
            key = (left.ell + right.ell, left.j + right.j, combined_decay)
            _add_block(blocks, key, nonlinear)

    return {key: value for key, value in blocks.items() if any(
        component[0] or component[1] for component in value
    )}


def curl_residual_blocks(residual_blocks):
    """Curl each spatial block; curl preserves (ell,j) and Gaussian decay."""
    out = {}
    for (ell, j, decay), vector_poly in residual_blocks.items():
        out[(ell, j, decay)] = curl_gaussian_vector(vector_poly, decay)
    return out


def local_l2_curl_residual_exact(curl_blocks, period=Fraction(1)):
    """Return exact rational moment coefficients for period-integrated norm.

    Rotation/time orthogonality makes distinct (ell,j) blocks orthogonal on
    a rotation-invariant ball over one twist period. The return value is
    (period, {(combined_decay,m): Fraction coefficient}) for the expression
      period * pi * sum c * lambda^(-(m+3/2)) * gamma(m+3/2,lambda*R^2).
    The radius is supplied later to the incomplete-gamma evaluator.
    """
    grouped = {}
    for (ell, j, decay), vector_poly in curl_blocks.items():
        grouped.setdefault((ell, j), []).append((vector_poly, decay))

    total = {}
    for terms in grouped.values():
        exact = l2_gaussian_sum_ball_exact(terms)
        for key, coefficient in exact.items():
            total[key] = total.get(key, Fraction(0)) + coefficient
    return Fraction(period), {key: c for key, c in total.items() if c != 0}
