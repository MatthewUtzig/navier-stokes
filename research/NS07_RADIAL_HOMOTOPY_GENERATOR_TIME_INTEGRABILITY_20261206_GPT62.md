# NS-07-S8: similarity-time integrability of the moving homotopy-cutoff generator residual

**Date:** 2026-12-06  
**Status:** exact conditional corollary of NS-07-S7; analytic profile hypotheses are unchanged.  
**Parent:** finite-energy localized-DSS-core reconstruction.

## 1. Input estimate

Use the notation and hypotheses of NS07_RADIAL_HOMOTOPY_SIMILARITY_GENERATOR_RESIDUAL_20261206_GPT62.md. In particular, for \(R\ge r_0\),
\[
\|\mathcal LW_R-\mathcal LW\|_{L^2_y}
\le D R^{-3/2}(1+\log(R/r_0))+B R^{-1/2},
\tag{1}
\]
where
\[
D=\sqrt{\frac{68\pi}{27}}\,C_L,\qquad
B=c_\chi C_A\sqrt{\frac{28\pi}{3}}.
\]
The constants \(C_L,C_A\) are those in the preceding note and depend on the uniform profile/pressure tails and the core bound for \(\mathcal LW\).

## 2. Expanding physical-radius cutoff

Choose \(R(s)=R_p e^{s/2}\) for \(s\ge0\), with \(R_p\ge r_0\), and set
\[
a=1+\log(R_p/r_0)\ge1.
\]
Then (1) becomes
\[
E(s):=\|\mathcal LW_{R(s)}-\mathcal LW\|_2
\le B R_p^{-1/2}e^{-s/4}
+D R_p^{-3/2}e^{-3s/4}(a+s/2).
\tag{2}
\]
Both terms are integrable in similarity time. Direct integration gives
\[
\boxed{
\|E\|_{L^1(0,\infty)}
\le 4B R_p^{-1/2}
+D R_p^{-3/2}\left(\frac{4a}{3}+\frac89\right).
}
\tag{3}
\]
Minkowski's inequality and the elementary Laplace moments
\[
\int_0^\infty e^{-s/2}ds=2,\quad
\int_0^\infty e^{-3s/2}ds=\frac23,\quad
\int_0^\infty se^{-3s/2}ds=\frac49,\quad
\int_0^\infty s^2e^{-3s/2}ds=\frac{16}{27}
\]
also yield
\[
\boxed{
\|E\|_{L^2(0,\infty)}
\le \sqrt2\,B R_p^{-1/2}
+D R_p^{-3/2}
\sqrt{\frac{2a^2}{3}+\frac{4a}{9}+\frac4{27}}.
}
\tag{4}
\]
Consequently the moving-cutoff similarity-generator error belongs to both
\(L^1_sL^2_y\) and \(L^2_sL^2_y\), with explicit bounds.

## 3. Interpretation

This is stronger than pointwise convergence of the cutoff residual: the total similarity-time forcing budget is finite. In an evolution argument whose perturbation space accepts \(L^1_sL^2_y\) or \(L^2_sL^2_y\) forcing, the generator contribution can therefore be treated as an integrable perturbation.

This statement does **not** assert that the full cutoff Navier--Stokes residual lies in either space. The nonlinear stress, viscous truncation, pressure projection, initial-time matching, and any unstable-mode projection must still be combined in the actual stability norm. In particular, an \(L^2_y\) bound is not silently identified with a homogeneous \(H^{-1}_y\) bound.

## 4. Scope

- The only new step beyond NS-07-S7 is exact integration of its explicit moving-radius bound.
- No new profile tail or pressure estimate is proved.
- The \(R_p^{-1/2}\) term is the dominant large-radius contribution to the displayed bound.
- No profile construction, stable-manifold persistence, finite-energy gluing, or blow-up theorem is claimed.
