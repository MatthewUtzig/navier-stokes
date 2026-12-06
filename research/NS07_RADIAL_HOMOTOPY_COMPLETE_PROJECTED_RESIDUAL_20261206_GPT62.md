# NS-07-S9: full solenoidal projected residual for the radial-homotopy cutoff

**Date:** 2026-12-06  
**Status:** conditional mixed-space residual estimate combining NS-07-S6/S7/S8 and the static homotopy cutoff.  
**Parent:** finite-energy localized-DSS-core reconstruction.

## 1. Setup and norm

Assume the hypotheses of:
- NS07_RADIAL_HOMOTOPY_SOLENOIDAL_CUTOFF_20261206_GPT62.md, with constants \(C_0,C_1,c_1\) and
  \[
  \|\nabla(W_R-W)\|_2\le C_H R^{-1/2};
  \]
- NS07_RADIAL_HOMOTOPY_SIMILARITY_GENERATOR_RESIDUAL_20261206_GPT62.md, with
  \[
  \|\mathcal L(W_R-W)\|_2
  \le D R^{-3/2}(1+\log(R/r_0))+B R^{-1/2}.
  \]

Here
\[
D=\sqrt{\frac{68\pi}{27}}C_L,\qquad
B=c_\chi C_A\sqrt{\frac{28\pi}{3}}.
\]
Define the solenoidal mixed forcing space
\[
\mathcal X=L^2(\mathbb R^3)+\dot H^{-1}(\mathbb R^3)
\]
with its sum norm
\[
\|f\|_{\mathcal X}
=\inf_{f=f_2+f_{-1}}
\left(\|f_2\|_2+\|f_{-1}\|_{\dot H^{-1}}\right).
\]
The Leray projector \(\mathbb P\) is bounded on \(\dot H^{-1}\).

## 2. Pointwise stress-tail bound

The static homotopy construction gives
\[
W_R=\chi_RW+\nabla\chi_R\times A,\qquad |A|\le C_0,
\]
where the radial cutoff is chosen with (0\le\chi_R\le1).
On the shell \(R\le r\le2R\),
\[
|\nabla\chi_R\times A|
\le \frac{c_1C_0}{R}
\le\frac{2c_1C_0}{r}.
\]
Since \(W_R=0\) for \(r\ge2R\), and \(|W|\le C_0/r\) for \(r\ge R\),
\[
|W_R(y)|\le\frac{C_R}{r},\qquad
C_R:=C_0(1+2c_1),\quad r\ge R.
\]
Consequently, with \(F_R=W_R\otimes W_R-W\otimes W\),
\[
|F_R(y)|\le C_F r^{-2}\mathbf1_{\{r\ge R\}},
\qquad C_F:=C_0^2+C_R^2.
\]
The tail is square-integrable and
\[
\boxed{
\|F_R\|_2^2
\le4\pi C_F^2\int_R^\infty r^{-2}\,dr
=\frac{4\pi C_F^2}{R},
\qquad
\|F_R\|_2\le2\sqrt\pi C_FR^{-1/2}.
}
\tag{1}
\]

For divergence of a tensor, the homogeneous duality estimate gives
\[
\|\mathbb P\nabla\cdot F_R\|_{\dot H^{-1}}
\le\|F_R\|_2.
\tag{2}
\]

## 3. Viscous truncation

Let \(\delta W_R=W_R-W\). Since
\[
\Delta\delta W_R=\nabla\cdot\nabla\delta W_R,
\]
the homogeneous dual estimate gives
\[
\boxed{
\|\nu\Delta\delta W_R\|_{\dot H^{-1}}
\le\nu\|\nabla\delta W_R\|_2
\le\nu C_HR^{-1/2}.
}
\tag{3}
\]

## 4. Complete projected profile residual

The unforced profile equation, after Leray projection, is
\[
\mathcal LW-\nu\Delta W+
\mathbb P\nabla\cdot(W\otimes W)=0.
\]
For the compactly supported solenoidal cutoff define
\[
\mathcal R_R
:=\mathcal LW_R-\nu\Delta W_R+
\mathbb P\nabla\cdot(W_R\otimes W_R).
\]
Subtract the exact profile equation:
\[
\mathcal R_R
=\underbrace{\mathcal L\delta W_R}_{L^2}
+\underbrace{\left[-\nu\Delta\delta W_R+
\mathbb P\nabla\cdot F_R\right]}_{\dot H^{-1}}.
\]
Equations (1)--(3) and the NS-07-S7 generator estimate imply
\[
\boxed{
\|\mathcal R_R\|_{\mathcal X}
\le B_{\rm all}R^{-1/2}
+D R^{-3/2}(1+\log(R/r_0)),
}
\tag{4}
\]
where
\[
B_{\rm all}:=
B+\nu C_H+2\sqrt\pi C_F.
\]
The pressure does not appear because it is a gradient and is annihilated by \(\mathbb P\). No identification of \(L^2\) with \(\dot H^{-1}\) is made: the generator term is placed in the \(L^2\) summand, while the viscous and nonlinear terms are placed in the \(\dot H^{-1}\) summand.

## 5. Similarity-time integrability

For \(R(s)=R_pe^{s/2}\), \(s\ge0\), with \(R_p\ge r_0\), set \(a=1+\log(R_p/r_0)\). From (4),
\[
\|\mathcal R_{R(s)}\|_{\mathcal X}
\le B_{\rm all}R_p^{-1/2}e^{-s/4}
+D R_p^{-3/2}e^{-3s/4}(a+s/2).
\]
Thus
\[
\boxed{
\|\mathcal R_{R(\cdot)}\|_{L^1_s\mathcal X}
\le4B_{\rm all}R_p^{-1/2}
+D R_p^{-3/2}\left(\frac{4a}{3}+\frac89\right).
}
\tag{5}
\]
Minkowski and the same Laplace moments give
\[
\boxed{
\|\mathcal R_{R(\cdot)}\|_{L^2_s\mathcal X}
\le\sqrt2 B_{\rm all}R_p^{-1/2}
+D R_p^{-3/2}
\sqrt{\frac{2a^2}{3}+\frac{4a}{9}+\frac4{27}}.
}
\tag{6}
\]
This is a complete projected profile-equation residual estimate in the mixed forcing space \(L^1_s\mathcal X\cap L^2_s\mathcal X\), conditional on the stated profile and pressure tails.

## 6. What this advances—and what it does not

This combines three previously separate pieces for the radial-homotopy cutoff:
1. static homogeneous-\(H^1\) truncation control;
2. exact moving similarity-generator commutation and its \(L^2\) residual;
3. nonlinear-stress and viscous truncation control in \(\dot H^{-1}\).

It therefore closes the bookkeeping gap for the **projected residual of the truncated profile** in the stated mixed norm.

It does not prove that the linearized evolution around the profile is stable in \(\mathcal X\), that the unstable mode is correctly projected, or that an integrable residual yields a global perturbative solution. It also does not supply smooth finite-energy initial data, verify the external certificate, or prove finite-time blow-up. Those are separate, essential steps.
