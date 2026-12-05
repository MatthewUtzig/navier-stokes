# Translated DSS annulus compactness and nonzero transport limit

**Date:** 2026-12-05  
**Status:** conditional compactness lemma; not a profile-existence or blow-up theorem.

Assume the hypotheses of `DSS_AUBIN_LIONS_NONZERO_VELOCITY_TANGENT_20261205.md` and the log-coordinate equation in `DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md`.

## 1. Translate the good annuli

Choose `rho_n -> infinity` with `S(exp(rho_n)) >= L/2`, and define
`Z_n(s,xi,theta)=Z(s,rho_n+xi,theta)` on
`Q=(-delta,delta) x S^2`. The logarithmic Lipschitz estimate gives
`S(exp(rho_n+xi)) >= L/4` for `|xi|<=delta`. Therefore
[
\int_0^P\int_Q |Z_n|^2\,d(xi,theta)\,ds
=\int_{-delta}^{delta}S(e^{rho_n+xi})\,d xi
\ge delta L/2.
]

## 2. Aubin–Lions compactness

The uniform bounds on `Z, partial_xi Z, grad_S Z` give a bounded sequence in
`L^2(0,P;H^1(Q))`. The uniform local `H^{-1}(Q)` estimate for
`partial_s Z_n` gives boundedness in `L^2(0,P;H^{-1}(Q))`.
Since `H^1(Q) compactly embeds into L^2(Q)`, and `L^2(Q)` continuously
embeds into `H^{-1}(Q)`, Aubin–Lions yields a subsequence converging
strongly in `L^2((0,P) x Q)` to a limit `Z_infty`.

The lower bound above passes through strong L2 convergence:
[
\|Z_\infty\|_{L^2((0,P)\times Q)}^2\ge delta L/2>0.
]
Thus the translated limit is nonzero. Moreover, `|Z_n|<=M` and
`|Z_infty|<=M` almost everywhere, so for differences
`g=Z_n-Z_infty`, `|g|<=2M` and
[
\|g\|_{L^3}^3\le 2M\|g\|_{L^2}^2.
]
Consequently convergence is also strong in `L^3((0,P) x Q)`.

## 3. Limiting transport equation

In translated coordinates the log-profile equation is
[
\partial_s Z_n+\tfrac12\partial_\xi Z_n
-\nu e^{-2(rho_n+xi)}\mathcal L Z_n
+e^{-2(rho_n+xi)}\mathcal N(Z_n,DZ_n)
+G_n=0,
]
where `L` is the displayed second-order log-polar operator in the cited
equation and `N` its quadratic transport term. On the fixed slab, the
diffusion and nonlinear terms tend to zero in distributions by the uniform
first-derivative envelope and the factor `exp(-2 rho_n)`. The canonical
pressure estimate gives `G_n -> 0` in `L^infty_s H^{-1}(Q)` at rate
`O(exp(-3 rho_n/2))`. Passing to the limit yields
[
\boxed{\partial_s Z_\infty+\tfrac12\partial_\xi Z_\infty=0}
]
in distributions on the interior of the cylinder.

The divergence constraint also passes distributionally. In radial/tangential
components it reads
[
\partial_\xi (Z_\infty\cdot\theta)
+Z_\infty\cdot\theta
+\operatorname{div}_{S^2}
\bigl(Z_\infty-(Z_\infty\cdot\theta)\theta\bigr)=0.
]

## 4. The limiting system alone does not force zero

There are explicit nonzero bounded solutions of the limiting transport and
solenoidal equations. Take the untwisted case `Q=I` and define
`F(xi,theta)=a cross theta`, where `a` is a fixed nonzero vector.
This field is tangential to `S^2`, independent of `xi` and `s`, and is a
Killing field on the sphere, hence has zero surface divergence. Therefore
`Z_infty(s,xi,theta)=F(xi,theta)` satisfies both
`partial_s Z_infty + (1/2) partial_xi Z_infty=0` and the limiting
incompressibility constraint, while remaining nonzero and bounded. It also
satisfies the untwisted period condition for every `P>0`.

This is not a Navier–Stokes profile: it only demonstrates that the compactness
limit equations and period condition by themselves cannot yield a
contradiction. Any exclusion argument must use information lost in the
leading-order limit, such as a next-order diffusion/nonlinearity balance,
a stronger asymptotic expansion, or a coercive identity inherited from the
full profile equation.

## 5. Scope and next obstruction

This proves that the assumed nonzero strong DSS profile has a nonzero
translated far-field tangent satisfying a linear transport equation and the
limiting solenoidal constraint. It does **not** contradict the existence of
such a tangent: the explicit rotational mode above shows why. A further
argument must use next-order information or a coercive identity to rule out
(or classify) the limit. No unforced blow-up conclusion follows from this
lemma alone.

The proof is conditional on the cited radial finite-part identity, profile
decay, canonical-pressure estimate, and uniform log-annular derivative bound.
The accompanying scalar checker cannot validate those PDE hypotheses.
