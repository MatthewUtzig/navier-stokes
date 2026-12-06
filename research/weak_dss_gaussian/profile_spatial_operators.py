"""Exact Gaussian-polynomial spatial operators for DSS profile residuals.

A vector field is represented as (P_real,P_imag,lambda), meaning
(P_real+i*P_imag) exp(-lambda*|y|^2). Polynomial coefficients are Fractions.
"""
from fractions import Fraction

from hermite_laguerre_curl_basis import (
    c_add,
    c_deriv_gaussian,
    c_mul,
    c_scale,
    c_sub,
    c_times_real_poly,
    p_add,
    p_deriv,
    p_mul,
    p_var,
)


def vector_add(a, b):
    return tuple(c_add(x, y) for x, y in zip(a, b))


def vector_scale(a, real=Fraction(1), imag=Fraction(0)):
    return tuple(c_scale(x, real=real, imag=imag) for x in a)


def radius_squared_poly():
    x, y, z = (p_var(i) for i in range(3))
    return p_add(p_add(p_mul(x, x), p_mul(y, y)), p_mul(z, z))


def y_dot_gradient(vector_poly, lam=Fraction(1, 2)):
    """Polynomial for (y dot grad)(P exp(-lam*r^2))."""
    coordinates = (p_var(0), p_var(1), p_var(2))
    r2 = radius_squared_poly()
    out = []
    for component in vector_poly:
        value = ({}, {})
        for axis in range(3):
            derivative = (
                p_deriv(component[0], axis),
                p_deriv(component[1], axis),
            )
            value = c_add(value, c_times_real_poly(derivative, coordinates[axis]))
        value = c_sub(value, c_scale(c_times_real_poly(component, r2), real=2 * Fraction(lam)))
        out.append(value)
    return tuple(out)


def laplacian(vector_poly, lam=Fraction(1, 2)):
    """Polynomial for Delta(P exp(-lam*r^2))."""
    coordinates = (p_var(0), p_var(1), p_var(2))
    r2 = radius_squared_poly()
    out = []
    for component in vector_poly:
        delta_real, delta_imag = {}, {}
        ygrad = ({}, {})
        for axis in range(3):
            delta_real = p_add(delta_real, p_deriv(p_deriv(component[0], axis), axis))
            delta_imag = p_add(delta_imag, p_deriv(p_deriv(component[1], axis), axis))
            derivative = (
                p_deriv(component[0], axis),
                p_deriv(component[1], axis),
            )
            ygrad = c_add(ygrad, c_times_real_poly(derivative, coordinates[axis]))
        delta_poly = (delta_real, delta_imag)
        value = c_sub(
            c_sub(
                delta_poly,
                c_scale(ygrad, real=4 * Fraction(lam)),
            ),
            c_scale(component, real=6 * Fraction(lam)),
        )
        value = c_add(
            value,
            c_scale(
                c_times_real_poly(component, r2),
                real=4 * Fraction(lam) ** 2,
            ),
        )
        out.append(value)
    return tuple(out)


def linear_profile_residual(vector_poly, lam=Fraction(1, 2)):
    """Return [1/2 + 1/2(y.grad) - Delta] applied to P exp(-lam*r^2)."""
    return vector_add(
        vector_scale(vector_poly, Fraction(1, 2)),
        vector_add(
            vector_scale(y_dot_gradient(vector_poly, lam), Fraction(1, 2)),
            vector_scale(laplacian(vector_poly, lam), Fraction(-1)),
        ),
    )


def advective_product(
    u_poly, v_poly,
    lam_u=Fraction(1, 2),
    lam_v=Fraction(1, 2),
):
    """Return ((U dot grad)V polynomial, combined Gaussian decay).

    U=P exp(-lam_u*r^2), V=Q exp(-lam_v*r^2).
    """
    out = []
    for j in range(3):
        value = ({}, {})
        for axis in range(3):
            derivative = c_deriv_gaussian(v_poly[j], axis, lam_v)
            value = c_add(value, c_mul(u_poly[axis], derivative))
        out.append(value)
    return tuple(out), Fraction(lam_u) + Fraction(lam_v)


def time_derivative_polynomial(vector_poly, omega):
    """Return i*omega times a complex Fourier-mode vector polynomial."""
    return tuple(c_scale(component, real=0, imag=Fraction(omega))
                 for component in vector_poly)


def curl_of_profile_polynomial(vector_poly, lam=Fraction(1, 2)):
    """Curl of the represented Gaussian vector field."""
    from hermite_laguerre_curl_basis import curl_gaussian_vector
    return curl_gaussian_vector(vector_poly, lam)


def divergence_of_profile_polynomial(vector_poly, lam=Fraction(1, 2)):
    from hermite_laguerre_curl_basis import divergence_gaussian_vector
    return divergence_gaussian_vector(vector_poly, lam)
