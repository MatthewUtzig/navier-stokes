# DSS spectral alignment: cap-free strain second-moment enclosure

**Date:** 2026-12-05
**Status:** exact algebraic lemma and exact-rational regression; conditional profile diagnostic only.
**Target:** smooth, decaying, period-\(P\) backward discretely self-similar profiles for unforced 3D Navier–Stokes.

This note adds a certificate-oriented upper bound for the enstrophy-weighted second moment of the largest strain eigenvalue. It does not construct a profile, verify the unavailable numerical certificate, or prove blowup.

## 1. Definitions

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,
\]
where \(W\) is divergence-free. At each point let
\[
\lambda_1\geq\lambda_2\geq\lambda_3,\qquad
\lambda_1+\lambda_2+\lambda_3=0
\]
be the eigenvalues of the symmetric strain \(S\). Define the nonnegative alignment defect
\[
\delta=\lambda_1|\Omega|^2-\Omega\cdot S\Omega\geq0.
\]

All space-time integrals below are over \([0,P]\times\mathbb R^3\), and require enough smoothness and spatial decay for the displayed quantities and integrations to be finite. Put
\[
\mathcal B=\iint|\Omega|^2,\quad
I=\iint\lambda_1^2|\Omega|^2,\quad
\mathcal C=\iint|S\Omega|^2,
\]
and
\[
\mathcal D=\iint\delta,\qquad
\mathcal E=\iint_{\{|\Omega|>0\}}\frac{\delta^2}{|\Omega|^2}.
\]
The integrand defining \(\mathcal E\) is set to zero where \(\Omega=0\); there \(\delta=0\) as well. The desired weighted second moment is \(Q=I/\mathcal B\), when \(\mathcal B>0\).

## 2. Pointwise spectral-alignment lemma

For every symmetric trace-free \(3\times3\) matrix \(S\) and every \(\Omega\in\mathbb R^3\),
\[
\boxed{\lambda_1^2|\Omega|^2
\leq |S\Omega|^2+(-\lambda_3)\delta
\leq |S\Omega|^2+2\lambda_1\delta.}
\]

**Proof.** Work in an orthonormal eigenbasis of \(S\), writing the coordinates of \(\Omega\) as \((\omega_1,\omega_2,\omega_3)\). Then
\[
\delta=(\lambda_1-\lambda_2)\omega_2^2
      +(\lambda_1-\lambda_3)\omega_3^2
\]
and
\[
\lambda_1^2|\Omega|^2-|S\Omega|^2
=(\lambda_1-\lambda_2)(\lambda_1+\lambda_2)\omega_2^2
+(\lambda_1-\lambda_3)(\lambda_1+\lambda_3)\omega_3^2.
\]
Trace-freeness gives \(\lambda_1+\lambda_2=-\lambda_3\) and
\(\lambda_1+\lambda_3=-\lambda_2\leq-\lambda_3\). The first inequality follows term by term. Also
\(-\lambda_3=\lambda_1+\lambda_2\leq2\lambda_1\), proving the second.

The local coefficient is sharp. For
\[
S=\operatorname{diag}(1,1-\varepsilon,-2+\varepsilon),
\qquad \Omega=e_2,\qquad 0<\varepsilon<1,
\]
the first inequality is equality and \(-\lambda_3=2-\varepsilon\). Thus the universal factor \(2\) in the second inequality is approached as \(\varepsilon\downarrow0\).

## 3. Two enclosures for the profile second moment

Integrating the local-coefficient inequality gives the cap-free certificate target
\[
I\leq \mathcal C+\mathcal D_-,
\qquad
\mathcal D_-:=\iint(-\lambda_3)\delta.
\]
If a profile certificate can enclose \(\mathcal D_-\) directly, this is the most direct version.

If instead a global strain cap \(\lambda_1\leq M\) is independently available, then
\[
\boxed{Q\leq\frac{\mathcal C+2M\mathcal D}{\mathcal B}.}
\]
This cap-dependent route may be unusable when the cap is itself the unknown.

There is also a cap-free bound using only \(\mathcal C\) and \(\mathcal E\). Since
\[
I\leq\mathcal C+2\iint\lambda_1\delta
\leq\mathcal C+2\sqrt{I\mathcal E}
\]
by Cauchy–Schwarz, setting \(x=\sqrt I\) and solving the quadratic inequality
\(x^2-2\sqrt{\mathcal E}\,x-\mathcal C\leq0\) yields
\[
\boxed{
I\leq\bigl(\sqrt{\mathcal C+\mathcal E}
             +\sqrt{\mathcal E}\bigr)^2,
\qquad
Q\leq
\frac{\bigl(\sqrt{\mathcal C+\mathcal E}
             +\sqrt{\mathcal E}\bigr)^2}{\mathcal B}.
}
\]
This requires \(\mathcal E<\infty\), which is a separate certificate obligation; it is not implied by the averaged enstrophy identity alone.

When a cap \(M\) is available, the pointwise bound
\[
\delta\leq(\lambda_1-\lambda_3)|\Omega|^2
\leq3M|\Omega|^2
\]
implies \(\mathcal E\leq3M\mathcal D\). This is a consistency bound, not a claim that the cap-free expression is always sharper. The direct \(\mathcal D_-\) enclosure, the cap enclosure, and the cap-free \((\mathcal C,\mathcal E)\) enclosure are alternatives; compare only independently certified upper bounds.

For divergence-free \(W\), the antisymmetric part of \(\nabla W\) annihilates \(\Omega\), so
\[
(\Omega\cdot\nabla)W=S\Omega.
\]
Thus \(\mathcal C\) is the period-integrated squared vorticity-stretching vector. It is a quartic first-derivative observable. \(\mathcal E\) is a normalized squared alignment-defect observable and needs its own near-\(\Omega=0\) treatment and spatial-tail enclosure.

## 4. Alignment-improved first moment

The period-averaged profile enstrophy identity is
\[
\iint\Omega\cdot S\Omega
=\nu\mathcal A+\frac14\mathcal B,\qquad
\mathcal A:=\iint|\nabla\Omega|^2.
\]
Combining this with the definition of \(\mathcal D\), the enstrophy-weighted mean of \(\lambda_1\) is
\[
\boxed{
\kappa_{\rm al}:=
\frac{\iint\lambda_1|\Omega|^2}{\mathcal B}
=\frac{\nu\mathcal A+\mathcal B/4+\mathcal D}{\mathcal B}.
}
\]
The alignment defect improves the mean over the weaker value
\(1/4+\nu\mathcal A/\mathcal B\). It does not by itself provide an upper bound for the second moment.

Combining Jensen's lower bound \(I\geq(\iint\lambda_1|\Omega|^2)^2/\mathcal B\) with the cap-free upper bound in Section 3 gives the following **necessary profile compatibility condition**:
\[
\boxed{
\frac{(\nu\mathcal A+\mathcal B/4+\mathcal D)^2}{\mathcal B}
\leq
\bigl(\sqrt{\mathcal C+\mathcal E}+\sqrt{\mathcal E}\bigr)^2.
}
\]
Equivalently,
\[
\nu\mathcal A+\mathcal B/4+\mathcal D
\leq
\sqrt{\mathcal B}\,
\bigl(\sqrt{\mathcal C+\mathcal E}+\sqrt{\mathcal E}\bigr).
\]
This couples the averaged enstrophy dissipation and alignment defect to the stretching and normalized-defect observables without assuming a uniform strain cap. It is a certificate filter: a validated profile enclosure violating this inequality would rule out that proposed profile or one of its hypotheses. Satisfying it is only necessary, not sufficient.

## 5. The moment-only superlevel bound is optimal

Let \(X\) be any random variable supported in \([0,M]\), with
\[
\mathbb E X=\kappa,\qquad
\mathbb E X^2\leq Q,\qquad
0\leq c<\kappa\leq M.
\]
For \(p=\mathbb P(X>c)\), the sharp universal conclusion from these scalar constraints is
\[
\boxed{
p\geq
\max\left\{
\frac{\kappa-c}{M-c},
\frac{(\kappa-c)^2}{Q-2c\kappa+c^2}
\right\}.
}
\]
The first term follows from \(X\leq c+(M-c)\mathbf1_{\{X>c\}}\). For the second, use
\(\mathbb E(X-c)_+\geq\kappa-c\), then Cauchy–Schwarz and
\(\mathbb E(X-c)_+^2\leq\mathbb E(X-c)^2=Q-2c\kappa+c^2\).

This bound is jointly optimal. Define
\[
Q_M=c^2+(\kappa-c)(M+c)=M\kappa+c(\kappa-M).
\]
If \(Q\geq Q_M\), the two-point law at \(c,M\), with mass
\((\kappa-c)/(M-c)\) at \(M\), has mean \(\kappa\), second moment
\(Q_M\leq Q\), and attains the first term. If
\(\kappa^2\leq Q\leq Q_M\), put
\[
b=c+\frac{Q-2c\kappa+c^2}{\kappa-c}\in[\kappa,M].
\]
The two-point law at \(c,b\), with mass \((\kappa-c)/(b-c)\) at \(b\), has mean \(\kappa\), second moment \(Q\), and attains the second term. Hence no stronger universal superlevel estimate follows from \((M,\kappa,Q)\) alone. A stronger estimate must use additional PDE/profile information, such as a higher moment, localization, or a spectral constraint.

The second-moment term strictly improves the support-cap term precisely when
\[
Q<\kappa(M+c)-Mc.
\]
The cap-free enclosure in Section 3 can supply \(Q\), but this superlevel statement still requires an independently justified finite cap \(M\).

## 6. Certificate plan and limitations

For an actual discretely self-similar profile, a validated computation should enclose, over the full similarity period and all of space:
- \(\mathcal B\), \(\mathcal A\), and \(\mathcal D\);
- either \(\mathcal D_-\), or \(\mathcal C\) and \(\mathcal E\);
- the exterior spatial tails and the near-zero-vorticity contribution to \(\mathcal E\);
- any global cap \(M\) used by a superlevel estimate.

Compare the direct local-coefficient, cap-dependent, cap-free, and existing Sobolev second-moment upper bounds, retaining the smallest rigorously certified one. Then combine it with \(\kappa_{\rm al}\) and the optimal moment-only superlevel bound, if a valid \(M\) is available.

The paper repository currently does not contain the announced numerical certificate or its external interval-arithmetic verifier. Consequently none of \(\mathcal B,\mathcal C,\mathcal D,\mathcal E\), the full spatial tails, or the required profile hypotheses has been certified here. The result is an algebraic necessary-condition and certificate-design improvement only. It is not a candidate profile, a stability theorem, or an unforced Navier–Stokes blow-up proof.

## 7. Reproduction

Run:

~~~bash
PYTHONDONTWRITEBYTECODE=1 python3 -B research/check_dss_spectral_alignment_capfree.py
~~~

The checker uses only the Python standard library and exact rational arithmetic. It tests ordered trace-free eigenvalue triples, rational vorticity directions, a rational orthogonal conjugation, the sharp equality family, the cap-free quadratic reduction, and the extremizing two-point laws for the superlevel estimate.
