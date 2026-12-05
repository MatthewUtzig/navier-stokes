# Logarithmic far-field threshold for the DSS critical-L3 endpoint

**Date:** 2026-12-05
**Status:** exact tail-integrability lemma and necessary-condition refinement; not a profile construction or blow-up theorem.

## 1. Tail threshold

Suppose a smooth backward-DSS profile has a uniform far-field bound
[
|W(s,y)|le C |y|^{-1}(log |y|)^{-alpha},
qquad |y|ge e,
]
for every similarity phase (s), with a uniform constant (C). Assume also a uniform local bound on (|y|le e). In three dimensions,
[
int_{|y|ge e}|W(s,y)|^3,dy
le 4pi C^3int_e^infty
rac{dr}{r(log r)^{3alpha}}.
]
The substitution (z=log r) gives
[
int_1^infty z^{-3alpha},dz<infty
quadLongleftrightarrowquad 3alpha>1.
]

Therefore:

- If (alpha>1/3), the profile is uniformly bounded in strong (L^3(mathbb R^3)).
- If (alpha=1/3), this majorant is not integrable; it does not certify strong (L^3).
- If (alpha<1/3), this majorant also fails to certify strong (L^3).
- For (alphale1/3), divergence of the profile's own (L^3) norm requires a matching lower bound or another mass argument. A non-integrable upper envelope does not prove divergence.

## 2. Navier–Stokes consequence

For the backward similarity map
[
u(x,t)=(T-t)^{-1/2}W!left(-log(T-t),rac{x}{sqrt{T-t}}ight),
]
the critical norm is exactly scale invariant:
[
|u(t)|_{L^3_x}=|W(-log(T-t))|_{L^3_y}.
]
If (W) is DSS up to an orthogonal transformation, its (L^3) norm is periodic in similarity time. Thus a uniform tail estimate with (alpha>1/3), together with the uniform core bound, implies
[
uin L^infty_tL^3_x
]
up to (T). The Escauriaza–Seregin–Šverák endpoint criterion then excludes a finite-time singularity at (T).

**Necessary condition:** an exact DSS profile generating genuine unforced breakdown cannot satisfy a uniform pointwise tail improvement of this form with (alpha>1/3), unless some other hypothesis needed for the endpoint criterion or the global profile-to-solution representation fails.

## 3. Relation to the nonzero blow-down tangent result

The existing `NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md` proves that a nonzero weak-* velocity blow-down tangent forces essential unboundedness of the profile strong-(L^3) norm over a finite similarity-time interval. The present tail lemma gives a simple sufficient condition for the opposite conclusion.

Consequently, a uniform logarithmic tail bound with (alpha>1/3) rules out a nonzero blow-down tangent under the hypotheses of that result. Conversely, any nonzero tangent forces failure of every such uniform log-improved pointwise upper bound.

This is a useful certificate-facing discriminator: upper-tail enclosures stronger than (r^{-1}(log r)^{-1/3}) would be incompatible with the nonzero-tangent route to the claimed singularity. A bound merely of order (r^{-1}) is borderline and does not settle the issue.

## 4. Exact reproducibility

Run:

```sh
python3 -B -W error research/check_dss_critical_l3_tail_obstruction.py
```

The companion checker uses exact rational exponents to test the convergence threshold on representative values (alpha=1/4,1/3,1/2). It verifies only the one-dimensional integral criterion and similarity exponents; the PDE, profile existence, endpoint theorem, and certificate are not machine-verified by this script.

## 5. Scope and open obligations

This note does not show that the Alpöge–Buckmaster profile has a logarithmic tail, does not produce a nonzero blow-down tangent, and does not prove or refute their theorem. The next proof-critical task is to determine whether the actual profile/certificate gives a uniform far-field upper bound with any logarithmic gain, or instead supplies a positive lower bound on annular (L^3) mass.
