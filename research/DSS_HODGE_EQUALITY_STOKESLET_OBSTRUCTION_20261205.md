# The sharp Hodge-equality DSS tail is incompatible with the far-field profile equation

**Date:** 2026-12-05  
**Status:** conditional asymptotic obstruction; not a profile-existence theorem and not a blow-up proof.  
**Parent:** `SPHERICAL_HODGE_GAP_FOR_CRITICAL_DSS_TAIL.md`.

## 1. Question

The sharp spherical Hodge inequality gives
[
\int_{S^2}|\mathcal C A|^2\,dS
\ge \frac43\int_{S^2}|A|^2\,dS
]
for a divergence-free homogeneous degree-(-1) velocity tail (V_A=r^{-1}A(\theta)). Equality occurs precisely for
[
A(\theta)=2(b\cdot\theta)\theta+\nabla_{S^2}(b\cdot\theta)
=b+(b\cdot\theta)\theta.
]
This note checks whether a nonzero equality mode can satisfy the leading unforced Navier–Stokes profile equation.

## 2. Far-field coefficient equation

Suppose a smooth unforced backward DSS profile has sufficiently strong differentiated asymptotics
[
W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1}),
\qquad
\partial_sW=r^{-1}\partial_sA+o(r^{-1}),
]
and
[
\nabla W=O(r^{-2}),\quad \nabla^2W=O(r^{-3}),\quad
\nabla q=O(r^{-3}),
]
uniformly in phase and angle. Assume also that the next-order limits exist:
[
r^3\Delta W\to\Delta V_A,\quad
r^3(W\cdot\nabla)W\to(V_A\cdot\nabla)V_A,\quad
r^3\nabla q\to\nabla Q,
qquad V_A=r^{-1}A.
]

The similarity drift cancels exactly on a degree-(-1) homogeneous field:
[
\frac12(y\cdot\nabla)V_A+\frac12V_A=0.
]
Multiplying the profile equation by (r) and taking (r\to\infty), all diffusion, nonlinear, and pressure terms vanish at order (r^{-1}). Thus
[
\partial_s A=0.
]
The leading angular coefficient is stationary in similarity time. At the next order, the profile equation requires
[
-\nu\Delta V_A+(V_A\cdot\nabla)V_A+\nabla Q=0.
\tag{1}
]

## 3. Equality mode is a Stokeslet

By rotation, take (b=\beta e_3), (\beta\ne0), and put (c=\cos\theta), (s_\theta=\sin\theta). The equality field has spherical components
[
(V_A)_r=\frac{2\beta c}{r},\qquad
(V_A)_\theta=-\frac{\beta s_\theta}{r},\qquad
(V_A)_\varphi=0.
]
Equivalently,
[
V_A(x)=\frac{b}{r}+\frac{(b\cdot x)x}{r^3}.
]
A direct Cartesian differentiation gives
[
\Delta V_A=2\nabla\left(\frac{b\cdot x}{r^3}\right).
]
Thus the viscous term in (1) is a gradient and can be absorbed into the pressure. Equation (1) would therefore require the convective acceleration ((V_A\cdot\nabla)V_A) itself to be a gradient.

## 4. The convective acceleration is not a gradient

The standard spherical-coordinate formula for axisymmetric, swirl-free acceleration gives
[
a_r=\big((V_A\cdot\nabla)V_A\big)_r
=\frac{\beta^2(1-5c^2)}{r^3},
\]
[
a_\theta=\big((V_A\cdot\nabla)V_A\big)_\theta
=\frac{\beta^2c s_\theta}{r^3},
\qquad a_\varphi=0.
]
Its azimuthal curl is
[
(\nabla\times a)_\varphi
=\frac1r\left[
\partial_r(ra_\theta)-\partial_\theta a_r
\right]
=-\frac{12\beta^2c s_\theta}{r^4}.
]
This is not identically zero when (\beta\ne0). Hence (a) is not a gradient, and no scalar pressure coefficient (Q) can make (1) hold.

Therefore:

[
\boxed{\text{A nonzero degree-one poloidal Hodge-equality tail cannot satisfy the stated far-field profile equation.}}
]

Combined with the sharp Hodge inequality, this shows that any nonzero leading angular tail satisfying all the differentiated asymptotic hypotheses must have strict inequality (M>\frac43L). It does not supply a uniform quantitative gap above (4L/3).

## 5. Exact-rational regression and scope

The companion checker verifies the spherical acceleration coefficients and the nonzero curl coefficient using exact rational arithmetic at rational sample angles. The Cartesian identity for the Laplacian is recorded explicitly above.

The obstruction depends on the existence of the leading angular coefficient, its similarity-time derivative asymptotic, the next-order Laplacian/nonlinearity limits, and the (r^{-3}) pressure-gradient limit. The pointwise envelopes (W=O(r^{-1})) and (
abla W=O(r^{-2})) alone do not imply these expansions.

**Classification:** conditional exclusion of the sharp equality family only. It neither excludes near-equality tails nor proves that the actual claimed DSS profile has a leading angular limit.
