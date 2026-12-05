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

## 4. Scope and next obstruction

This proves that the assumed nonzero strong DSS profile has a nonzero
translated far-field tangent satisfying a linear transport equation and the
limiting solenoidal constraint. It does **not** contradict the existence of
such a tangent: nonzero travelling profiles can satisfy these two equations.
A further argument must use the twisted period condition, additional
asymptotic information, or a coercive identity to rule out (or classify) the
limit. No unforced blow-up conclusion follows from this lemma alone.

The proof is conditional on the cited radial finite-part identity, profile
decay, canonical-pressure estimate, and uniform log-annular derivative bound.
The accompanying scalar checker cannot validate those PDE hypotheses.

## 5. The inherited DSS twist in the transport limit

The translated fields inherit the profile's relative periodicity. If
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in SO(3),
\]
then their strong local limit satisfies
\[
Z_\infty(s+P,\xi,\theta)
=QZ_\infty(s,\xi,Q^{-1}\theta)
\]
in the distributional (and hence almost-everywhere representative) sense.

The transport equation gives the characteristic representation
\[
Z_\infty(s,\xi,\theta)=F(\xi-s/2,\theta)
\]
for a measurable locally square-integrable profile \(F\). Combining the two identities, with \(z=\xi-s/2\), yields the twisted translation law
\[
\boxed{F(z-P/2,\theta)=QF(z,Q^{-1}\theta).}
\]
This is a necessary constraint on every nonzero far-field tangent. It is not, by itself, a Liouville theorem: the research task is now to classify all bounded distributional solutions of this twisted translation law together with
\[
\partial_\xi(F\cdot\theta)+F\cdot\theta
+\operatorname{div}_{\mathbb S^2}
\bigl(F-(F\cdot\theta)\theta\bigr)=0,
\]
and determine whether the additional profile asymptotics or flux identities force such a solution to vanish. No such vanishing conclusion is established here.

## 6. Exact scope and next proof obligation

The compactness step produces a nonzero tangent, and the limiting PDE reduces its dynamics to transport. The inherited twist converts the remaining problem into a coupled translation/rotation constraint. A valid contradiction must prove a Liouville or coercivity statement for that constrained class; it cannot infer vanishing from transport alone. The next branch should attempt both (i) explicit construction of nonzero admissible tangents, to test sharpness, and (ii) a coercive identity using the full spherical divergence relation and the finite-part radial energy law.

## 7. Explicit nonzero tangent: rotational Killing field

The transport, solenoidal, and twisted-period constraints alone admit a nonzero bounded solution. Let \(b\in\mathbb R^3\) be a unit vector fixed by \(Q\) (every proper three-dimensional rotation has such an axis), and set
\[
F(z,\theta)=b\times\theta.
\]
Then \(F\cdot\theta=0\), and \(F\) is a rotational Killing field on the sphere, so
\[
\operatorname{div}_{\mathbb S^2}(b\times\theta)=0.
\]
It is independent of \(z\), hence its characteristic extension
\[
Z_\infty(s,\xi,\theta)=b\times\theta
\]
satisfies \(\partial_s Z_\infty+\tfrac12\partial_\xi Z_\infty=0\). The twist also holds:
\[
QF(z,Q^{-1}\theta)=Q(b\times Q^{-1}\theta)
=(Qb)\times\theta=b\times\theta=F(z-P/2,\theta).
\]
This field is smooth, bounded, nonzero, and satisfies the limiting solenoidal constraint. It is an explicit obstruction to any attempted Liouville theorem based only on those three limiting conditions.

**Consequence for the next proof step:** additional information inherited from the original profile is essential. Candidates include the full angular/radial energy-flux identity, higher-order asymptotic information, or a coercive estimate that excludes a pure rotational tangent. Importantly, the positive spherical trace used in the compactness step is the integral of the full vector magnitude; the rotational example has strictly positive such trace, so that lower bound alone does not exclude it. The compactness lemma remains valid, but the transport-limit route cannot close the contradiction without such extra structure.
