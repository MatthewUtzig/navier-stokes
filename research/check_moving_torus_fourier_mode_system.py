#!/usr/bin/env python3
"""Exact-rational checks for the moving-torus Fourier mode identities."""
from fractions import Fraction as F


Vec = tuple[F, F, F]


def dot(a: Vec, b: Vec) -> F:
    return sum((x * y for x, y in zip(a, b)), F(0))


def scale(c: F, v: Vec) -> Vec:
    return tuple(c * x for x in v)  # type: ignore[return-value]


def add(a: Vec, b: Vec) -> Vec:
    return tuple(x + y for x, y in zip(a, b))  # type: ignore[return-value]


def norm_sq(v: Vec) -> F:
    return dot(v, v)


def projector(k: Vec) -> tuple[tuple[F, F, F], ...]:
    d = norm_sq(k)
    if d == 0:
        raise ValueError("Leray projector is undefined at the zero mode")
    return tuple(
        tuple((F(1) if i == j else F(0)) - k[i] * k[j] / d for j in range(3))
        for i in range(3)
    )


def mat_vec(a: tuple[tuple[F, F, F], ...], v: Vec) -> Vec:
    return tuple(dot(row, v) for row in a)  # type: ignore[return-value]


def main() -> None:
    # Moving lattice: r=sqrt(tau), ell=L/r, k_n=r*kappa*n.
    L = F(3)
    kappa = F(2, 3)  # common positive factor standing for 2*pi/L
    tau_1, tau_2 = F(4), F(1)
    r_1, r_2 = F(2), F(1)
    ell_1, ell_2 = L / r_1, L / r_2
    assert r_1 * ell_1 == L and r_2 * ell_2 == L
    assert ell_2 / ell_1 == 2
    assert r_2 / r_1 == F(1, 2)

    n = (F(1), F(2), F(-1))
    k_1, k_2 = scale(r_1 * kappa, n), scale(r_2 * kappa, n)
    assert k_2 == scale(F(1, 2), k_1)
    assert projector(k_1) == projector(k_2) == projector(n)
    # r'/r=-1/2 gives k'_n + k_n/2=0, the Fourier phase cancellation.
    k_prime = scale(F(-1, 2), k_1)
    drift_wave = scale(F(1, 2), k_1)
    assert add(k_prime, drift_wave) == (F(0), F(0), F(0))

    # Chain rule: V_n=r*u_n, dt/ds=r^2, r'=-r/2.
    r = F(2, 3)
    u_n = (F(1, 3), F(-2, 5), F(7, 11))
    du_n_dt = (F(2, 7), F(3, 8), F(-1, 9))
    v_n = scale(r, u_n)
    dv_n_ds = add(scale(F(-1, 2), v_n), scale(r**3, du_n_dt))
    assert add(dv_n_ds, scale(F(1, 2), v_n)) == scale(r**3, du_n_dt)

    # Convolution scaling:
    # (V_m . k_l) V_l = r^3 (u_m . kappa*l) u_l.
    m, ell = (F(1), F(0), F(0)), (F(0), F(1), F(0))
    u_m, u_ell = (F(0), F(1), F(0)), (F(1), F(0), F(0))
    assert dot(m, u_m) == 0 and dot(ell, u_ell) == 0
    v_m, v_ell = scale(r, u_m), scale(r, u_ell)
    k_ell = scale(r * kappa, ell)
    nonlinear_left = scale(dot(v_m, k_ell), v_ell)
    nonlinear_right = scale(r**3 * dot(u_m, scale(kappa, ell)), u_ell)
    assert nonlinear_left == nonlinear_right

    # Pressure and viscosity have the same r^3 scaling.
    mode = (F(1), F(1), F(0))
    u_mode = (F(1), F(-1), F(0))
    assert dot(mode, u_mode) == 0
    k_mode = scale(r * kappa, mode)
    v_mode = scale(r, u_mode)
    p_mode = F(3, 11)
    P_mode = r**2 * p_mode
    pressure_left = scale(P_mode, k_mode)
    pressure_right = scale(r**3 * p_mode * kappa, mode)
    assert pressure_left == pressure_right
    viscosity_left = scale(norm_sq(k_mode), v_mode)
    viscosity_right = scale(r**3 * kappa**2 * norm_sq(mode), u_mode)
    assert viscosity_left == viscosity_right
    assert mat_vec(projector(k_mode), v_mode) == v_mode

    # Similarity-scale resolution: halving r requires doubling the physical
    # Fourier index to keep |k_n| fixed.
    N_1, N_2 = F(12), F(24)
    assert r_1 * N_1 == r_2 * N_2

    # Pullback and spectral energy coefficients: exp(s)=T/tau, r^2=tau.
    T, tau, nu = F(4), F(4, 9), F(5, 7)
    exp_s = T / tau
    assert exp_s * r**2 == T
    assert exp_s * (r * kappa) ** 2 == T * kappa**2
    assert (F(1, 2) * exp_s) * (2 * nu * (r * kappa) ** 2) == nu * T * kappa**2
    a_sq = tau / L**2
    assert exp_s * a_sq == T / L**2
    assert (L**3 / (2 * tau)) * (2 * nu * tau / L**2) == nu * L
    assert (L**3 / (2 * T)) * (2 * nu * T * kappa**2) == nu * L**3 * kappa**2

    print("PASS: moving period and reciprocal wave-number ratios")
    print("PASS: fixed physical Fourier phase and time-independent Leray projector")
    print("PASS: similarity drift cancels the moving-basis derivative")
    print("PASS: time derivative, convolution, pressure and viscosity scale by r^3")
    print("PASS: similarity-scale resolution requires physical cutoff N(s) ~ exp(s/2)")
    print("PASS: fixed-torus and spectral energy coefficients")
    print("SCOPE: exact algebraic regressions only; no blow-up or regularity theorem")


if __name__ == "__main__":
    main()
