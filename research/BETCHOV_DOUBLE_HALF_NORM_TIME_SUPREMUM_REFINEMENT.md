# Betchov strain-only closure using both exact half-norm identities

**Date:** 2026-12-05
**Status:** new conditional necessary profile obstruction; exact constants and scalar optimizers checked.
**Target:** smooth, unforced, backward discretely self-similar profiles on \(\mathbb R^3\) with sufficient spatial decay.
**Scope:** strengthens the existing Betchov/strain-only Sobolev bound. It does not construct a profile or prove finite-time blow-up.

## 1. Setting and inherited identities

Let \(W(s,y)\) be divergence-free and periodic in similarity time, possibly up to a fixed spatial rotation. Assume enough smoothness and decay to justify the integrations by parts, the Betchov identity, and the whole-space Sobolev inequality. Put
\[
S=\frac{\nabla W+(\nabla W)^{\mathsf T}}2,\qquad
\Omega=\nabla\times W,
\]
and use the period average \(\overline{F}=T^{-1}\int_0^T F(s)\,ds\). Define
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0,
\]
\[
X(s)=\|\nabla W(s)\|_2,\quad
Y(s)=\|\Delta W(s)\|_2,\quad
X_*=\operatorname*{ess\,sup}_s X(s),\quad
Y_*=\operatorname*{ess\,sup}_s Y(s).
\]
For divergence-free fields on \(\mathbb R^3\), Plancherel gives
\[
\|\nabla W\|_2=\|\Omega\|_2,\qquad
\|\Delta W\|_2=\|\nabla\Omega\|_2,
\]
so \(\overline{X^2}=B\) and \(\overline{Y^2}=A\).

The averaged vorticity-enstrophy identity is
\[
\overline{\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy}
=\nu A+\frac14B. \tag{1}
\]
The Betchov identity and the sharp trace-free symmetric \(3\times3\) inequality
\[
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|_F^3
\]
then give
\[
\boxed{\quad
\overline{\int_{\mathbb R^3}|S|_F^3\,dy}
\ge\frac{3\sqrt6}{4}\left(\nu A+\frac14B\right).
\quad} \tag{2}
\]
These are the same profile hypotheses and lower bound used in
[BETCHOV_STRAIN_ONLY_SOBOLEV_ENSTROPHY_BOUND.md](BETCHOV_STRAIN_ONLY_SOBOLEV_ENSTROPHY_BOUND.md).

## 2. Use both exact symmetric-gradient half-norm identities

The existing strain-only estimate uses the exact derivative identity
\(\|\nabla S\|_2^2=\frac12\|\Delta W\|_2^2\), but only the weaker
\(\|S\|_2\le\|\nabla W\|_2\). The zero-order identity supplies the missing factor:
\[
\boxed{\quad
\|S\|_2^2=\frac12\|\nabla W\|_2^2,\qquad
\|\nabla S\|_2^2=\frac12\|\Delta W\|_2^2.
\quad} \tag{3}
\]

For the first identity, expand the square:
\[
\|S\|_2^2
=\frac12\|\nabla W\|_2^2
+\frac12\int\partial_jW_i\,\partial_iW_j\,dy.
\]
The cross term vanishes because
\[
\int\partial_jW_i\,\partial_iW_j
=-\int W_i\,\partial_i(\nabla\cdot W)=0.
\]
For the second identity, expansion gives
\[
\|\nabla S\|_2^2
=\frac12\|\nabla^2W\|_2^2
+\frac12\sum_{i,j,k}\int
\partial_{kj}W_i\,\partial_{ki}W_j\,dy.
\]
Integrating the cross term by parts first in \(k\), then in \(i\), reduces it to a multiple of \(\nabla(\nabla\cdot W)\), hence it vanishes. Finally
\(\|\nabla^2W\|_2=\|\Delta W\|_2\) by Plancherel. These identities also follow from the Fourier-symbol audit in
[TRACEFREE_STRAIN_HALF_IDENTITIES_AUDIT.md](TRACEFREE_STRAIN_HALF_IDENTITIES_AUDIT.md).

## 3. Sharpened strain-only Sobolev estimate

Let
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}
\]
be the sharp whole-space Sobolev constant in
\(\|f\|_6\le C_S\|\nabla f\|_2\). Kato's inequality applies this to the tensor \(S\):
\[
\|S\|_6\le C_S\|\nabla S\|_2
=\frac{C_S}{\sqrt2}Y.
\]
Interpolation between \(L^2\) and \(L^6\), followed by (3), yields
\[
\begin{aligned}
\int|S|_F^3
&\le\|S\|_2^{3/2}\|S\|_6^{3/2}\\
&\le\left(\frac X{\sqrt2}\right)^{3/2}
\left(\frac{C_SY}{\sqrt2}\right)^{3/2}\\
&=\boxed{C_S^{3/2}2^{-3/2}X^{3/2}Y^{3/2}}.
\end{aligned} \tag{4}
\]
Since \(C_S^{3/2}=2/(3^{3/4}\pi)\), combining (2) and (4) gives
\[
\nu A+\frac14B
\le C_{\rm sh}\,
\overline{X^{3/2}Y^{3/2}},\qquad
\boxed{C_{\rm sh}=\frac{C_S^{3/2}}{3\sqrt3}
=\frac{2}{3^{9/4}\pi}.} \tag{5}
\]
In particular, the new coefficient is smaller than the coefficient in the
previous Betchov/strain-only closure because (4) uses the exact zero-order
half-norm identity as well as the derivative half-norm identity.

## 4. Two asymmetric time-average bounds

The time supremum \(X_*\) and the averaged second moments give
\[
\begin{aligned}
\overline{X^{3/2}Y^{3/2}}
&\le X_*\,\overline{X^{1/2}Y^{3/2}}\\
&\le X_*\,(\overline{X^2})^{1/4}
             (\overline{Y^2})^{3/4}\\
&=X_*B^{1/4}A^{3/4}.
\end{aligned} \tag{6}
\]
The second inequality is Hölder with exponents \(4\) and \(4/3\).
Interchanging the roles of \(X\) and \(Y\) gives
\[
\boxed{\quad
\overline{X^{3/2}Y^{3/2}}
\le\min\{X_*A^{3/4}B^{1/4},\
         Y_*A^{1/4}B^{3/4}\}.
\quad} \tag{7}
\]
Combining (5) and (7), and setting \(r=A/B>0\), forces
\[
\boxed{\quad
X_*\ge C_{\rm sh}^{-1}
\left(\nu r^{1/4}+\frac14r^{-3/4}\right),
\quad} \tag{8}
\]
\[
\boxed{\quad
Y_*\ge C_{\rm sh}^{-1}
\left(\nu r^{3/4}+\frac14r^{-1/4}\right),
\quad} \tag{9}
\]
where \(C_{\rm sh}^{-1}=3^{9/4}\pi/2\).

## 5. Optimized individual and ratio-free peak obstructions

The first scalar expression in (8) has its unique minimum at
\(r_X=3/(4\nu)\); the expression in (9) has its unique minimum at
\(r_Y=1/(12\nu)\). Consequently every profile in the stated class must obey
\[
\boxed{\quad X_*\ge3\sqrt6\,\pi\,\nu^{3/4},\qquad
Y_*\ge\frac{3\sqrt6\,\pi}{2}\nu^{1/4}.\quad} \tag{10}
\]
The two individual minimizers differ, so these two equality cases are not
claimed to be simultaneously realizable by one profile.

Multiplying (8) and (9) before optimizing gives the stronger joint statement
\[
\begin{aligned}
X_*Y_*
&\ge C_{\rm sh}^{-2}
\left(\nu^2r+\frac\nu2+\frac1{16r}\right)\\
&\ge C_{\rm sh}^{-2}\nu
=\boxed{\frac{81\sqrt3\,\pi^2}{4}\nu}.
\end{aligned} \tag{11}
\]
The last step is AM--GM:
\(\nu^2r+1/(16r)\ge\nu/2\). Equality in this scalar inequality occurs
at \(r=1/(4\nu)\); it is not a claim of equality for a Navier–Stokes profile.

## 6. Exact comparison with the previous closure

The previous Betchov/strain-only note obtained
\[
\nu A+\frac14B\le C_{\rm old}(X_*Y_*)^{3/2},\qquad
C_{\rm old}=\frac{4}{9\,6^{1/4}\pi}.
\]
Using the additional identity \(\|S\|_2=X/\sqrt2\) changes the
product-only coefficient to
\[
C_{\rm sh}=\frac{2}{3^{9/4}\pi}
=2^{-3/4}C_{\rm old}.
\]
Thus the lower-bound coefficient for \((X_*Y_*)^3\) improves by the
factor \(2^{3/2}=2\sqrt2\). More importantly, retaining the two
asymmetric time-average estimates (6)--(7), rather than replacing them
immediately by the product of suprema, yields the ratio-free product floor
(11). That joint floor is not obtained by merely rewriting the earlier
product-only inequality.

## 7. Interpretation and limitations

- This is a necessary obstruction for a smooth, decaying, similarity-periodic profile; it does not construct such a profile.
- The Betchov identity requires the stated decay or periodic spatial boundary conditions so that boundary fluxes vanish.
- \(X_*\) and \(Y_*\) are true essential suprema over the complete similarity period, not sampled grid maxima.
- The Sobolev constant is for \(\mathbb R^3\). A torus result needs the appropriate periodic constant and a separate low-frequency treatment.
- The estimates can exclude a candidate only if rigorous upper bounds on its profile norms contradict (10) or (11).
- Neither the algebraic regression nor this necessary estimate verifies a numerical certificate, proves profile existence or stability, or establishes finite-time blow-up.

## 8. Reproducibility

Run:
\`\`\`sh
python3 -B research/check_betchov_double_half_norm_time_supremum.py
\`\`\`
The companion uses exact rational arithmetic for the Fourier-symbol half-norm
identities, coefficient comparisons and scalar minimizers. It is a regression
check, not a proof of the analytic integration-by-parts or Hölder steps.
