# Period-averaged Laplacian closure for the shifted strain-excess estimate

**Status:** analytic interpolation lemma with an exact-rational exponent/threshold check  
**Related results:** PR #232 (shifted strain-excess envelope), PR #251 (unique optimal cutoff with uniform-in-time second-derivative bounds)  
**Scope:** a complementary necessary profile estimate; not a blow-up construction.

## 1. Motivation

The uniform-in-log-time estimate in PR #232 uses
\[
Y_*=\sup_s\|\Delta W(s)\|_2.
\]
A certificate may more naturally provide the period average
\[
D^2=\overline{\|\Delta W(s)\|_2^2},
\qquad
\overline{g}:=\frac1S\int_0^Sg(s)\,ds,
\]
rather than a sharp supremum over every time slice. This note trades the uniform \(Y_*\) bound for \(D\), at the cost of restricting the exponent to \(1<q<4/3\) and obtaining a conditional strictness criterion.

Assume \(W\) is smooth, \(S\)-periodic up to the DSS orthogonal rotation, and has the spatial decay needed for the Sobolev inequalities and integrations in PR #232. Put
\[
X_*=\sup_s\|\nabla W(s)\|_2,\qquad
D=\left(\overline{\|\Delta W(s)\|_2^2}\right)^{1/2}.
\]
Let \(C_S\) be a valid scalar \(\dot H^1(\mathbb R^3)\to L^6(\mathbb R^3)\) Sobolev constant. Kato's inequality and Plancherel give
\[
\|\nabla W(s)\|_6\leq C_S\|\nabla^2W(s)\|_2
=C_S\|\Delta W(s)\|_2.
\]

## 2. Two mixed space-time Sobolev bounds

Write \(f(s,y)=|\nabla W(s,y)|\) and
\[
I_r=\overline{\int_{\mathbb R^3}|\nabla W(s,y)|^r\,dy}.
\]

For \(1<q\leq4/3\), spatial interpolation between \(L^2\) and \(L^6\) gives, at each \(s\),
\[
\|f(s)\|_{q+2}^{q+2}
\leq
\|f(s)\|_2^{(4-q)/2}\|f(s)\|_6^{3q/2}.
\]
Therefore
\[
I_{q+2}
\leq C_S^{3q/2}X_*^{(4-q)/2}
\overline{\|\Delta W(s)\|_2^{3q/2}}.
\]
Since \(3q/2\leq2\), Jensen's inequality for the normalized period average yields
\[
\boxed{
I_{q+2}\leq
C_S^{3q/2}X_*^{(4-q)/2}D^{3q/2}.
}
\tag{2.1}
\]

A second interpolation, with exponent \(10/3\), gives
\[
\|f(s)\|_{10/3}^{10/3}
\leq\|f(s)\|_2^{4/3}\|f(s)\|_6^2.
\]
Averaging in \(s\) gives
\[
\boxed{
I_{10/3}\leq C_S^2X_*^{4/3}D^2.
}
\tag{2.2}
\]

Neither estimate uses \(\sup_s\|\Delta W(s)\|_2\).

## 3. Period-averaged amplitude-tail closure

Let \(Q=|\nabla W|_F^2\), \(Z=(\lambda_1(S)-c)_+\), \(c=1/4\), and let \(\alpha_q\) and \(C_{\rm mat}(q)\) be the shifted pointwise matrix envelope and its zero-shift value from PR #232. The pointwise estimate is
\[
Z^q|\Omega|^2\leq
\alpha_q(c/\sqrt Q)\,Q^{(q+2)/2}.
\]

Split at \(Q=R^2\). On \(Q\leq R^2\), monotonicity of \(\alpha_q\) gives the coefficient \(\alpha_q(c/R)\). On \(Q>R^2\), for \(1<q<4/3\),
\[
Q^{(q+2)/2}
\leq R^{-(4/3-q)}Q^{5/3}.
\]
Combining these bounds with (2.1) and (2.2) proves
\[
\boxed{
L_q\leq
\alpha_q(c/R)\,A_q+
C_{\rm mat}(q)R^{-(4/3-q)}B_q,
\qquad 1<q<4/3,\ R>0,
}
\]
where
\[
A_q=C_S^{3q/2}X_*^{(4-q)/2}D^{3q/2},
\qquad
B_q=C_S^2X_*^{4/3}D^2.
\]

This is complementary to the \(Y_*\)-based closure: the low-amplitude moment is no larger when \(D\leq Y_*\), but the tail uses a different exponent and a different coefficient. No unconditional improvement over the uniform-in-time bound is asserted.

## 4. An explicit sufficient condition for strict improvement

Let
\[
u_0=a\sqrt{\frac q{q+2}},\qquad a=\sqrt{2/3},
\qquad R_0=\frac{qc}{u_0}.
\]
The envelope estimate from PR #232 gives
\[
\alpha_q(\theta)\leq C_{\rm mat}(q)
\exp\left(-\frac{q\theta}{u_0}\right).
\]
At \(R=R_0\), \(q(c/R_0)/u_0=1\), so
\[
\alpha_q(c/R_0)\leq C_{\rm mat}(q)e^{-1}
<\frac38 C_{\rm mat}(q),
\]
where \(e>8/3\) follows from the first four terms of its positive series. Consequently, if
\[
\boxed{
\frac{B_q}{A_q}
<
\frac58 R_0^{\,4/3-q},
}
\tag{4.1}
\]
then the period-averaged closure at \(R_0\) is strictly smaller than the unshifted bound \(C_{\rm mat}(q)A_q\).

The condition is explicit and can be checked from a certificate's period-averaged \(\Delta W\) data. It is sufficient, not necessary.

## 5. Rational example \(q=6/5\)

For \(q=6/5\),
\[
u_0^2=\frac23\frac{6/5}{16/5}=\frac14,
\qquad
R_0=\frac35,
\qquad
4/3-q=\frac2{15}.
\]
The coefficients become
\[
A_{6/5}=C_S^{9/5}X_*^{7/5}D^{9/5},
\qquad
B_{6/5}=C_S^2X_*^{4/3}D^2,
\]
and hence
\[
\frac{B_{6/5}}{A_{6/5}}
=C_S^{1/5}X_*^{-1/15}D^{1/5}.
\]
Condition (4.1) is equivalent to
\[
\boxed{
\frac{D^3}{X_*}
<
\frac{9\cdot5^{13}}{8^{15}C_S^3}.
}
\]
For the sharp scalar Sobolev constant
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
the right-hand side is approximately \(4.00336\times10^{-3}\). The accompanying exact-rational checker verifies the exponent arithmetic and threshold simplification; it does not assert that an actual profile satisfies this condition.

## 6. Research interpretation

1. The estimate replaces a time-uniform second-derivative bound by the period-averaged quantity \(D\).
2. It is available only for \(1<q<4/3\), because the tail is controlled by the mixed \(L^{10/3}_{s,y}\) bound.
3. Unlike PR #251, the tail exponent \(4/3-q\) is less than one, so strict improvement is conditional on (4.1).
4. A validated candidate profile can be checked directly for \(X_*\), \(D\), and (4.1), using interval bounds over the full log-period and certified spatial tails.
5. This is a necessary-condition refinement only. It neither constructs a DSS profile nor proves unforced Navier–Stokes blow-up.
