# Global L6 tracking closes the local DSS Caccioppoli-to-BKM budget

**Date:** 2026-12-05

**Status:** conditional corollary with exact-rational receipt checker.

**Target:** unforced three-dimensional incompressible Navier–Stokes.

## 1. Result

The local relative-energy Caccioppoli estimate has annular cubic and pressure
flux terms. If the similarity-space perturbation E=U-W converges to zero in
global L6, both terms can be bounded without assuming global H1 convergence
or a separate local pressure-tail receipt.

This gives an intermediate stability criterion: global L6 tracking, which
is subcritical (not critical) for Navier–Stokes, suffices to obtain the local
spacetime-gradient error required by the BKM transfer.

The result remains conditional on L6 tracking, a smooth comparison profile,
and the profile enstrophy receipts. It does not prove L6 tracking or construct
the DSS profile.

## 2. Pressure difference in the canonical whole-space gauge

Let U and W be divergence-free fields in L6(R3), and set E=U-W. Choose the
whole-space Riesz pressure gauge. The pressure difference is the
Calderón–Zygmund pressure operator applied to
\[
U\otimes U-W\otimes W=E\otimes U+W\otimes E.
\]
Define C_{P,3} as an upper bound for the operator norm of the tensor-to-scalar
pressure map from L3(R3;R^{3x3}) to L3(R3). This constant is finite by the
Calderón–Zygmund theorem. Since L6 times L6 embeds into L3,
\[
\|\Pi(s)\|_{L^3(\mathbb R^3)}
\leq C_{P,3}\|E(s)\|_6
       \big(\|U(s)\|_6+\|W(s)\|_6\big).
\tag{2.1}
\]
A time-dependent spatially constant pressure gauge does not affect the
localized energy identity: for div E=0,
\[
\int \phi\,E\cdot\nabla\phi
=\frac12\int E\cdot\nabla(\phi^2)=0.
\]
The L3 Riesz representative has no additional nonzero entire harmonic
ambiguity in L3.

For the annulus A_phi=supp(grad phi), finite-volume Hölder gives
\[
\|\Pi\|_{L^{3/2}(A_\phi)}
\leq |A_\phi|^{1/3}\|\Pi\|_3,
\qquad
\|E\|_{L^3(A_\phi)}
\leq |A_\phi|^{1/6}\|E\|_6.
\]
Combining with (2.1),
\[
\|\Pi\|_{L^{3/2}(A_\phi)}\|E\|_{L^3(A_\phi)}
\leq |A_\phi|^{1/2} C_{P,3}
 \|E\|_6^2(\|U\|_6+\|W\|_6).
\tag{2.2}
\]
This controls the nonlocal pressure interaction without discarding the
pressure term or assuming a local harmonic-tail bound.

## 3. Periodwise L6-to-Caccioppoli estimate

Fix R>=1, a cutoff phi supported in B_{2R} and equal to one on B_R, and a
similarity period I_n of length P. Let
\[
e_n=\sup_{s\in I_n}\|E(s)\|_{L^6(\mathbb R^3)},\qquad
M_6=\sup_{n,s\in I_n}\big(\|U(s)\|_6+\|W(s)\|_6\big).
\]
Assume M_6 is finite. Also write
\[
\Gamma_W=\sup_{n,s\in I_n}\|\nabla W(s)\|_{L^\infty(B_{2R})},
\quad
M_W^{\rm loc}=\sup_{n,s\in I_n}\|W(s)\|_{L^\infty(A_\phi)}.
\]
Let
\[
\rho_n=\int_{I_n}\|R_W(s)\|_{L^2(B_{2R})}\,ds.
\]
For an exact profile, rho_n=0.

The elementary finite-volume bounds are
\[
\begin{aligned}
\|E\|_{L^2(B_{2R})}^2,\ \|E\|_{L^2(A_\phi)}^2
 &\leq |B_{2R}|^{2/3}e_n^2,\\
\|E\|_{L^3(A_\phi)}^3
 &\leq |B_{2R}|^{1/2}e_n^3,\\
\|\Pi\|_{L^{3/2}(A_\phi)}\|E\|_{L^3(A_\phi)}
 &\leq |B_{2R}|^{1/2}C_{P,3}M_6e_n^2,\\
\|\phi E(s_n)\|_2^2
 &\leq |B_{2R}|^{2/3}e_n^2,\\
\mathcal R_n
 &\leq |B_{2R}|^{1/3}e_n\rho_n.
\end{aligned}
\tag{3.1}
\]
Here A_phi is a subset of B_{2R}; the same ball-volume upper bound is used
for the annulus.

Substituting these receipts into the local Caccioppoli budget gives
\[
\begin{aligned}
\mathcal B_n\leq{}&
P|B_{2R}|^{2/3}
\left(\frac14+\Gamma_W
 +2C_\phi^2+C_\phi M_W^{\rm loc}+\frac12D_\phi\right)e_n^2\\
&+P C_\phi |B_{2R}|^{1/2}e_n^3\\
&+2P C_\phi |B_{2R}|^{1/2}C_{P,3}M_6e_n^2
+|B_{2R}|^{1/3}e_n\rho_n.
\end{aligned}
\tag{3.2}
\]
Consequently,
\[
G_n^2\leq |B_{2R}|^{2/3}e_n^2+2\mathcal B_n.
\tag{3.3}
\]
If e_n tends to zero and e_n rho_n tends to zero, then G_n tends to zero.
In particular, this holds for an exact comparison profile with rho_n=0.

## 4. BKM consequence

Suppose the comparison profile has a uniform positive local enstrophy-mass
receipt A_R and a global weak-profile gradient receipt C_G:
\[
A_R\leq\int_{I_n}\|\operatorname{curl}W(s)\|_{L^2(B_R)}^2\,ds,
\qquad
\int_{\mathbb R^3}|\nabla W(s)|_{\rm op}^2\,dy\leq C_G.
\]
Because W is divergence-free and belongs to L6 with global L2 gradient, the
global homogeneous Hodge identity gives
\[
\|\operatorname{curl}W(s)\|_{L^2(B_R)}^2\leq3C_G.
\]
The local BKM transfer therefore has the sufficient threshold
\[
G_n<\frac{A_R}{\sqrt{6PC_G}}.
\]
By (3.3), this threshold holds on every sufficiently late period whenever
e_n->0 and e_n rho_n->0. Each such period contributes a uniform positive
amount to the similarity-time BKM integral. Infinitely many periods force
divergence of the physical-time BKM integral as t approaches T.

## 5. Fully rational conservative receipts

For R an integer at least one, the volume estimate
\[
|B_{2R}|<\frac{704}{21}R^3
\]
and the elementary comparisons 704/21<64 and 704/21<36 imply
\[
|B_{2R}|^{2/3}<16R^2,\qquad
|B_{2R}|^{1/3}<4R,\qquad
|B_{2R}|^{1/2}<6R^2.
\]
The companion checker substitutes these rational upper bounds into (3.2)
and (3.3), then uses outward rational square-root bounds to test the BKM
threshold. It accepts a rational upper receipt for C_{P,3}; it does not
pretend to derive the Calderón–Zygmund operator norm numerically.

## 6. What this does and does not reduce

This result removes the need to separately prove small annular cubic-flux
and pressure-error receipts if global L6 tracking is already available.
It also avoids requiring global H1 convergence as an input to the local
gradient estimate.

The remaining central stability problem is to prove e_n->0 for an exact
unforced Navier–Stokes solution near the candidate DSS profile. For an
approximate profile, one additionally needs e_n rho_n->0. One must still
verify the profile enstrophy lower receipt, the global Hodge gradient receipt,
the canonical pressure relation, and all local smoothness assumptions.

This is a conditional stability-to-BKM theorem, not an existence proof for
the DSS profile and not an unconditional Navier–Stokes blowup result.
