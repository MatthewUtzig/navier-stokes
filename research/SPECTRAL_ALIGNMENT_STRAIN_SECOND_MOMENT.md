# Spectral-alignment upper bound for the enstrophy-weighted strain second moment

**Date:** 2026-12-05
**Status:** exact conditional matrix inequality plus a profile-level second-moment enclosure. This is not a profile construction or a blow-up theorem.
**Parent:** the alignment-defect and second-moment strain-superlevel analyses.

## 1. Pointwise spectral inequality

Let \(S\) be a real symmetric trace-free \(3\times3\) matrix, with ordered eigenvalues
\[
\lambda_1\geq\lambda_2\geq\lambda_3,\qquad
\lambda_1+\lambda_2+\lambda_3=0.
\]
For \(\Omega\in\mathbb R^3\), define the nonnegative alignment defect
\[
\delta=\lambda_1|\Omega|^2-\Omega\cdot S\Omega\geq0.
\]
Then
\[
\boxed{
\lambda_1^2|\Omega|^2
\leq |S\Omega|^2+(-\lambda_3)\delta.
}
\tag{1}
\]
In particular, if \(\lambda_1\leq M\), then \(-\lambda_3=\lambda_1+\lambda_2\leq2\lambda_1\leq2M\), so
\[
\boxed{
\lambda_1^2|\Omega|^2
\leq |S\Omega|^2+2M\delta.
}
\tag{2}
\]

**Proof.** The case \(\Omega=0\) is immediate. Otherwise write \(e=\Omega/|\Omega|\) in an orthonormal eigenbasis of \(S\). Then
\[
\frac{\delta}{|\Omega|^2}
=(\lambda_1-\lambda_2)e_2^2
 +(\lambda_1-\lambda_3)e_3^2,
\]
and
\[
\lambda_1^2-|Se|^2
=(\lambda_1-\lambda_2)(\lambda_1+\lambda_2)e_2^2
 +(\lambda_1-\lambda_3)(\lambda_1+\lambda_3)e_3^2.
\]
Trace-freeness gives \(\lambda_1+\lambda_2=-\lambda_3\) and \(\lambda_1+\lambda_3=-\lambda_2\leq-\lambda_3\). Since both eigenvalue gaps are nonnegative, the second display is at most \((-\lambda_3)\delta/|\Omega|^2\). Multiplying by \(|\Omega|^2\) proves (1). Finally, \(\lambda_1\geq0\) and \(-\lambda_3=\lambda_1+\lambda_2\leq2\lambda_1\), proving (2).

The local coefficient in (1) is sharp: for \(\Omega=e_2\), equality holds. The global factor \(2\) in (2) is sharp as a uniform replacement for \((-\lambda_3)/M\): the spectra \((1,1-\varepsilon,-2+\varepsilon)\) have \((-\lambda_3)/\lambda_1=2-\varepsilon\).

For an incompressible velocity field \(W\), the antisymmetric part of \(\nabla W\) annihilates \(\Omega=\nabla\times W\). Thus
\[
(\Omega\cdot\nabla)W=S\Omega,
\]
so the first term on the right of (1) is the squared vorticity-stretching vector.

## 2. Profile-level second-moment enclosure

Assume \(W(s,y)\) is a smooth divergence-free unforced self-similar profile on \(\mathbb R^3\), periodic in similarity time (or relative-periodic under an orthogonal symmetry), with sufficient spatial decay and regularity for the integrations by parts below. Put
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,\qquad
\lambda_j=\lambda_j(S).
\]
Over one similarity period define
\[
\begin{aligned}
\mathcal A&=\int\!\!\int|\nabla\Omega|^2,&
\mathcal B&=\int\!\!\int|\Omega|^2>0,\\
\mathcal C&=\int\!\!\int|S\Omega|^2,&
\mathcal D&=\int\!\!\int
  \big(\lambda_1|\Omega|^2-\Omega\cdot S\Omega\big),\\
\mathcal E&=\int\!\!\int(-\lambda_3)
  \big(\lambda_1|\Omega|^2-\Omega\cdot S\Omega\big).
\end{aligned}
\]
All space-time integrals cover the full similarity period and all of \(\mathbb R^3\). The defect gives \(\mathcal D,\mathcal E\geq0\).

Integrating (1) gives the cap-free enclosure
\[
\boxed{
Q:=\frac{1}{\mathcal B}\int\!\!\int
|\Omega|^2\lambda_1^2
\leq\widehat Q_{\rm local}
:=\frac{\mathcal C+\mathcal E}{\mathcal B}.
}
\tag{3}
\]
If a global cap \(\lambda_1\leq M\) is available, (2) gives the alternative
\[
\boxed{
Q\leq\widehat Q_{\rm cap}
:=\frac{\mathcal C+2M\mathcal D}{\mathcal B}.
}
\tag{4}
\]
If both enclosures are certified, use the smaller upper bound. The local route (3) does not require a global cap on \(\lambda_1\), but it does require a validated enclosure of the weighted local-eigenvalue integral \(\mathcal E\).

### Direct Sobolev alternative without a Calderón–Zygmund constant

There is a second analytic route to an upper bound for \(Q\) that avoids the Riesz-transform constant in the Gagliardo–Nirenberg/Calderón–Zygmund estimate.

Write the antisymmetric part of the velocity gradient as
\[
K=\frac12(\nabla W-\nabla W^{\mathsf T}).
\]
For a divergence-free three-dimensional field,
\[
|\Omega|^2=2|K|_{\mathrm F}^2,\qquad
|\nabla W|_{\mathrm F}^2=|S|_{\mathrm F}^2+|K|_{\mathrm F}^2.
\]
The trace-free spectral inequality \(\lambda_1^2\le\frac23|S|_{\mathrm F}^2\) and \(4ab\le(a+b)^2\) give the pointwise estimate
\[
\boxed{
\lambda_1^2|\Omega|^2
\le\frac43|S|_{\mathrm F}^2|K|_{\mathrm F}^2
\le\frac13\bigl(|S|_{\mathrm F}^2+|K|_{\mathrm F}^2\bigr)^2
=\frac13|\nabla W|_{\mathrm F}^4.
}
\tag{8}
\]
The factor \(1/3\) is sharp as a pointwise algebraic constant: equality is attained by \(S=\operatorname{diag}(1,-1/2,-1/2)\) and a skew matrix whose three independent entries have magnitude \(1/2\).

For \(F=\nabla W\), scalar Sobolev applied to \(|F|\), the Kato inequality, and the Fourier identity \(\|\nabla^2W\|_2=\|\Delta W\|_2\) imply
\[
\|\nabla W\|_6\le C_S\|\Delta W\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Interpolation between \(L^2\) and \(L^6\) gives
\[
\|\nabla W\|_4^4
\le\|\nabla W\|_2\|\nabla W\|_6^3
\le C_S^3\|\nabla W\|_2\|\Delta W\|_2^3.
\]
Consequently, if
\[
G_*=\sup_{s\in[0,P]}\|\nabla W(s)\|_2<\infty,\qquad
H_*=\sup_{s\in[0,P]}\|\Delta W(s)\|_2<\infty,
\]
then
\[
\boxed{
Q\le\widehat Q_{\mathrm{Sob}}
:=\frac{C_S^3G_*H_*^3}{3\mathcal B},
\qquad
\frac{C_S^3}{3}=\frac{4}{9\sqrt3\,\pi^2}.
}
\tag{9}
\]
The displayed \(C_S\) is the Euclidean \(\mathbb R^3\) Sobolev constant; on \(\mathbb T^3\), replace it with a torus Sobolev estimate and retain the low-frequency term. Bound (9) is not asserted for periodic profiles as written.

For divergence-free decaying fields, \(\|\nabla W\|_2=\|\Omega\|_2\) and \(\|\Delta W\|_2=\|\nabla\Omega\|_2\). Thus the required inputs are uniform-in-similarity-time enstrophy and enstrophy-dissipation bounds. A conditional route to such a uniform bound is being developed in PR #141 (periodic-profile H1-vorticity dissipation); its stronger profile hypotheses must be independently certified and do not follow from the averaged enstrophy identity alone.

When available, use the minimum of the local spectral, cap-based, and direct Sobolev upper bounds. The Sobolev route replaces the unspecified Calderón–Zygmund operator constant by an explicit scalar Sobolev constant, but it requires uniform-in-time \(G_*\) and \(H_*\). The companion exact-rational checker, research/check_direct_sobolev_strain_second_moment.py, verifies the pointwise matrix inequality, its equality case, and the interpolation exponents; it does not verify the continuum Sobolev inequality or the profile hypotheses.

The new observable \(\mathcal C\) is quartic in first derivatives of \(W\). It avoids the \(D_s^{3/2}\) similarity-time quantity required by the previous Sobolev route. This is a different certificate target, not a derivation of a bound for \(\mathcal C\) from the averaged enstrophy identity.

## 3. Alignment-improved mean

The time-local vorticity-enstrophy identity for the stated profile class is
\[
\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy
=\nu\|\nabla\Omega\|_2^2
 +\tfrac14\|\Omega\|_2^2
 +\tfrac12\frac{d}{ds}\|\Omega\|_2^2.
\]
Period averaging cancels the derivative. Adding the alignment defect yields
\[
\boxed{
\kappa_{\rm al}:=
\frac{\int\!\!\int\lambda_1|\Omega|^2}{\mathcal B}
=\frac{\nu\mathcal A+\mathcal B/4+\mathcal D}{\mathcal B}.
}
\tag{5}
\]
Under the probability measure
\[
d\mu=\mathcal B^{-1}|\Omega|^2\,dy\,ds,
\]
the random variable \(X=\lambda_1\) has mean \(\mathbb E_\mu X=\kappa_{\rm al}\) and second moment \(\mathbb E_\mu X^2=Q\leq\widehat Q\).

## 4. Sharper superlevel-mass inference

Let \(c\geq0\) with \(c<\kappa_{\rm al}\), and suppose a certified second-moment upper bound \(\widehat Q\) is available. Jensen requires \(\widehat Q\geq\kappa_{\rm al}^2\); if a proposed enclosure has \(\widehat Q<\kappa_{\rm al}^2\), at least one enclosure or profile hypothesis is inconsistent.

Cantelli's one-sided variance inequality, with
\[
\operatorname{Var}_\mu(X)
=Q-\kappa_{\rm al}^2
\leq\widehat Q-\kappa_{\rm al}^2,
\]
gives
\[
\boxed{
\mu(\lambda_1>c)
\geq
\frac{(\kappa_{\rm al}-c)^2}
{\widehat Q-\kappa_{\rm al}^2+(\kappa_{\rm al}-c)^2}.
}
\tag{6}
\]
If a global cap \(X\leq M\) is also known, the support argument independently gives
\[
\mu(\lambda_1>c)\geq
\frac{\kappa_{\rm al}-c}{M-c},
\qquad 0\leq c<\kappa_{\rm al}\leq M.
\tag{7}
\]
Take the maximum of (6) and (7). Unlike the earlier Cauchy–Schwarz estimate \((\kappa_{\rm al}-c)^2/\widehat Q\), (6) uses the variance rather than the raw second moment. For every \(c>0\) with \(c<\kappa_{\rm al}\), its denominator is strictly smaller than \(\widehat Q\), so it gives a strictly stronger lower bound.

The cap-free enclosure (3) can therefore yield a superlevel-mass obstruction even when no global \(L^\infty\) strain cap has been established.

## 5. Certificate and verification obligations

A rigorous profile certificate should enclose, over the complete similarity period and all spatial tails:

1. \(\mathcal B>0\), \(\mathcal A\), and the profile identity used in (5);
2. \(\mathcal C=\int\!\!\int|S\Omega|^2\);
3. either \(\mathcal E=\int\!\!\int(-\lambda_3)\delta\), or both \(M\) and \(\mathcal D\);
4. the mean \(\kappa_{\rm al}\) and second-moment upper bound \(\widehat Q\);
5. the spatial-tail, time-quadrature, interpolation, and outward-rounding errors separately.

The scalar defect \(\delta=\lambda_1|\Omega|^2-\Omega\cdot S\Omega\) is well-defined at eigenvalue crossings; no eigenvector field needs to be differentiated. The local \(\lambda_3\) enclosure must nevertheless be rigorous, including crossings and degeneracies.

The companion Python checker uses exact rational arithmetic to test the finite-dimensional inequality, orthogonal-conjugation invariance, equality cases, sharpness of the factor \(2\), and the Cantelli/support algebra. It is a regression checker, not a proof of the continuum profile identities or a numerical certificate for a candidate profile.

## 6. Limitations and next mathematical step

This result supplies a new conditional upper-bound route for the second strain moment. It does **not** show that \(\mathcal C\) or \(\mathcal E\) is finite with a useful uniform bound for an actual profile, construct a profile, verify the Alpöge–Buckmaster certificate, establish stability, or prove finite-time blow-up.

The next decisive step is to determine whether the actual profile certificate or a validated spectral approximation can enclose \(\mathcal C\) and \(\mathcal E\) more efficiently than the Sobolev route can enclose \(\int D_s^{3/2}\). If not, record the exact missing PDE estimate rather than treating this algebraic refinement as closure.

**Classification:** exact pointwise matrix lemma; conditional profile-level moment bound; conditional probability consequence. No new Navier–Stokes existence or blow-up theorem.
