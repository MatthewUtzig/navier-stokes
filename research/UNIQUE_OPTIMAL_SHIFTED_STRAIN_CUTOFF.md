# Unique optimal cutoff for the shifted strain-excess closure

**Status:** exact calculus lemma plus an exact algebraic \(q=2\) check  
**Parent result:** PR #232, *cap-free shifted all-q strain closure*  
**Scope:** sharpens the cutoff optimization; it does not construct a profile or prove blow-up.

## 1. Setup

Write
\[
a=\sqrt{2/3},\qquad c=1/4.
\]
For \(q>1\) and \(0\leq\theta<a\), let
\[
u_q(\theta)=
\frac{\sqrt{\theta^2+q(q+2)a^2}-(q+1)\theta}{q+2},
\]
and define the exact pointwise matrix envelope
\[
\alpha_q(\theta)
=2u_q(\theta)^q
\left(1-\frac{(u_q(\theta)+\theta)^2}{a^2}\right).
\]
Set \(\alpha_q(\theta)=0\) for \(\theta\geq a\). Its zero-shift value is
\[
C_{\rm mat}(q)=\alpha_q(0)
=\frac4{q+2}\left(\frac{2q}{3(q+2)}\right)^{q/2},
\qquad
u_0=u_q(0)=a\sqrt{\frac q{q+2}}.
\]

The cap-free shifted split from PR #232 gives, for \(1<q<4\) and every \(R>0\),
\[
L_q\leq F_q(R)
:=U_q\alpha_q(c/R)
+C_{\rm mat}(q)U_6R^{-(4-q)},
\]
where \(U_q,U_6>0\) are the corresponding fixed Sobolev moment bounds. This note optimizes the right-hand side over the split radius.

## 2. The optimizer is unique when \(1<q<3\)

**Theorem.** For every \(1<q<3\) and every \(U_q,U_6>0\), the function \(F_q:(0,\infty)\to(0,\infty)\) has exactly one global minimizer \(R_q^*\). It is the unique solution of
\[
(R_q^*)^{3-q}
\frac{\alpha_q(c/R_q^*)}{u_q(c/R_q^*)}
=
\frac{(4-q)C_{\rm mat}(q)U_6}{q\,c\,U_q}.
\]
In particular, the optimal split is characterized by a one-dimensional monotone root, not a nonconvex search.

**Proof.** The optimizer \(u=u_q(\theta)\) is the positive root of
\[
(q+2)u^2+2(q+1)\theta u+q\theta^2-qa^2=0.
\]
Implicit differentiation gives
\[
u'(\theta)=-
\frac{(q+1)u+q\theta}{(q+2)u+(q+1)\theta}.
\]
For \(0\leq\theta<a\), this implies
\[
-1<u'(\theta)<0,
\]
because the numerator and denominator are positive and their difference (denominator minus numerator) is \(u+\theta>0\).

By the envelope theorem applied to
\[
2(at-\theta)^q(1-t^2),\qquad
t=(u+\theta)/a,
\]
we have
\[
\frac{d}{d\theta}\log\alpha_q(\theta)=-\frac q{u(\theta)}.
\]
Consequently
\[
\frac{d}{d\theta}\log\frac{\alpha_q(\theta)}{u(\theta)}
=-\frac{q+u'(\theta)}{u(\theta)}<0,
\]
since \(q>1\) and \(u'>-1\). Thus \(\alpha_q(\theta)/u_q(\theta)\) strictly decreases in \(\theta\), and strictly increases as \(R\) increases when \(\theta=c/R\).

Put
\[
H_q(R)=R^{3-q}\frac{\alpha_q(c/R)}{u_q(c/R)}.
\]
For \(1<q<3\), both factors are strictly increasing in \(R\) on \(R>c/a\), so \(H_q\) is strictly increasing. At the left endpoint, \(u_q(c/R)\downarrow0\) and
\[
\frac{\alpha_q(\theta)}{u_q(\theta)}
=2u_q(\theta)^{q-1}
\left(1-\frac{(u_q(\theta)+\theta)^2}{a^2}\right)\longrightarrow0.
\]
Hence \(H_q(R)\to0\) as \(R\downarrow c/a\). At infinity, \(u_q(c/R)\to u_0>0\), \(\alpha_q(c/R)\to C_{\rm mat}(q)>0\), and \(R^{3-q}\to\infty\); therefore \(H_q(R)\to\infty\).

Differentiating \(F_q\) gives
\[
F_q'(R)=R^{-(5-q)}
\left(qc\,U_q H_q(R)
-(4-q)C_{\rm mat}(q)U_6\right).
\]
The bracket is strictly increasing from a negative value to \(+\infty\), so it has exactly one zero. Thus \(F_q\) decreases before that zero and increases afterwards. Also \(F_q(R)\to\infty\) as \(R\downarrow0\), while \(F_q(R)\to C_{\rm mat}(q)U_q\) as \(R\to\infty\). The unique critical point is therefore the unique global minimizer. \(\square\)

## 3. The minimum is strictly below the unshifted bound

For completeness, the previous cap-free argument gives a direct strictness estimate. Since \(u_q(\theta)\leq u_0\),
\[
\alpha_q(\theta)\leq C_{\rm mat}(q)
\exp\left(-\frac{q\theta}{u_0}\right).
\]
If \(R\geq qc/u_0\), then \(x=qc/(u_0R)\in[0,1]\), and \(e^{-x}\leq1-x/2\). Hence
\[
F_q(R)\leq C_{\rm mat}(q)U_q
\left(1-\frac{qc}{2u_0R}\right)
+C_{\rm mat}(q)U_6R^{-(4-q)}.
\]
For \(q<3\), the negative \(R^{-1}\) term dominates the positive \(R^{-(4-q)}\) term for sufficiently large \(R\). Thus
\[
\min_{R>0}F_q(R)<C_{\rm mat}(q)U_q.
\]
The theorem above adds uniqueness and an exact stationarity equation for the best cutoff.

## 4. Exact algebraic example: \(q=2\), \(U_6/U_2=1\)

For \(q=2\), \(c=1/4\), \(C_{\rm mat}(2)=1/3\), and \(U_6=U_2\), the stationarity equation can be eliminated with \(v=R u_2(1/(4R))\). The positive root is
\[
v=\frac{4+\sqrt{22}}6,
\qquad
(R_2^*)^2=\frac{385+82\sqrt{22}}{96}.
\]
Thus
\[
R_2^*\approx2.83139779287825.
\]
Substitution gives the exact optimized bound
\[
\frac{F_2(R_2^*)}{U_2}
=\frac{608-128\sqrt{22}}{27}
\approx0.28247343491115,
\]
instead of the unshifted coefficient \(1/3\). The exact gap is
\[
\frac{128\sqrt{22}-599}{27}>0,
\]
where positivity follows from
\[
22\cdot128^2-599^2=1647>0.
\]
For comparison, the rational trial cutoff \(R=3\) gives a slightly weaker bound. The accompanying checker verifies the algebraic stationary point, objective value and strict gap entirely in \(\mathbb Q(\sqrt{22})\).

## 5. Interpretation and limits

- The unique-cutoff theorem is an optimization improvement to the necessary profile inequality in PR #232.
- It introduces no new pointwise \(L^\infty\) bound on \(\nabla W\).
- The \(q=2\) example normalizes \(U_6/U_2=1\); it is not a measured ratio for the Alpöge–Buckmaster candidate.
- The result does not construct a DSS profile, verify the missing numerical certificate, or prove Navier–Stokes blow-up.
- A profile certificate could use the monotone stationarity equation to choose the sharpest amplitude-tail split with interval arithmetic, avoiding a blind search over \(R\).
