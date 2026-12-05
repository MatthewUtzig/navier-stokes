# Blockwise L^a DSS profile convergence gives sublinear critical-norm defect

**Date:** 2026-12-05
**Status:** conditional measure-theoretic lemma; it weakens the convergence-rate hypothesis needed for critical-norm divergence. It is not a Navier–Stokes profile-existence or blow-up theorem.

## 1. Theorem

Let (X) be a normed space, (a\geq1), (P>0), and (s_0\in\mathbb R). Let (V,W:[s_0,\infty)\to X) be strongly measurable, and suppose

[
\|V(s)\|_X\leq K
\quad\text{for almost every }s,
\qquad K\geq0.
]

For each period block (I_n=[s_0+nP,s_0+(n+1)P]), define the profile defect

[
E_n=
\left(\int_{I_n}\|W(s)-V(s)\|_X^a\,ds\right)^{1/a}.
]

Assume every (E_n) is finite and (E_n\to0). Set

[
f(s)=\|W(s)\|_X^a,
\qquad
g(s)=\|V(s)\|_X^a.
]

Suppose (g\) is nonnegative, (P\)-periodic, and integrable over one period, with

[
M:=\int_0^P g(s)\,ds>0.
]

Then (f\) is locally integrable and

[
\boxed{
\int_{s_0}^{s_0+NP}f(s)\,ds=NM+o(N)
}
\qquad(N\to\infty).
]

In particular, the terminal similarity-time integral diverges, and its average per period converges to (M). The profile defect need only tend to zero in (L^a) on successive period blocks; it need not be uniformly small pointwise or globally integrable in similarity time.

## 2. Proof

Write (e(s)=\|W(s)-V(s)\|_X). The reverse triangle inequality and the mean-value theorem give

[
|f(s)-g(s)|
\leq a(K+e(s))^{a-1}e(s).
]

By Hölder on (I_n), followed by Minkowski,

[
\begin{aligned}
d_n
&:=\int_{I_n}|f-g|\,ds\\
&\leq a\|K+e\|_{L^a(I_n)}^{a-1}
       \|e\|_{L^a(I_n)}\\
&\leq a\bigl(KP^{1/a}+E_n\bigr)^{a-1}E_n.
\end{aligned}
]

For (a=1), the Hölder step has its usual direct (L^1) interpretation. Since (E_n\to0), we have (d_n\to0). Also (\|W\|_X\leq K+e), so (f\) is integrable on each finite union of period blocks.

Periodicity gives \(\int_{I_n}g=M\) for every (n\), regardless of the phase of (s_0). Thus

[
\left|\int_{s_0}^{s_0+NP}f(s)\,ds-NM\right|
\leq\sum_{n=0}^{N-1}d_n=o(N),
]

by the Cesàro consequence of (d_n\to0). Since (M>0), the integral diverges. This proves the theorem.

## 3. Quantitative rates

If the blockwise defect obeys

[
E_n\leq C(1+n)^{-\beta},
\qquad C\geq0,\quad\beta>0,
]

then

[
d_n\leq
a(KP^{1/a}+C)^{a-1}C(1+n)^{-\beta}.
]

Summing and using integral comparison gives:

| Blockwise profile-error rate | Cumulative observable error |
|---|---|
| \(\beta>1\) | \(O(1)\) |
| \(\beta=1\) | \(O(\log N)\) |
| \(0<\beta<1\) | \(O(N^{1-\beta})\) |

Every positive algebraic decay rate therefore preserves

[
\int_{s_0}^{s_0+NP}f=NM+o(N).
]

The stronger \(NM+O(1)\) conclusion follows when the period defects are summable; \(\beta>1\) is a sufficient rate, not a necessary one.

## 4. Why blockwise convergence is weaker than uniform convergence

The theorem allows large temporal spikes on sets of small measure. For example, take (P=1), (a=2), (V\equiv1), and on block (I_n=[n,n+1]) let the scalar defect (e_n) equal (n^2) on a set of measure (n^{-6}) and vanish elsewhere. Then

[
\|e_n\|_{L^2(I_n)}
=n^2(n^{-6})^{1/2}=n^{-1}\longrightarrow0,
]

while \(\|e_n\|_{L^\infty(I_n)}=n^2\to\infty\). The periodic reference observable is (g\equiv1), with (M=1). Thus the theorem applies even though no uniform-tail pointwise convergence holds.

Uniform-tail convergence is a sufficient special case: if \(\operatorname*{ess,sup}_{s\geq S}e(s)\to0\), then \(E_n\to0\). The blockwise (L^a) hypothesis is strictly more permissive.

## 5. Relation to the integrable-defect theorem

The earlier integrable-observable-defect result proves \(NM+O(1)\) when \(f-g\in L^1([s_0,\infty))\). The present result separates two conclusions:

1. Vanishing blockwise (L^a) profile error is enough for linear divergence with asymptotic mean (M/P).
2. Summability of the observable block defects is needed for a uniformly bounded cumulative remainder.

For example, block errors of size (1/(n+1)) are not summable, but their cumulative sum is (O(\log N)=o(N)). A positive periodic mass still forces divergence.

The positive period mass is essential. If (M=0), this argument supplies no divergence conclusion.

## 6. Navier–Stokes interpretation

For the three-dimensional similarity representation

[
u(t,x)=(T-t)^{-1/2}
W\!\left(-\log(T-t),\frac{x}{\sqrt{T-t}}\right),
]

the physical critical mixed-norm line for a derivative of order (k) is

[
\frac{2}{q}+\frac{3}{m}=k+1.
]

On that line, the terminal physical mixed-norm integral is the unweighted similarity-time integral

[
\int^{T}\|D_x^k u(t)\|_m^q\,dt
=
\int_{s_0}^{\infty}\|D_y^k W(s)\|_m^q\,ds.
]

Therefore, for finite q>=1 and 1<=m<=infinity, if (D_y^kW) converges blockwise in (L^q_sL^m_y) to a periodic reference profile whose L^m norm is uniformly bounded in similarity time and whose critical-observable period mass is positive, the physical critical mixed norm diverges with asymptotic linear accumulation. Relative periodicity is admissible when its spatial isometry preserves the relevant (L^m) norm.

This is a conditional obstruction to finite critical-norm claims for such a candidate. It does not prove that the PDE supplies this convergence, construct a profile, establish nonlinear stability, or produce smooth initial data that blow up.

## 7. Exact hypotheses and limitations

- Convergence is required in the exact derivative norm appearing in the critical observable.
- The error must tend to zero in (L^a) on successive full similarity-period blocks; weak convergence alone does not suffice.
- The periodic reference must have finite, strictly positive period mass.
- The exponent (a\geq1) is used in the power-observable Hölder estimate.
- The conclusion is an asymptotic average, not a pointwise lower bound on the profile norm.
- The result is independent of the Navier–Stokes PDE until a PDE argument establishes its hypotheses.

**Classification:** rigorous conditional accumulation lemma; blockwise strong convergence suffices for critical-norm divergence even with nonuniform temporal spikes and nonsummable global profile error.
