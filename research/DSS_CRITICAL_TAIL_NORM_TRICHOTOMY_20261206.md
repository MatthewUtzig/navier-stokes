# Discretely self-similar (1/r) tail: critical-norm trichotomy

**Date:** 2026-12-06  
**Status:** Conditional analytic lemma; not a blowup construction or certificate.  
**Target:** Audit the proposed backward discretely self-similar profile used in the unforced 3D Navier–Stokes blowup programme.

## 1. Setup and hypotheses

Let (	au=T-t), (y=x/sqrt{	au}), and (s=-log 	au) (an additive shift in (s) is immaterial). Write

[
u(t,x)=	au^{-1/2}W(s,y).
]

Fix (0<R_0<delta). On the similarity annulus (R_0le |y|le R), suppose uniformly over the relevant similarity phases that

[
|W(s,r	heta)|le C_0 r^{-1},
qquad
|
abla_y W(s,r	heta)|le C_1 r^{-2}.
]

For lower bounds, assume additionally that there are constants (c_0>0) and (m_0>0) and measurable angular sets (E_ssubset S^2), with surface measure (|E_s|ge m_0), such that

[
|W(s,r	heta)|ge c_0 r^{-1}
quad	ext{for }rge R_0, 	hetain E_s.
]

The upper bounds alone do **not** imply the lower bound or logarithmic divergence. The angular non-degeneracy hypothesis is a separate certificate obligation.

## 2. Similarity-space integrals

Spherical coordinates give, for (Rge R_0),

[
int_{R_0le |y|le R}|W|^2,dy
le 4pi C_0^2int_{R_0}^{R}1,dr
=4pi C_0^2(R-R_0),
]

[
int_{R_0le |y|le R}|
abla W|^2,dy
le 4pi C_1^2int_{R_0}^{R}r^{-2},dr
=4pi C_1^2left(rac1{R_0}-rac1Right),
]

and

[
int_{R_0le |y|le R}|W|^3,dy
le 4pi C_0^3int_{R_0}^{R}rac{dr}{r}
=4pi C_0^3lograc{R}{R_0}.
]

The angular lower bound yields

[
int_{R_0le |y|le R}|W|^3,dy
ge c_0^3m_0int_{R_0}^{R}rac{dr}{r}
=c_0^3m_0lograc{R}{R_0}.
]

Thus the velocity tail is (L^2)-integrable on bounded physical annuli, while its (L^3) integral is exactly borderline and grows logarithmically when the similarity radius expands.

## 3. Return to physical variables

Consider the physical annulus

[
A_	au={x:R_0sqrt{	au}le |x|ledelta},
qquad R=rac{delta}{sqrt{	au}}.
]

Since (dx=	au^{3/2}dy), (
abla_xu=	au^{-1}
abla_yW), and (u=	au^{-1/2}W),

[
|u(t)|_{L^2(A_	au)}^2
=	au^{1/2}|W(s)|_{L^2(R_0le |y|le R)}^2
le 4pi C_0^2(delta-R_0sqrt{	au})
le 4pi C_0^2delta.
]

Likewise,

[
|
abla u(t)|_{L^2(A_	au)}^2
=	au^{-1/2}|
abla W(s)|_{L^2(R_0le |y|le R)}^2
le rac{4pi C_1^2}{R_0}	au^{-1/2}.
]

Consequently (|
abla u(t)|_{L^2(A_	au)}lesssim 	au^{-1/4}). If, in addition, there is a uniform non-degeneracy bound

[
inf_sint_{R_0le |y|le R_1}|
abla W(s,y)|^2,dyge g_0>0
]

for some fixed (R_1>R_0), then the reverse inequality also holds and

[
|
abla u(t)|_{L^2(A_	au)}asymp 	au^{-1/4}.
]

For the critical norm, the scaling cancels exactly:

[
|u(t)|_{L^3(A_	au)}^3
=|W(s)|_{L^3(R_0le |y|le R)}^3.
]

Therefore the angular lower bound and the (1/r) upper bound imply

[
c_0^3m_0lograc{delta}{R_0sqrt{	au}}
le |u(t)|_{L^3(A_	au)}^3
le 4pi C_0^3lograc{delta}{R_0sqrt{	au}}.
]

In particular,

[
|u(t)|_{L^3(A_	au)}
asymp |log	au|^{1/3}
]

under the stated two-sided tail assumptions. The annular kinetic energy remains bounded while the enstrophy norm grows at the (	au^{-1/4}) rate and the critical (L^3) norm diverges logarithmically.

## 4. General (L^p) trichotomy

A physical (1/|x|) tail on (A_	au) gives

[
|u(t)|_{L^p(A_	au)}^p
asymp int_{R_0sqrt{	au}}^delta r^{2-p},dr
]

provided the same uniform angular non-degeneracy is available. Hence:

- (1le p<3): the annular (L^p) norm remains bounded as (	audownarrow0);
- (p=3): the cubed norm grows like (log(1/	au));
- (p>3): the (p)-th power grows like (	au^{-(p-3)/2}), so the norm grows like (	au^{-(p-3)/(2p)}).

This identifies (1/r) as the exact spatial tail separating subcritical integrability from the scale-critical logarithmic divergence in three dimensions.

## 5. Consequence for the endpoint regularity criterion

The Escauriaza–Seregin–Šverák endpoint criterion rules out a singularity when (uin L^infty_tL^3_x) up to the candidate singular time. The conditional logarithmic lower bound above is consistent with that theorem: a genuine (1/r) tail forces the critical norm to leave (L^infty_tL^3_x), despite bounded kinetic energy.

This does not establish blowup. It supplies a quantitative signature that any proposed unforced construction must satisfy if its far-field profile has a nonzero (1/r) component.

## 6. Discrete self-similarity and a finite certificate target

Suppose the profile obeys discrete self-similarity up to a rotation,

[
W(s+S,y)=QW(s,Q^{-1}y),qquad Qin SO(3).
]

Rotational invariance of surface measure implies

[
int_{S^2}|rW(s+S,r	heta)|^3,d	heta
=
int_{S^2}|rW(s,r	heta)|^3,d	heta.
]

Thus the angular tail non-degeneracy can be checked over one similarity period. A useful computer-assisted target is a rigorous lower bound

[
inf_{sin[0,S]}int_{S^2}|rW(s,r	heta)|^3,d	heta
ge a_0>0
]

for all (rge R_0), or a rigorously controlled sequence of annuli sufficient to force divergence.

The missing numerical certificate should be audited for this lower-tail information, not only for upper decay estimates. The localization/perturbation theorem must also transfer the profile lower bound to the exact solution on expanding similarity annuli (Rledelta/sqrt{	au}). Control on each fixed (y)-ball alone is insufficient for this transfer.

## 7. Proof-status and limitations

1. The integral estimates above are direct consequences of the stated pointwise upper and lower tail hypotheses.
2. The (	au^{-1/4}) gradient rate requires a uniform nonzero gradient mass on one fixed similarity annulus for the lower bound.
3. The logarithmic (L^3) lower bound requires nonzero angular tail amplitude. The published upper estimate (|W|lesssim(1+|y|)^{-1}) alone does not establish it.
4. The annular (L^2) estimate does not control the full solution outside (A_	au); the core and exterior must be handled separately.
5. No numerical profile, interval certificate, localization estimate, or exact Navier–Stokes solution is verified by this lemma.

**Research value:** This gives a precise audit target for the proposed DSS profile: establish a nonzero (1/r) angular tail and an expanding-annulus perturbation estimate. It explains how bounded energy, the claimed (|
abla u|_2sim(T-t)^{-1/4}) rate, and failure of the endpoint (L^infty_tL^3_x) condition can coexist without contradiction.

**Reference:** Escauriaza, Seregin & Šverák (2003), endpoint (L^infty_tL^3_x) regularity criterion for 3D Navier–Stokes.
