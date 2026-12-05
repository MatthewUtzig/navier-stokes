# Quantitative local Serrin mass from a uniform profile enstrophy floor

**Date:** 2026-12-05
**Status:** conditional geometric lemma using the profile decay and the uniform lower bound from the paper's Lemma 4.2. It quantifies the positive local profile mass used in the local Serrin obstruction.

## 1. Assumptions

Assume a smooth DSS profile (W(s,y)\colon\mathbb R\times\mathbb R^3\to\mathbb R^3), with period (S>0) up to a linear isometry, satisfies

[
\|D_yW(s,y)\|_{op}\leq \frac{C}{(1+\|y\|)^2},
\qquad
\|D_y^2W(s,y)\|_{op}\leq \frac{C}{(1+\|y\|)^3},
\qquad C>0,
]

and the uniform enstrophy floor

[
\|\nabla W(s)\|_{L^2(\mathbb R^3;HS)}\geq c_*>0.
]

Here (op) denotes the operator norm and (HS) the Hilbert–Schmidt norm. The latter lower bound is supplied for the constructed profile by Lemma 4.2 of the manuscript. In dimension three,

[
\|D_yW\|_{HS}\leq\sqrt3\|D_yW\|_{op}.
]

The isometry is assumed to preserve centered balls and Euclidean tensor norms. We show that there is an explicit fixed ball (B_\rho), depending only on (C,c_*), on which the velocity profile has a uniform positive (L^4) mass for every similarity time.

## 2. Capture half the gradient energy in a fixed ball

For (R>0), the operator-norm decay and the Hilbert–Schmidt comparison give

[
\begin{aligned}
\int_{\|y\|>R}\|\nabla W(s,y)\|_{HS}^2dy
&\leq12\pi C^2\int_R^\infty r^2(1+r)^{-4}dr\\
&\leq\frac{12\pi C^2}{R}.
\end{aligned}
]

Choose

[
R_0=\frac{96C^2}{c_*^2}.
]

Using \(\pi<4\), the tail is strictly less than (c_*^2/2). Hence

[
\int_{B_{R_0}}\|\nabla W(s,y)\|_{HS}^2dy
\geq\frac{c_*^2}{2}.
]

Also \(|B_{R_0}|=4\pi R_0^3/3<16R_0^3/3\). Continuity therefore supplies a point (y_0\in B_{R_0}) such that

[
\|\nabla W(s,y_0)\|_{HS}
\geq \eta_1,
\qquad
\eta_1^2:=\frac{3c_*^2}{32R_0^3}.
]

The pointwise operator-norm bound implies \(\eta_1\leq\sqrt3 C\).

## 3. Convert a gradient witness into a velocity witness

For a (3\times3) matrix, at least one entry has magnitude at least one third of its Hilbert–Schmidt norm. Thus there are indices (i,j) with

[
|\partial_i W_j(s,y_0)|\geq\frac{\eta_1}{3}.
]

The Hessian bound implies that this component derivative changes by at most (C|h|) along the (e_i) direction. Set

[
\ell=\frac{\eta_1}{6C}
\leq\frac{\sqrt3}{6}<\frac13.
]

Along the segment from (y_0) to (y_0+\ell e_i), the derivative keeps its sign and has magnitude at least \(\eta_1/6\). Consequently,

[
|W_j(s,y_0+\ell e_i)-W_j(s,y_0)|
\geq\frac{\eta_1^2}{36C}.
]

At one of the two endpoints, therefore,

[
\|W(s,y_1)\|
\geq\frac{\eta_1^2}{72C}
\geq a_0,
\qquad
a_0:=\frac{c_*^2}{768C R_0^3}.
]

The global operator-norm gradient bound makes (W) spatially (C)-Lipschitz. Define

[
r_0:=\frac{a_0}{2C}
=\frac{c_*^2}{1536C^2R_0^3}.
]

Then throughout (B(y_1,r_0)),

[
\|W(s,y)\|\geq\frac{a_0}{2}.
]

Moreover, \(\eta_1\leq\sqrt3C\) implies \(a_0\leq C/24\) and hence \(r_0\leq1/48\). The small ball is contained in the fixed centered ball

[
B_\rho,
\qquad
\rho:=R_0+1,
]

because \(\ell+r_0<1/3+1/48<1\). All choices are independent of (s).

## 4. Explicit positive local Serrin mass

Using \(\pi>3\), the small-ball volume obeys \(|B_{r_0}|=4\pi r_0^3/3>4r_0^3\). Therefore, for every (s),

[
\begin{aligned}
\|W(s)\|_{L^4(B_\rho)}^4
&\geq4r_0^3\left(\frac{a_0}{2}\right)^4,\\
\|W(s)\|_{L^4(B_\rho)}^8
&\geq\Lambda,
\end{aligned}
]

where

[
\boxed{
\Lambda:=
\left[
4r_0^3\left(\frac{a_0}{2}\right)^4
\right]^2>0.
}
]

In particular, the period mass has the explicit lower bound

[
M_\rho
:=\int_0^S\|W(s)\|_{L^4(B_\rho)}^8ds
\geq S\Lambda.
]

This strengthens the qualitative nonzero-profile argument: the fixed ball and a positive mass floor can be chosen using only the uniform enstrophy lower bound and the two spatial decay constants.

## 5. Consequence for the physical Serrin divergence

Combining (M_\rho\geq S\Lambda) with the local Sobolev comparison and exponential similarity-profile convergence from Theorem 1.1 yields

[
\int_{s_0}^{s_0+NS}
\|U(s)\|_{L^4(\mathbb R^3)}^8ds
\geq NS\Lambda-R_\rho(s_0),
]

where (R_\rho(s_0)) is the finite eighth-power comparison remainder in `THEOREM11_LOCAL_SERRIN_NORM_DIVERGENCE_20261205.md`.

Thus the physical Serrin integral has the quantitative lower growth

[
\int_0^t\|u(r)\|_4^8dr
\geq
\Lambda\,|\log(1-t)|-O(1)
\qquad(t\uparrow1).
]

The coefficient is explicit in (C,c_*,S), subject to the stated profile estimates.

## 6. Scope

- The uniform enstrophy floor is an input from the manuscript's Lemma 4.2; it is not derived here from the numerical certificate.
- The derivative decay estimates are used as pointwise operator-norm bounds in the full three-dimensional space; the factor three in the tail estimate safely converts to the Hilbert–Schmidt norm.
- The result does not independently verify the DSS profile or the certificate.
- The constants are conservative; the purpose is a rigorous, explicit positive lower bound, not numerical sharpness.

**Classification:** quantitative geometric lemma converting a global gradient-energy floor into a fixed-ball velocity Serrin-mass floor.
