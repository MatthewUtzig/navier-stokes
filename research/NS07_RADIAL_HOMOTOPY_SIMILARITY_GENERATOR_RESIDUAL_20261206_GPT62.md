# NS-07-S6: exact similarity-generator commutation for the radial-homotopy solenoidal cutoff

**Date:** 2026-12-06  
**Evidence:** R1 conditional analytic lemma; accompanying checker covers exact radial-integral constants and cutoff scaling only.  
**Parent:** finite-energy localized-DSS-core reconstruction.  
**Relation:** extends the radial-homotopy cutoff in NS07_RADIAL_HOMOTOPY_SOLENOIDAL_CUTOFF_20261206_GPT62.md. It is distinct from the Bogovskii correction estimates: it controls the similarity generator directly, without assuming a separate pointwise bound on W_s.

## 1. Similarity generator and homotopy operator

For a vector field F, define
\[
\mathcal H[F](y)=\int_0^1 t\,F(ty)\times y\,dt.
\]
If div F=0, the identity
\[
\nabla\times(F(ty)\times y)
=2F(ty)+t(y\cdot\nabla F)(ty)
\]
gives
\[
\nabla\times\mathcal H[F]
=\int_0^1\frac{d}{dt}\bigl(t^2F(ty)\bigr)\,dt=F(y).
\]
Thus A(s,y)=H[W(s,.)](y) satisfies curl A=W.

Use the backward-DSS similarity generator
\[
\mathcal L=\partial_s+\frac12(y\cdot\nabla+1)
\]
on vector fields, and the degree-zero generator
\[
\mathcal D=\partial_s+\frac12y\cdot\nabla
\]
on vector potentials. Direct differentiation under the integral gives the exact intertwining identity
\[
\boxed{\mathcal D\mathcal H[W]=\mathcal H[\mathcal LW].}
\tag{1}
\]
Indeed,
\[
\begin{aligned}
\mathcal D A
&=\int_0^1t\left[
W_s(ty)+\frac12W(ty)+\frac12t(y\cdot\nabla W)(ty)
\right]\times y\,dt\\
&=\mathcal H[\mathcal LW](y).
\end{aligned}
\]
No decay estimate on W_s is used in (1).

For every smooth vector potential B, the curl identity
\[
\mathcal L(\nabla\times B)=\nabla\times(\mathcal DB)
\tag{2}
\]
follows from
curl(y dot grad B)=y dot grad curl B + curl B.

## 2. A moving cutoff that commutes with the similarity generator

Let
\[
R(s)=R_{\rm phys}e^{s/2},\qquad
\chi_R(y)=\chi(|y|/R(s)),
\]
where chi=1 on [0,1], chi=0 on [2,infinity), and
|\nabla chi_R|<=c_chi/R(s). Since R_s=R/2,
\[
\boxed{\mathcal D\chi_R
=\left(\partial_s+\frac12y\cdot\nabla\right)\chi_R=0.}
\tag{3}
\]
Define the compactly supported solenoidal cutoff
\[
W_R(s,y)=\nabla\times(\chi_R A).
\]
It is smooth, divergence-free, and agrees exactly with W on B_R. Combining (1)--(3),
\[
\boxed{
\mathcal LW_R
=\nabla\times\bigl(\chi_R\mathcal H[\mathcal LW]\bigr).
}
\tag{4}
\]
Because div(LW)=0, the homotopy identity also gives
curl H[LW]=LW. Therefore
\[
\boxed{
\mathcal LW_R-\mathcal LW
=(\chi_R-1)\mathcal LW
+\nabla\chi_R\times\mathcal H[\mathcal LW].
}
\tag{5}
\]
Equation (5) is the moving-cutoff generator residual. The cancellation in (3) is exact; it is not an estimate that discards a term involving R_s.

## 3. Profile-equation tail for LW

For the unforced profile equation
\[
\mathcal LW+(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\]
assume uniformly in s, for r=|y|>=r0>0,
\[
|W|\le A_0r^{-1},\quad
|\nabla W|\le A_1r^{-2},\quad
|\nabla^2W|\le A_2r^{-3},\quad
|\nabla q|\le C_p r^{-3}(1+\log(r/r_0)).
\]
Then
\[
|\mathcal LW|
\le C_Lr^{-3}(1+\log(r/r_0)),
\qquad
C_L:=\nu\sqrt3A_2+A_0A_1+C_p,
\tag{6}
\]
after enlarging C_L if necessary to absorb the constant term.

Assume also the core bound
\[
\sup_s\sup_{|y|\le r_0}|\mathcal LW(s,y)|\le M_0<\infty.
\tag{7}
\]
For r>=r0, split the homotopy integral at t0=r0/r. The core part obeys
\[
r\int_0^{t_0}tM_0\,dt=\frac{M_0r_0^2}{2r}.
\]
For the exterior part, use (6) and u=rt/r0:
\[
\begin{aligned}
r\int_{t_0}^1t\,C_L(rt)^{-3}
\left(1+\log\frac{rt}{r_0}\right)dt
&= \frac{C_L}{r r_0}
\int_1^{r/r_0}u^{-2}(1+\log u)\,du\\
&\le\frac{2C_L}{r r_0},
\end{aligned}
\]
because
integral from 1 to infinity of u^-2(1+log u) du equals 2. Hence
\[
\boxed{
|\mathcal H[\mathcal LW](s,y)|
\le\frac{C_A}{r},\qquad
C_A:=\frac12M_0r_0^2+\frac{2C_L}{r_0}.
}
\tag{8}
\]
The estimate is uniform in similarity time.

## 4. Quantitative L2 generator-residual bound

For R>=r0, the first term of (5) satisfies
\[
\begin{aligned}
\|(\chi_R-1)\mathcal LW\|_2^2
&\le4\pi C_L^2\int_R^\infty
r^{-4}(1+\log(r/r_0))^2\,dr\\
&=\frac{4\pi C_L^2}{R^3}
\frac{17+24\ell+9\ell^2}{27},
\qquad \ell=\log(R/r_0).
\end{aligned}
\tag{9}
\]
The equality uses
\[
\int_1^\infty u^{-4}(1+\ell+\log u)^2du
=\frac{17+24\ell+9\ell^2}{27}.
\]
For ell>=0,
\[
17+24\ell+9\ell^2\le17(1+\ell)^2.
\]
Thus
\[
\|(\chi_R-1)\mathcal LW\|_2
\le \sqrt{\frac{68\pi}{27}}\,C_L
R^{-3/2}(1+\ell).
\tag{10}
\]

The second term of (5) is supported on R<r<2R. By (8),
\[
|\nabla\chi_R\times\mathcal H[\mathcal LW]|
\le c_\chi C_A R^{-2}.
\]
Since the shell volume is 28 pi R^3/3,
\[
\|\nabla\chi_R\times\mathcal H[\mathcal LW]\|_2
\le c_\chi C_A\sqrt{\frac{28\pi}{3}}\,R^{-1/2}.
\tag{11}
\]
Combining (5), (10), and (11),
\[
\boxed{
\|\mathcal LW_R-\mathcal LW\|_2
\le
\sqrt{\frac{68\pi}{27}}C_LR^{-3/2}(1+\log(R/r_0))
+c_\chi C_A\sqrt{\frac{28\pi}{3}}R^{-1/2}.
}
\tag{12}
\]
In particular, the moving-cutoff similarity-generator residual tends to zero in L2 at rate O(R^-1/2).

## 5. Why this closes a distinct cutoff gap

The earlier radial-homotopy result established
\(\|W_R-W\|_{\dot H^1}=O(R^{-1/2})\) and the O(R) kinetic-energy cost, but left the moving-profile time derivative open. The Bogovskii branch has its own conditional O(R^-3/2 log R) estimate for the correction's similarity derivative.

Equation (4) supplies a different route for the homotopy cutoff:
- it differentiates the full similarity generator, not W_s in isolation;
- the moving radius R_s=R/2 cancels exactly against the dilation part;
- it needs the profile-equation bound on LW, not a separate far-field estimate on W_s;
- it yields the explicit L2 residual (12) for the entire cutoff field.

This is a genuine improvement to the homotopy-cutoff branch, but it does not imply the full Navier--Stokes perturbation residual is small in the stability norm required for a gluing theorem.

## 6. Scope and remaining obligations

The result is conditional on smoothness, the displayed spatial tails, a canonical pressure-gradient estimate, and the uniform core bound (7). It does not:
1. construct a nonzero DSS profile or verify the Alpöge--Buckmaster certificate;
2. establish the required pressure estimate from the actual certificate;
3. prove the nonlinear stress, pressure, and viscous residuals close together in a chosen evolution norm;
4. establish stable-manifold persistence or localized-core/outer-tail gluing;
5. produce smooth finite-energy initial data that blow up.

The key next step is to insert (12) into the complete NS-07 perturbation budget and determine whether the R^-1/2 term is absorbable or whether a moment/cancellation condition on H[LW] is needed to improve it.
