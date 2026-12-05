# Time-averaged all-q Sobolev closure and optimality of the second moment

**Date:** 2026-12-05  
**Status:** conditional necessary profile estimate; exact algebraic optimization.  
**Scope:** sharpens the direct Sobolev closure in PR #191. It is not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Profile identities and notation

Let \(W(s,y)\) be a smooth, divergence-free, backward-similarity profile on
\(\mathbb R^3\), periodic in similarity time (or relative-periodic under an
orthogonal isometry), with sufficient uniform decay and regularity for all
integrations by parts and Sobolev estimates below. Put
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
K=\tfrac12(\nabla W-\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,\quad
\lambda=\lambda_{\max}(S).
\]
Since \(S\) is trace-free, \(\lambda\geq0\). Define period averages
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0,\qquad
r=A/B,
\]
and
\[
Y_*=\operatorname*{ess\,sup}_{s}\|\nabla\Omega(s)\|_2
=\operatorname*{ess\,sup}_{s}\|\Delta W(s)\|_2<\infty.
\]
The equality of the two expressions for \(Y_*\) follows from
\(\nabla\cdot W=0\), decay, and Plancherel.

The period-averaged vorticity-enstrophy identity is
\[
\overline{\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy}
=\nu A+\tfrac14 B. \tag{1}
\]
The Rayleigh inequality \(\Omega\cdot S\Omega\leq\lambda|\Omega|^2\)
therefore gives
\[
\overline{\int\lambda|\Omega|^2\,dy}\geq\nu A+\tfrac14B. \tag{2}
\]

## 2. A sharp pointwise matrix envelope for every moment

For a trace-free symmetric \(3\times3\) matrix,
\[
\lambda^2\leq\tfrac23|S|_F^2.
\]
Also \(|\Omega|^2=2|K|_F^2\) and
\(|\nabla W|_F^2=|S|_F^2+|K|_F^2\). For every real \(1\leq q\leq4\),
\[
\boxed{\lambda^q|\Omega|^2
\leq C_q|\nabla W|_F^{q+2},\qquad
C_q=\frac4{q+2}\left(\frac{2q}{3(q+2)}\right)^{q/2}.} \tag{3}
\]
The coefficient is sharp under these pointwise algebraic constraints.

Indeed, writing \(x=|S|_F^2/|K|_F^2\), the ratio of the left side to
\((|S|_F^2+|K|_F^2)^{(q+2)/2}\) is at most
\[
2(2/3)^{q/2}\frac{x^{q/2}}{(1+x)^{(q+2)/2}}.
\]
Its unique maximum occurs at \(x=q/2\), giving (3). Equality in the
trace-free spectral step is possible for eigenvalues proportional to
\((1,-1/2,-1/2)\), with \(\Omega\) aligned with the top eigendirection.

## 3. Spatial Sobolev and time-averaged closure

Let \(X(s)=\|\nabla W(s)\|_2=\|\Omega(s)\|_2\) and
\(Y(s)=\|\nabla\Omega(s)\|_2=\|\Delta W(s)\|_2\). Then
\[
\overline{X^2}=B,\qquad \overline{Y^2}=A,\qquad Y(s)\leq Y_*.
\]
The sharp scalar Sobolev inequality in \(\mathbb R^3\), with
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
and interpolation between \(L^2\) and \(L^6\) imply
\[
\|\nabla W(s)\|_{q+2}^{q+2}
\leq C_S^{3q/2}X(s)^{(4-q)/2}Y(s)^{3q/2}.
\]
For \(1\leq q\leq4\), the exponents satisfy
\[
\frac{4-q}{4}+\frac q4=1.
\]
Hölder in similarity time, followed by \(Y^6\leq Y_*^4Y^2\), gives
\[
\overline{X^{(4-q)/2}Y^{3q/2}}
\leq B^{(4-q)/4}Y_*^q A^{q/4}.
\]
Combining with (3),
\[
\boxed{
\overline{\int\lambda^q|\Omega|^2\,dy}
\leq C_q C_S^{3q/2}
B^{(4-q)/4}Y_*^qA^{q/4}.
} \tag{4}
\]

## 4. Full-drift lower moment and the resulting obstruction

Normalize \(|\Omega|^2\,ds\,dy\) to a probability measure over one period.
Equation (2) says that the mean of \(\lambda\) under this measure is at
least \(1/4+\nu A/B\). Since \(\lambda\geq0\), Jensen gives, for every
\(q\geq1\),
\[
\boxed{
\overline{\int\lambda^q|\Omega|^2\,dy}
\geq B\left(\tfrac14+\nu r\right)^q.
} \tag{5}
\]
Combining (4) and (5), and cancelling \(B\), yields
\[
\boxed{
Y_*^2\geq
\frac{(1/4+\nu r)^2}
{C_q^{2/q}C_S^3\sqrt r},
\qquad 1\leq q\leq4.
} \tag{6}
\]
No global \(L^\infty\) bound on strain or on \(\nabla W\) is used. The
required uniform profile bound is only \(Y_*<\infty\).

## 5. The second moment is optimal within this Sobolev family

The q-dependent coefficient has the exact form
\[
C_q^{2/q}
=\left(\frac4{q+2}\right)^{2/q}\frac{2q}{3(q+2)}.
\]
Differentiation gives
\[
\frac{d}{dq}\log(C_q^{2/q})
=\frac2{q^2}\log\left(\frac{q+2}{4}\right).
\]
It is strictly decreasing on \(1\leq q<2\), stationary at \(q=2\),
and strictly increasing on \(2<q\leq4\). Thus \(q=2\) uniquely minimizes
\(C_q^{2/q}\) on \([1,4]\), and therefore gives the strongest bound in
(6) for every fixed \(r\).

Since \(C_2=1/3\) and \(C_S^3=4/(3\sqrt3\pi^2)\), the optimal member is
\[
Y_*^2\geq
\frac{9\sqrt3\pi^2}{4}
\frac{(1/4+\nu r)^2}{\sqrt r}.
\]
Finally, setting \(x=12\nu r\) and using \(x+3\geq4x^{1/4}\),
\[
\frac{(1/4+\nu r)^2}{\sqrt r}
=\frac{\sqrt{3\nu}}{72}\frac{(x+3)^2}{\sqrt x}
\geq\frac{2\sqrt{3\nu}}9.
\]
Consequently every profile in this class must satisfy the universal
necessary condition
\[
\boxed{Y_*^2\geq\frac{3\pi^2}{2}\sqrt\nu.} \tag{7}
\]

The q-optimality statement is deliberately limited to this family:
sharp trace-free pointwise algebra, \(L^2\)-\(L^6\) interpolation, and
the single uniform \(Y_*\) bound. It does not rule out stronger estimates
using additional PDE structure, weighted spaces, or different observables.

## 6. Relation to the existing research branches

- **PR #191 (direct Sobolev closure):** its bound
  \(Q\leq C_S^3G_*H_*^3/(3B)\) is sharpened at \(q=2\) to
  \(Q\leq C_S^3Y_*^2\sqrt{AB}/(3B)\), where
  \(G_*=\sup_s\|\nabla W(s)\|_2\) and \(H_*=Y_*\).
  This is never worse because \(G_*\geq\sqrt B\) and
  \(Y_*\geq\sqrt A\). It can be strictly better when the time profiles
  are nonconstant.
- **PR #232 (shifted all-q closure):** that result uses
  \((\lambda-1/4)_+\), a cap-free amplitude-tail split, and a different
  Sobolev envelope. The present estimate instead applies Jensen to
  the unshifted \(\lambda\), retaining the full \(1/4\) drift in the
  lower moment and exploiting period-averaged \(A,B\). The two are
  complementary certificate tests; this note does not supersede the
  shifted closure.

## 7. Limitations and claim boundary

This is a necessary inequality for a sufficiently smooth, decaying,
similarity-periodic whole-space profile. A candidate with a certified
upper bound for \(Y_*^2\) below (7) is excluded from this profile class.
Satisfying (6) or (7) does not establish existence of a profile, validate
the missing numerical certificate, prove stability, construct admissible
initial data, or establish finite-time blow-up.

The exact-rational companion checks the algebraic constants, moment
exponents, q-optimality at rational sample orders, time-average comparison,
and scalar minimization. It does not verify the analytic Sobolev theorem or
the hypotheses for the Alpöge–Buckmaster candidate.
