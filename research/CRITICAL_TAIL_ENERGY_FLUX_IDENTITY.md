# Critical-tail radial energy flux and finite-part identity

**Date:** 2026-12-05
**Status:** conditional exact identity for a smooth periodic backward profile; not a profile-existence or blow-up theorem.
**Correction:** this version fixes the sign of the viscous enstrophy term. The earlier plus-sign identity and its conclusion L>0 from nonnegativity alone were incorrect.

## 1. Profile class and hypotheses

Let nu>0, P>0, and let W,q be smooth and solve
\[
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0.
\]
Assume periodicity up to an orthogonal isometry U:
\[
W(s+P,y)=U W(s,U^{-1}y),\qquad U^\mathsf TU=I.
\]
Assume uniform-in-s bounds
\[
|W(s,y)|\le C(1+|y|)^{-1},\quad
|\nabla W(s,y)|\le C(1+|y|)^{-2},\quad
|\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
All integrations by parts and boundary limits below are conditional on these smoothness and decay hypotheses.

## 2. Pressure normalization

The gradient bound implies that q(s,r theta) has a limit c(s) as r tends to infinity, independent of theta, and
\[
|q(s,y)-c(s)|\le C'(1+|y|)^{-2}.
\]
Subtracting c(s) does not change the pressure flux because
\[
\int_{\partial B_R}W\cdot n\,dS
=\int_{B_R}\nabla\cdot W\,dy=0.
\]

## 3. Exact finite-radius identity

Define
\[
E(R)=\int_0^P\int_{B_R}|W|^2\,dy\,ds,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2\,dy\,ds,
\]
and
\[
S(R)=\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds=E'(R).
\]
Pair the profile equation with W and integrate over [0,P] times B_R. Orthogonal period matching cancels the time endpoint term. The dilation contribution is
\[
\int_{B_R}\left(\frac12W+\frac12(y\cdot\nabla)W\right)\cdot W
=-\frac14\int_{B_R}|W|^2+\frac R4\int_{\partial B_R}|W|^2.
\]
The convection and pressure terms give
\[
\frac12\int_{\partial B_R}|W|^2W\cdot n,\qquad
\int_{\partial B_R}(q-c(s))W\cdot n.
\]
Crucially, the right-hand side of the PDE contributes
\[
\nu\int_{B_R}\Delta W\cdot W
=-\nu\int_{B_R}|\nabla W|^2
+\nu\int_{\partial B_R}W\cdot\partial_nW.
\]
Consequently the correct identity is
\[
\boxed{E(R)-4\nu G(R)=R E'(R)+\mathcal R(R),}
\]
where
\[
\begin{aligned}
\mathcal R(R)={}&
2\int_0^P\int_{\partial B_R}|W|^2W\cdot n\,dS\,ds\\
&+4\int_0^P\int_{\partial B_R}(q-c(s))W\cdot n\,dS\,ds\\
&-4\nu\int_0^P\int_{\partial B_R}W\cdot\partial_nW\,dS\,ds.
\end{aligned}
\]
The stated pointwise bounds give Remainder(R)=O(R^{-1}).

## 4. Correct finite-part kinetic-energy law

The bounds imply E(R)=O(R) and G(R) increases to G_infty<infinity. Put F(R)=E(R)/R. The corrected identity gives
\[
F'(R)=\frac{R E'(R)-E(R)}{R^2}
=\frac{-4\nu G(R)-\mathcal R(R)}{R^2}.
\]
Thus F(R) has a finite limit L>=0, and
\[
F(R)=L+4\nu\int_R^\infty\frac{G(\rho)}{\rho^2}\,d\rho
+\int_R^\infty\frac{\mathcal R(\rho)}{\rho^2}\,d\rho.
\]
Since G(rho) tends to G_infty, dominated convergence after rho=Rt yields
\[
R\int_R^\infty\frac{G(\rho)}{\rho^2}\,d\rho
=\int_1^\infty\frac{G(Rt)}{t^2}\,dt\longrightarrow G_\infty.
\]
With the stated quantitative tail bounds,
\[
\boxed{E(R)=LR+4\nu G_\infty+O(R^{-1}).}
\]

If L=0, then E(R) tends to 4 nu G_infty. This is compatible with nonnegativity and does not force G_infty=0. Therefore this radial identity alone proves only L>=0; it does not prove L>0 for nonzero profiles. Excluding the zero-trace branch requires an independent rigidity or continuation argument. The conditional anisotropic phase-interpolation/Kato route in ANISOTROPIC_PHASE_INTERPOLATION_ZERO_TRACE.md has additional hypotheses that must be verified independently.

## 5. Shell-wise consequence

The finite-part law gives
\[
\frac1R\int_R^{2R}S(\rho)\,d\rho
=\frac{E(2R)-E(R)}R\longrightarrow L.
\]
If an independent argument establishes L>0, then every sufficiently large dyadic shell contains some radius r in [R,2R] with S(r)>=L/2. If L=0, the shell average tends to zero and no positive lower bound follows. The shell-average identity itself remains valid in both cases.

## 6. Far-field expansion compatibility

For a sufficiently controlled expansion
\[
W(s,r\theta)=r^{-1}A(s,\theta)+r^{-1-\delta}B(s,\theta)+o(r^{-1-\delta}),
\]
the finite part E(R)-LR must converge to +4 nu G_infty, not -4 nu G_infty. Any claimed cancellation of nonintegrable cross terms must be checked against this corrected sign and the full remainder expansion.

## 7. Scope

This is a conditional exact identity for the strong smooth profile class. It does not establish profile existence, verify a numerical certificate, prove L>0, or prove finite-time blow-up. Any downstream result requiring a positive trace must retain L>0 as an independent hypothesis until the zero-trace branch is rigorously excluded.
