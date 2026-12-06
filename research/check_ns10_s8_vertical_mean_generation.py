#!/usr/bin/env python3
"""Exact-rational algebra check for NS-10-S8 vertical-mean generation."""

from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def trim(poly):
    out = [F(value) for value in poly]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def add(a, b):
    n = max(len(a), len(b))
    return trim([
        (a[i] if i < len(a) else F(0))
        + (b[i] if i < len(b) else F(0))
        for i in range(n)
    ])


def sub(a, b):
    n = max(len(a), len(b))
    return trim([
        (a[i] if i < len(a) else F(0))
        - (b[i] if i < len(b) else F(0))
        for i in range(n)
    ])


def scale(c, poly):
    return trim([F(c) * value for value in poly])


def derivative(poly):
    if len(poly) <= 1:
        return [F(0)]
    return trim([F(i) * poly[i] for i in range(1, len(poly))])


def shift(poly, powers):
    return trim([F(0)] * powers + list(poly))


def radial_derivative(radial_power, poly, gaussian_rate=1):
    """Differentiate r^m P(r^2) exp(-k r^2), retaining exp(-k r^2).

    The result is r^(m-1) [m P + 2 s (P' - k P)] exp(-k s),
    where s=r^2.
    """
    inner = sub(derivative(poly), scale(gaussian_rate, poly))
    return add(scale(radial_power, poly), shift(scale(2, inner), 1))


def main() -> None:
    # Normalize A=int (g')^2 dz to one. The analytical note proves
    # the compact-support axial moments for g=phi', phi in C_c^infinity.
    A = F(1)

    # Psi=f(r)g(z)+h(r)g'(z), f=r^2 exp(-r^2), h=r^4 exp(-r^2).
    # ur=-Psi_z/r and uz=Psi_r/r are divergence-free by construction.
    # Work with polynomial factors in s=r^2 after removing exp(-s).
    f = [F(1)]  # radial power 2
    h = [F(1)]  # radial power 4
    f1 = radial_derivative(2, f)
    f2 = radial_derivative(1, f1)
    h1 = radial_derivative(4, h)
    h2 = radial_derivative(3, h1)
    require(f1 == [F(2), F(-2)], "f' radial polynomial mismatch")
    require(f2 == [F(2), F(-10), F(4)], "f'' radial polynomial mismatch")
    require(h1 == [F(4), F(-2)], "h' radial polynomial mismatch")
    require(h2 == [F(12), F(-18), F(4)], "h'' radial polynomial mismatch")

    # C=int ur*q dz = r^-3 int Psi_z(Psi_rr-Psi_r/r+Psi_zz) dz.
    # Axial integration by parts reduces the numerator to
    # f h'' - h f'' - (f h' - h f')/r.
    first = shift(sub(h2, f2), 2)  # f h'' - h f'', common r^4 factor
    second = shift(sub(h1, f1), 2)  # (f h' - h f')/r, common r^4 factor
    numerator = sub(first, second)
    require(first == [F(0), F(0), F(10), F(-8)],
            "first radial cross-term mismatch")
    require(second == [F(0), F(0), F(2)],
            "second radial cross-term mismatch")
    require(numerator == [F(0), F(0), F(8), F(-8)],
            "radial flux numerator must be 8 r^4 (1-r^2)")

    # Thus C=8 r(1-r^2) exp(-2r^2) for A=1.
    # Differentiate r C with the Gaussian rate k=2.
    flux_polynomial = [F(8), F(-8)]
    radial_flux_divergence = radial_derivative(2, flux_polynomial, gaussian_rate=2)
    require(radial_flux_divergence == [F(16), F(-64), F(32)],
            "r^-1 d_r(r C) polynomial mismatch")

    # Since qbar(0)=0 and int partial_z(eta^2) dz=0, the mean equation gives
    # partial_t qbar(0)=-r^-1 d_r(r C), whose axis value is -16 A.
    mean_time_derivative = scale(-1, radial_flux_divergence)
    require(mean_time_derivative[0] == F(-16),
            "generated mean derivative at r=0 must be nonzero")
    require(mean_time_derivative == [F(-16), F(64), F(-32)],
            "vertical-mean time-derivative polynomial mismatch")

    # Check the exact Young-to-Gronwall coefficient conversion in (5).
    for viscosity in (F(1), F(2, 3), F(5, 4)):
        half_source = F(1) + F(1) / (2 * viscosity)
        full_source = F(2) + F(1) / viscosity
        require(2 * half_source == full_source,
                "mean-mode energy receiver coefficient mismatch")

    # Axis regularity is established in the analytical note from
    # f=O(r^2), h=O(r^4), and u_theta=O(r).

    print("PASS: exact radial derivative and flux polynomial identities")
    print("PASS: exact mean derivative polynomial and nonzero axis value")
    print("PASS: exact Young/Gronwall coefficient conversion")
    print("NOTE: axial moments, streamfunction divergence, and smoothness are proved analytically")


if __name__ == "__main__":
    main()
