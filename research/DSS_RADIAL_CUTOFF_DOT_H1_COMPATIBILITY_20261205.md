# Radial-cutoff correction is small in the energy topology

**Date:** 2026-12-05 19:15 UTC  
**Status:** conditional analytic localization lemma; not a blow-up proof.  
**Related files:** DSS_RADIAL_LEADING_TAIL_BOGOVSKII_OBSTRUCTION_20261205.md, DSS_ZERO_TRACE_DIVERGENCE_CORRECTION_LOWER_BOUND_20261205.md, DSS_HOMOGENEOUS_TAIL_EXPLICIT_ANGULAR_CORRECTION_20261205.md.

## 1. Why the topology matters

The Alpöge–Buckmaster perturbative stability argument uses the homogeneous divergence-free energy space
\[
X=\dot H^1_{\mathrm{div}}(\mathbb R^3),\qquad
\|v\|_X=\|\nabla v\|_{L^2}.
\]
It does not require the localization correction to tend to zero in \(L^3\). Source: upstream paper PDF, Section 3.1 / Proposition 2.1:
https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf

The preceding negative-Sobolev note shows that a nonzero \(r^{-1}\) radial tail can force a scale-independent \(L^3\) correction. That is not an obstruction in \(X\).

## 2. Hypotheses and zero-mean compatibility

Let \(W:\mathbb R^3\to\mathbb R^3\) be smooth and divergence-free, with
\[
|W(x)|\leq C(1+|x|)^{-1},\qquad
|\nabla W(x)|\leq C(1+|x|)^{-2}.
\]
Choose a smooth radial cutoff \(\chi_R(x)=\chi(|x|/R)\), where \(\chi=1\) on \([0,1]\), \(\chi=0\) on \([2,\infty)\), and \(\chi'\) is supported in \((1,2)\). Set
\[
A_R=\{R<|x|<2R\},\qquad
f_R=\nabla\chi_R\cdot W.
\]
Since \(\operatorname{div}W=0\),
\[
f_R=\operatorname{div}(\chi_R W)\quad\text{on }A_R.
\]
Moreover,
\[
\int_{A_R}f_R\,dx
=\int_{\partial A_R}\chi_R W\cdot n\,dS
=-\int_{|x|=R}W\cdot\omega\,dS=0,
\]
where the last equality follows from the divergence theorem on \(B_R\), using smoothness and \(\operatorname{div}W=0\) throughout the ball. Thus \(f_R\in L^2_0(A_R)\), the compatibility condition for a zero-trace divergence solver.

## 3. Source scaling and generic energy correction

On \(A_R\), \(|\nabla\chi_R|\leq C R^{-1}\) and \(|W|\leq C R^{-1}\), so
\[
|f_R(x)|\leq C R^{-2},\qquad
\boxed{\|f_R\|_{L^2(A_R)}\leq C R^{-1/2}.}
\]
The critical source norm satisfies \(\|f_R\|_{L^{3/2}(A_R)}=O(1)\).

Fix the reference annulus \(A=\{1<|y|<2\}\). On this fixed smooth connected domain, use a bounded right inverse
\[
\mathcal B_A:L^2_0(A)\longrightarrow W^{1,2}_0(A;\mathbb R^3),
\quad
\operatorname{div}\mathcal B_A F=F,
\quad
\|\nabla\mathcal B_A F\|_2\leq C_A\|F\|_2.
\]
The constant depends on the reference annulus, not on its dilation.

Define
\[
F_R(y)=R^2 f_R(Ry),\qquad
Z_R=\mathcal B_A F_R,\qquad
z_R(x)=R^{-1}Z_R(x/R).
\]
Then
\[
\operatorname{div}_x z_R(x)=R^{-2}\operatorname{div}_y Z_R(x/R)=f_R(x),
\]
and
\[
\|F_R\|_{L^2(A)}=R^{1/2}\|f_R\|_{L^2(A_R)},\qquad
\|\nabla z_R\|_{L^2(A_R)}
=R^{-1/2}\|\nabla Z_R\|_{L^2(A)}.
\]
Consequently,
\[
\boxed{
\|\nabla z_R\|_{L^2(A_R)}
\leq C_A\|f_R\|_{L^2(A_R)}
=O(R^{-1/2}).
}
\]

## 4. Preferred construction: explicit leading-tail correction

Suppose the far field has
\[
W(r,\omega)=r^{-1}A(\omega)+E(r,\omega),\qquad
|E(r,\omega)|\leq C r^{-1-\delta}.
\]
Write \(A=A_r\omega+A_T\). Divergence-freeness of the homogeneous leading field gives
\[
\operatorname{div}_{S^2}A_T=-A_r,\qquad \int_{S^2}A_r\,d\omega=0.
\]
Solve the mean-zero spherical Poisson equation
\[
\Delta_{S^2}\psi=A_r,\qquad \int_{S^2}\psi\,d\omega=0.
\]
Then
\[
z_R^{\mathrm{lead}}=R^{-1}\chi'(r/R)\nabla_{S^2}\psi
\]
is smooth, tangential, zero on the transition boundaries, and satisfies exactly
\[
\operatorname{div}z_R^{\mathrm{lead}}
=\nabla\chi_R\cdot(r^{-1}A).
\]
It has
\[
\|\nabla z_R^{\mathrm{lead}}\|_2=O(R^{-1/2}),\quad
\|z_R^{\mathrm{lead}}\|_6=O(R^{-1/2}),\quad
\|z_R^{\mathrm{lead}}\|_3=O(1).
\]
The angular Poisson solver commutes with rotations, so this canonical correction preserves angular symmetries of \(A_r\).

## 5. Correct the faster-decaying remainder

The remainder source
\[
f_R^{\mathrm{rem}}=\nabla\chi_R\cdot E
\]
satisfies
\[
\|f_R^{\mathrm{rem}}\|_{L^2(A_R)}
=O(R^{-1/2-\delta}).
\]
If the profile and leading tail have zero flux through spheres, then \(f_R^{\mathrm{rem}}\) has zero mean on the annulus. Apply the fixed-annulus \(L^2\) right inverse only to this remainder:
\[
\|\nabla z_R^{\mathrm{rem}}\|_2
\leq C_A\|f_R^{\mathrm{rem}}\|_2
=O(R^{-1/2-\delta}).
\]
The full correction \(z_R=z_R^{\mathrm{lead}}+z_R^{\mathrm{rem}}\) therefore solves
\[
\operatorname{div}z_R=\nabla\chi_R\cdot W,\qquad
\|\nabla z_R\|_2=O(R^{-1/2}).
\]

## 6. Energy-space and smooth-data consequence

The corrected field
\[
W_R=\chi_R W-z_R
\]
is compactly supported, belongs to \(W^{1,2}(\mathbb R^3)\), and is divergence-free in distributions. Its zero extension is legitimate because the remainder correction has zero trace. Sobolev gives
\[
\|z_R\|_{L^6(\mathbb R^3)}
\leq C_S\|\nabla z_R\|_2
=O(R^{-1/2}).
\]
The tail truncation obeys
\[
\|\nabla[(1-\chi_R)W]\|_2=O(R^{-1/2}),
\]
since \(|\nabla W|\lesssim r^{-2}\) outside \(R\) and \(|\nabla\chi_R||W|\lesssim R^{-2}\) on the transition annulus. Hence
\[
\boxed{\|W_R-W\|_{\dot H^1}=O(R^{-1/2}).}
\]

For smooth compactly supported initial data, extend \(W_R\) by zero and convolve with a compactly supported radial mollifier. Convolution preserves divergence-freeness and compact support, and converges in \(W^{1,2}\). Choose the mollification error below the stability margin. Thus the correction itself need not be smooth for the density step.

## 7. Reconciliation with the critical \(L^3\) lower bound

There is no contradiction with the negative-Sobolev result. For a nonzero leading radial coefficient, the duality test can give
\[
\|z_R\|_3\geq c>0
\]
uniformly in \(R\), while the energy estimate gives
\[
\|\nabla z_R\|_2+\|z_R\|_6=O(R^{-1/2}).
\]
The natural scale of a field of amplitude \(R^{-1}\) on an annulus of volume \(R^3\) is
\[
\|z_R\|_3\sim R^0,\qquad
\|z_R\|_6\sim R^{-1/2},\qquad
\|\nabla z_R\|_2\sim R^{-1/2}.
\]
Therefore an \(L^3\)-smallness gate is the wrong criterion for this stability theorem.

The explicit leading-tail construction and exact degree-one constants are recorded in DSS_HOMOGENEOUS_TAIL_EXPLICIT_ANGULAR_CORRECTION_20261205.md.

## 8. Remaining verification obligations

1. Verify the precise tail bounds and their uniformity for the selected similarity-time slice of the actual profile.
2. Verify the actual leading coefficient \(A_r\), its mean-zero property, and the remainder decay from the paper/certificate.
3. Verify the annular right-inverse hypotheses and the zero-flux condition for the remainder.
4. Check all symmetry/weighted constraints in the exact stability proposition.
5. Extract the exact perturbation threshold and confirm that the constructed data meet every hypothesis.

**Conclusion:** the critical-\(L^3\) lower bound is not an obstruction to localization in \(\dot H^1\). The leading homogeneous tail admits an explicit angular correction; the faster-decaying remainder has an \(O(R^{-1/2-\delta})\) energy correction. This remains a conditional localization lemma, not the complete blow-up proof.

## 9. Regression checker

Run:

~~~sh
python3 -B -W error research/check_dss_radial_cutoff_dot_h1_compatibility.py
~~~

The checker verifies scaling exponents and dilation identities only. It does not prove the Bogovskii theorem, the profile hypotheses, or the full blow-up construction.

## 10. Quantitative cutoff radius

For the quintic cutoff, \(\|\chi'\|_\infty=15/8=:C_\chi\). Suppose the certified tail constants are
\[
|W|\leq C_0r^{-1},\qquad
|\nabla W|\leq C_1r^{-2},\qquad
|E|\leq C_Er^{-1-\delta}.
\]
Then
\[
\begin{aligned}
\|\nabla[(1-\chi_R)W]\|_2^2
&\leq 2\int_{r>R}|\nabla W|^2\,dx
+2\int_{A_R}|\nabla\chi_R|^2|W|^2\,dx\\
&\leq \frac{8\pi}{R}\left(C_1^2+C_0^2C_\chi^2\right).
\end{aligned}
\]
Since \(|A_R|=28\pi R^3/3\),
\[
\|f_R^{\mathrm{rem}}\|_2
\leq C_\chi C_E\sqrt{\frac{28\pi}{3}}R^{-1/2-\delta},
\]
and the remainder correction satisfies
\[
\|\nabla z_R^{\mathrm{rem}}\|_2
\leq C_A C_\chi C_E\sqrt{\frac{28\pi}{3}}R^{-1/2-\delta}.
\]
Combining the three pieces by the triangle inequality gives
\[
\begin{aligned}
\|W_R-W\|_{\dot H^1}
\leq R^{-1/2}\Bigg[
&\sqrt{8\pi(C_1^2+C_0^2C_\chi^2)}\\
&+\sqrt{40\|\nabla_{S^2}\psi\|_2^2+\frac{10}{7}\|A_r\|_2^2}\\
&+C_A C_\chi C_E\sqrt{\frac{28\pi}{3}}R^{-\delta}
\Bigg].
\end{aligned}
\]
This makes the cutoff-radius choice quantitative once the profile-tail constants, angular coefficients, remainder exponent, annular right-inverse constant, and stability threshold are known. Those inputs must come from the verified profile/certificate; no numerical values are assumed here.

For a simple sufficient choice when \(R\geq1\), define
\[
C_*=
\sqrt{8\pi(C_1^2+C_0^2C_\chi^2)}
+\sqrt{40\|\nabla_{S^2}\psi\|_2^2+\frac{10}{7}\|A_r\|_2^2}
+C_A C_\chi C_E\sqrt{\frac{28\pi}{3}}.
\]
Then \(\|W_R-W\|_{\dot H^1}\leq C_*R^{-1/2}\), so any certified stability threshold \(\varepsilon_*>0\) is met by choosing
\[
R\geq\max\left\{1,\left(\frac{C_*}{\varepsilon_*}\right)^2\right\}.
\]
This is a sufficient radius bound, not a claim that the constants have already been extracted for the published profile.
