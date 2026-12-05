#!/usr/bin/env python3
"""Exact-rational regressions for the moving similarity-shell energy budget."""
from fractions import Fraction as F

G = tuple[F, F]                    # Gaussian rational (real, imaginary)
CV = tuple[G, G, G]                # complex 3-vector
Mode = tuple[int, int, int]


def gadd(a: G, b: G) -> G:
    return (a[0] + b[0], a[1] + b[1])


def gmul(a: G, b: G) -> G:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gconj(a: G) -> G:
    return (a[0], -a[1])


def gi(a: G) -> G:
    return (-a[1], a[0])


def gscale(c: F, a: G) -> G:
    return (c * a[0], c * a[1])


def vadd(a: CV, b: CV) -> CV:
    return tuple(gadd(x, y) for x, y in zip(a, b))  # type: ignore[return-value]


def vscale(c: F, v: CV) -> CV:
    return tuple(gscale(c, x) for x in v)  # type: ignore[return-value]


def vi(v: CV) -> CV:
    return tuple(gi(x) for x in v)  # type: ignore[return-value]


def vnorm_sq(v: CV) -> F:
    return sum((x[0] ** 2 + x[1] ** 2 for x in v), F(0))


def vreal_inner(v: CV, w: CV) -> F:
    return sum((gmul(gconj(x), y)[0] for x, y in zip(v, w)), F(0))


def real_dot_mode(v: CV, k: tuple[F, F, F]) -> G:
    total: G = (F(0), F(0))
    for vj, kj in zip(v, k):
        total = gadd(total, gscale(kj, vj))
    return total


def projector(k: tuple[F, F, F]) -> tuple[tuple[F, F, F], ...]:
    d = sum((x * x for x in k), F(0))
    if d == 0:
        raise ValueError("zero mode has no transverse projector")
    return tuple(
        tuple((F(1) if i == j else F(0)) - k[i] * k[j] / d for j in range(3))
        for i in range(3)
    )


def apply_projector(p, v: CV) -> CV:
    out = []
    for row in p:
        value: G = (F(0), F(0))
        for a, x in zip(row, v):
            value = gadd(value, gscale(a, x))
        out.append(value)
    return tuple(out)  # type: ignore[return-value]


def mode_add(a: Mode, b: Mode) -> Mode:
    return tuple(x + y for x, y in zip(a, b))  # type: ignore[return-value]


def mode_scale(c: int, a: Mode) -> Mode:
    return tuple(c * x for x in a)  # type: ignore[return-value]


def conjugate_vector(v: CV) -> CV:
    return tuple(gconj(x) for x in v)  # type: ignore[return-value]


def chi_and_prime(rho: F) -> tuple[F, F]:
    if rho <= 1:
        return F(1), F(0)
    if rho >= 2:
        return F(0), F(0)
    z = rho - 1
    return 1 - 10*z**3 + 15*z**4 - 6*z**5, -30*z**2*(1-z)**2


def convective_mode(q: Mode, modes: list[Mode], coeffs: dict[Mode, CV], alpha: F) -> CV:
    """N_q = sum_{m+l=q} (V_m . (alpha*l)) V_l."""
    total: CV = ((F(0), F(0)), (F(0), F(0)), (F(0), F(0)))
    for m in modes:
        for ell in modes:
            if mode_add(m, ell) != q:
                continue
            k_ell = tuple(alpha * x for x in ell)
            scalar = real_dot_mode(coeffs[m], k_ell)
            term = tuple(gmul(scalar, x) for x in coeffs[ell])
            total = vadd(total, term)  # type: ignore[arg-type]
    return total


def main() -> None:
    # Quintic smootherstep and its exact dilation derivative at rho=3/2.
    rho = F(3, 2)
    c, cp = chi_and_prime(rho)
    rho_prime = -rho / 2
    c_dot = cp * rho_prime
    assert c == F(1, 2)
    assert cp == F(-15, 8)
    assert c_dot == F(45, 32) > 0
    assert c_dot <= F(15, 8)

    # C_chi <= 15/8 follows from |chi'|=30[z(1-z)]^2 <= 15/8,
    # rho/2 <= 1 on the transition interval.
    for z in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        cp_abs = 30 * z**2 * (1-z)**2
        assert cp_abs <= F(15, 8)
        gamma = (1+z) * cp_abs / 2
        assert gamma <= F(15, 8)

    # Similarity prefactor derivative cancels the linear -V/2 damping.
    sample_v: CV = ((F(1), F(1, 2)), (F(-2), F(1, 3)), (F(0), F(1)))
    linear_vprime = vscale(F(-1, 2), sample_v)
    assert 2 * vreal_inner(sample_v, linear_vprime) + vnorm_sq(sample_v) == 0

    # r^-2 |k_n|^2 = kappa^2 |n|^2 and energy is identical in both bases.
    L, r, kappa, nu = F(3), F(1, 2), F(2, 3), F(1, 7)
    n0 = (F(2), F(-1), F(0))
    k0 = tuple(r * kappa * x for x in n0)
    norm_k0 = sum((x*x for x in k0), F(0))
    norm_n0 = sum((x*x for x in n0), F(0))
    assert norm_k0 / r**2 == kappa**2 * norm_n0
    u_abs_sq, v_abs_sq = F(7, 5), r**2 * F(7, 5)
    assert (L**3 / (2*r**2)) * c * v_abs_sq == (L**3 / 2) * c * u_abs_sq
    assert nu * L**3 / r**2 * norm_k0 == nu * L**3 * kappa**2 * norm_n0

    # Explicit real-valued, divergence-free six-mode Galerkin field.
    # The mode lengths 3, 4, 5 make all filter arguments rational when
    # alpha=r*kappa=1/3 and K=1.
    m, ell, q = (3, 0, 0), (0, 4, 0), (3, 4, 0)
    V: dict[Mode, CV] = {
        m: ((F(0), F(0)), (F(1), F(1)), (F(1), F(0))),
        ell: ((F(1), F(1)), (F(0), F(0)), (F(0), F(1))),
        q: ((F(4), F(0)), (F(-3), F(0)), (F(1), F(1))),
    }
    for mode in (m, ell, q):
        V[mode_scale(-1, mode)] = conjugate_vector(V[mode])
    modes = list(V)
    for mode, coeff in V.items():
        assert real_dot_mode(coeff, tuple(F(x) for x in mode)) == (F(0), F(0))

    L, r, kappa, K, nu = F(3), F(1, 2), F(2, 3), F(1), F(1, 7)
    alpha = r * kappa
    chi_n: dict[Mode, F] = {}
    chi_dot_n: dict[Mode, F] = {}
    k_n: dict[Mode, tuple[F, F, F]] = {}
    N_n: dict[Mode, CV] = {}
    Vprime: dict[Mode, CV] = {}
    for mode in modes:
        k = tuple(alpha * x for x in mode)
        k_n[mode] = k
        # All chosen mode lengths are integers (3, 4, 5).
        mode_length = F(3) if mode in (m, mode_scale(-1, m)) else (
            F(4) if mode in (ell, mode_scale(-1, ell)) else F(5)
        )
        rho_n = alpha * mode_length / K
        chi_n[mode], cp_n = chi_and_prime(rho_n)
        chi_dot_n[mode] = -rho_n * cp_n / 2
        N_n[mode] = convective_mode(mode, modes, V, alpha)
        Pn = projector(k)
        projected = apply_projector(Pn, N_n[mode])
        assert vreal_inner(V[mode], vi(projected)) == vreal_inner(V[mode], vi(N_n[mode]))
        vprime = vadd(
            vadd(vscale(F(-1, 2), V[mode]), vscale(F(-1), vi(projected))),
            vscale(-nu * sum((x*x for x in k), F(0)), V[mode]),
        )
        Vprime[mode] = vprime

    # The full Galerkin convective term conserves total energy.
    transfers = {mode: vreal_inner(V[mode], vi(N_n[mode])) for mode in modes}
    assert sum(transfers.values(), F(0)) == 0
    assert any(value != 0 for value in transfers.values())

    # Differentiate E_K=L^3/(2 r^2) sum chi_n |V_n|^2 directly,
    # then compare with G_K - Phi_K - D_K.
    prefactor = L**3 / (2 * r**2)
    Eprime = F(0)
    G = F(0)
    Phi = F(0)
    D = F(0)
    for mode in modes:
        norm_v = vnorm_sq(V[mode])
        norm_k = sum((x*x for x in k_n[mode]), F(0))
        sprime = 2 * vreal_inner(V[mode], Vprime[mode])
        Eprime += prefactor * (
            chi_dot_n[mode] * norm_v + chi_n[mode] * (sprime + norm_v)
        )
        G += prefactor * chi_dot_n[mode] * norm_v
        Phi += (L**3 / r**2) * chi_n[mode] * transfers[mode]
        D += (nu * L**3 / r**2) * chi_n[mode] * norm_k * norm_v
    assert Eprime == G - Phi - D
    assert G > 0 and Phi > 0 and D > 0

    # The same smooth filter gives the expected rational values on the
    # 3-4-5 triad: rho=(1,4/3,5/3), chi=(1,64/81,17/81).
    assert chi_n[m] == 1
    assert chi_n[ell] == F(64, 81)
    assert chi_n[q] == F(17, 81)
    assert chi_dot_n[m] == 0
    assert chi_dot_n[ell] == F(80, 81)
    assert chi_dot_n[q] == F(100, 81)

    print("PASS: quintic filter, exact derivative, positive dilation drift and C_chi bound")
    print("PASS: linear similarity damping cancels the physical-energy prefactor derivative")
    print("PASS: filtered dissipation and physical/moving Fourier energy coefficients")
    print("PASS: exact divergence-free Galerkin triad conserves total nonlinear energy")
    print("PASS: Leray projection does not alter the nonlinear energy pairing")
    print("PASS: full moving-shell filtered energy balance E_K' + V_K = G_K - Phi_K")
    print("SCOPE: exact algebraic regressions only; no positive-defect or blow-up theorem")


if __name__ == "__main__":
    main()
