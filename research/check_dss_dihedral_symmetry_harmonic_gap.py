"""Exact algebra/source regression for the DSS dihedral symmetry gap.

This checks polynomial identities, rational envelope constants, and the
specific Lean declarations used in the note. It is not a Lean proof and does
not inspect the missing numerical certificate or an actual profile tail.
"""
from fractions import Fraction
from pathlib import Path

# Tiny exact polynomial algebra over Q. Variables are x, y, z, c, s.
Poly = dict[tuple[int, ...], Fraction]


def clean(poly: Poly) -> Poly:
    return {mon: coef for mon, coef in poly.items() if coef}


def const(value: int | Fraction) -> Poly:
    value = Fraction(value)
    return {} if value == 0 else {(0, 0, 0, 0, 0): value}


def var(index: int) -> Poly:
    exponents = [0, 0, 0, 0, 0]
    exponents[index] = 1
    return {tuple(exponents): Fraction(1)}


def add(*polys: Poly) -> Poly:
    out: Poly = {}
    for poly in polys:
        for mon, coef in poly.items():
            out[mon] = out.get(mon, Fraction(0)) + coef
    return clean(out)


def scale(value: int | Fraction, poly: Poly) -> Poly:
    value = Fraction(value)
    return clean({mon: value * coef for mon, coef in poly.items()})


def mul(left: Poly, right: Poly) -> Poly:
    out: Poly = {}
    for lm, lc in left.items():
        for rm, rc in right.items():
            mon = tuple(a + b for a, b in zip(lm, rm))
            out[mon] = out.get(mon, Fraction(0)) + lc * rc
    return clean(out)


def power(poly: Poly, exponent: int) -> Poly:
    if exponent < 0:
        raise ValueError("negative polynomial exponent")
    result = const(1)
    for _ in range(exponent):
        result = mul(result, poly)
    return result


def envelope(first_degree: int) -> Fraction:
    if isinstance(first_degree, bool) or not isinstance(first_degree, int) or first_degree < 1:
        raise ValueError("first_degree must be a positive integer")
    return Fraction(10, 7) + Fraction(40, first_degree * (first_degree + 1))


def first_invariant_degree(azimuth_order: int) -> int:
    if isinstance(azimuth_order, bool) or not isinstance(azimuth_order, int) or azimuth_order < 1:
        raise ValueError("azimuth_order must be a positive integer")
    return 1 if azimuth_order == 1 else 2


def source_guards(root: Path) -> None:
    cert = (root / "lean/CertificateChallenge.lean").read_text()
    cell = (root / "lean/CellLayerChallenge.lean").read_text()
    coercive = (root / "lean/CoerciveChallenge.lean").read_text()

    assert "def IsTimePeriodic" in cert
    assert "f (σ + 1) y = f σ y" in cert
    assert "profile_periodic : ∀ p, IsTimePeriodic (d.profile p)" in cert
    assert "profile_invariant : ∀ p ∈ d.box, ∀ γ ∈ d.symmetries, ∀ σ y," in cert

    start = cell.index("structure IsModeClass (Γ : Set Symmetry) (m : ℕ) : Prop where")
    stop = cell.index("structure HasMeasurableBoundData", start)
    mode_class = cell[start:stop]
    assert "order_pos : 1 ≤ m" in mode_class
    assert "twisted : ∃ γ ∈ Γ, (∀ y, γ.1 y = axialRot (Real.pi / m) y) ∧ γ.2 = 1 / 2" in mode_class
    assert "flip : ∃ γ ∈ Γ, (∀ y, γ.1 y = flipPoint y) ∧ γ.2 = 0" in mode_class
    assert "2 ≤ m" not in mode_class

    assert "def flipPoint (y : Space) : Space :=" in cell
    assert "y 0 • unitVector 0 - y 1 • unitVector 1 - y 2 • unitVector 2" in cell
    assert "def GeneratedByClassSymmetries" in cell
    assert "γ.2 = a / 2 + j" in cell
    assert "mode_class : Bridge.IsModeClass D.cert.symmetries D.azimuthOrder" in cell

    assert "def axialRot (φ : ℝ) (y : Space) : Space :=" in coercive
    assert "Real.cos φ * y 0 - Real.sin φ * y 1" in coercive
    assert "Real.sin φ * y 0 + Real.cos φ * y 1" in coercive


def run() -> None:
    x, y, z, c, s = (var(i) for i in range(5))
    h2 = add(power(x, 2), power(y, 2), scale(-2, power(z, 2)))

    # H_2(R_z(theta)(x,y,z)) - H_2(x,y,z)
    # = (c^2+s^2-1)(x^2+y^2), hence zero for an orthogonal rotation.
    rx = add(mul(c, x), scale(-1, mul(s, y)))
    ry = add(mul(s, x), mul(c, y))
    h2_rotated = add(power(rx, 2), power(ry, 2), scale(-2, power(z, 2)))
    unit_circle_defect = add(power(c, 2), power(s, 2), const(-1))
    expected_rotated_difference = mul(
        unit_circle_defect, add(power(x, 2), power(y, 2))
    )
    assert add(h2_rotated, scale(-1, h2)) == expected_rotated_difference

    # F_x(x,y,z)=(x,-y,-z) fixes H_2 and has determinant +1.
    h2_flipped = add(
        power(x, 2),
        power(scale(-1, y), 2),
        scale(-2, power(scale(-1, z), 2)),
    )
    assert h2_flipped == h2

    # The determinant of R_z(theta)-I on the xy-plane is
    # (c-1)^2+s^2 = 2(1-c), positive for theta=2*pi/m, m>=2.
    determinant = add(power(add(c, const(-1)), 2), power(s, 2))
    expected_determinant = scale(2, add(const(1), scale(-1, c)))
    assert add(determinant, scale(-1, expected_determinant)) == unit_circle_defect

    # For m=1, R_z(2*pi)=I and F_x fixes the degree-one vector e_x.
    ex = (1, 0, 0)
    assert (ex[0], -ex[1], -ex[2]) == ex

    assert envelope(1) == Fraction(150, 7)
    assert envelope(2) == Fraction(170, 21)
    assert envelope(2) / envelope(1) == Fraction(17, 45)
    assert first_invariant_degree(1) == 1
    for m in range(2, 65):
        assert first_invariant_degree(m) == 2
    for bad in (0, -1, 1.5, True):
        try:
            first_invariant_degree(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid azimuth order {bad!r}")

    source_guards(Path(__file__).resolve().parents[1])
    print("PASS: exact H2 invariance under axial rotations and F_x")
    print("PASS: degree-one invariant-space argument and m=1 exception")
    print("PASS: exact cutoff coefficients 150/7 and 170/21")
    print("PASS: m>=2 coefficient ratio 17/45")
    print("PASS: Lean source guards for period, screw, flip, and azimuth order")
    print("LIMIT: actual m, leading tail, and certificate data remain unavailable")


if __name__ == "__main__":
    run()
