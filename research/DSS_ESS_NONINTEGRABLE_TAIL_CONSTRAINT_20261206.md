# Endpoint-criterion constraint on the tail of a proposed DSS blowup profile

**Date:** 2026-12-06  
**Status:** Conditional necessary-condition lemma; not a blowup construction.  
**Connection:** Complements `DSS_CRITICAL_TAIL_NORM_TRICHOTOMY_20261206.md` and `DSS_LEADING_1_OVER_R_TAIL_STATIONARITY_20261206.md`.

## 1. Uniform (H^1) localization error forces profile-tail non-integrability

Let (u(t)) be a smooth finite-energy solution on (0le t<T), and suppose a localized DSS approximation (U(t)) satisfies

[
u(t)=U(t)+e(t),qquad
sup_{t<T}igl(|e(t)|_2+|
abla e(t)|_2igr)<infty.
]

By the three-dimensional Gagliardo–Nirenberg inequality,

[
|e(t)|_3le C|e(t)|_2^{1/2}|
abla e(t)|_2^{1/2},
]

so (sup_{t<T}|e(t)|_3<infty).

If (u) blows up at (T), the Escauriaza–Seregin–Šverák endpoint criterion implies

[
sup_{t<T}|u(t)|_{L^3(mathbb R^3)}=infty.
]

The triangle inequality therefore forces

[
sup_{t<T}|U(t)|_{L^3(mathbb R^3)}=infty.
]

For a localized similarity profile agreeing with (W(s,y)) on (R_0le |y|ledelta/sqrt{	au}), scale invariance of (L^3) gives the necessary tail condition

[
sup_{s, R	oinfty}
int_{R_0le |y|le R}|W(s,y)|^3,dy=infty
]

along the expanding similarity radii relevant to the localization. A profile that is uniformly (L^3) in similarity variables cannot produce the claimed blowup if the physical localization error is uniformly (H^1)-bounded.

## 2. Slowly varying corrections to a (1/r) tail

Suppose, on a positive-measure angular set and uniformly over the relevant similarity phases,

[
|W(s,r	heta)|asymp r^{-1}L(r),
]

where (L(r)>0) is slowly varying. Then

[
int_{R_0le |y|le R}|W(s,y)|^3,dy
asymp
int_{R_0}^{R}rac{L(r)^3}{r},dr.
]

Thus the necessary endpoint-criterion escape is controlled by the one-dimensional tail integral

[
oxed{int^infty L(r)^3,rac{dr}{r}=infty.}
]

For the illustrative family (L(r)=(log r)^{-alpha}),

[
int^{R}rac{dr}{r(log r)^{3alpha}}
]

diverges precisely when (3alphale1). In particular:

- (L(r)	o a>0): logarithmic divergence, the nonzero (1/r) leading-coefficient case;
- (L(r)=(log r)^{-alpha}) with (0<alphale1/3): slower but still non-integrable critical tail;
- (L(r)=(log r)^{-alpha}) with (alpha>1/3): the profile tail is (L^3)-integrable and cannot alone supply endpoint-norm divergence under a uniformly (H^1)-bounded error.

## 3. Immediate exclusion test

If a proposed profile has a uniform power-improved tail

[
|W(s,y)|le C(1+|y|)^{-1-arepsilon},
qquad arepsilon>0,
]

and is locally bounded, then (Win L^3(mathbb R^3)) uniformly in (s). If the exact solution differs from its localized profile by a uniformly bounded physical (H^1) error, then (uin L^infty_tL^3_x), contradicting the endpoint criterion for finite-time blowup.

Therefore at least one of the following must hold in a successful construction:

1. the profile has a non-(L^3) far-field tail;
2. the localization error is not uniformly bounded in physical (H^1) and carries the critical-norm divergence itself; or
3. the asserted profile-tracking statement is insufficient to transfer a global (L^3) bound.

This is a useful proof-audit fork: the construction must identify where the endpoint (L^3) divergence resides.

## 4. Certificate requirements and caveats

The upper estimate (|W|lesssim r^{-1}) is not enough. The certificate should establish a lower tail integral, for example a positive angular lower bound for (rW), or a validated lower bound on (int_{R_0le|y|le R}|W|^3dy) over expanding radii.

The uniform (H^1)-error hypothesis is essential to the transfer argument. A bound only on fixed similarity balls, or only in a rescaled norm, does not imply a uniform physical (L^3) error. In particular, Theorem 1.1 supplies similarity (dot H^1) convergence at a rate 0 < kappa < 1/4; this is below the sharp kappa >= 1/4 threshold for uniform L3 transfer on expanding balls. The companion note DSS_DOT_H1_ENDPOINT_L3_TRANSFER_THRESHOLD_20261206.md gives the exact scaling and a divergence-free norm-level sharpness family, even under an additional bounded physical L2 error. Also, the endpoint criterion constrains the exact solution; it does not by itself identify whether the profile tail or the perturbation supplies the divergence.

**Research conclusion:** The DSS construction should be audited jointly at the level of (i) profile-tail integrability and (ii) the physical norm in which the localization error is controlled. This is sharper than checking the pointwise upper decay alone.

**Reference:** Escauriaza, Seregin & Šverák (2003), (L^infty_tL^3_x) endpoint regularity criterion for 3D Navier–Stokes.
