# Positive DSS energy trace forces a positive measure of infinite-energy phases

**Date:** 2026-12-06  
**Classification:** Conditional obstruction for exact backward DSS profiles; not a global-regularity theorem.

## 1. Hypotheses and notation

Let (W(s,y)) be a measurable backward discretely self-similar profile with period (P>0) in (s), allowing periodicity up to an orthogonal spatial action. Assume the uniform Type-I envelope
[
|W(s,y)|\leq \frac{C_0}{1+|y|}
\quad\text{for a.e. }(s,y)\in[0,P]\times\mathbb R^3,
\tag{1}
]
where (0<C_0<\infty).

Define
[
G_R(s)=\frac1R\int_{B_R}|W(s,y)|^2\,dy,
\qquad
A(R)=\int_0^P\int_{B_R}|W(s,y)|^2\,dy\,ds.
]
Assume the averaged trace limit exists:
[
\lim_{R\to\infty}\frac{A(R)}R=L>0.
\tag{2}
]
No PDE assertion is needed for the measure estimate below; the PDE enters only when establishing (2) and any separate zero-trace rigidity result.

## 2. Uniform domination

By (1),
[
0\leq G_R(s)
\leq\frac{4\pi C_0^2}{R}
\int_0^R\frac{r^2}{(1+r)^2}\,dr
\leq 4\pi C_0^2.
\tag{3}
]
Let
[
E=\left\{s\in[0,P]:
\int_{\mathbb R^3}|W(s,y)|^2\,dy=\infty\right\}.
]
For every (s\notin E), monotone convergence gives
[
G_R(s)\longrightarrow0.
]
Since the functions (G_R\mathbf1_{E^c}) are bounded by the integrable constant (4\pi C_0^2) on the finite interval, dominated convergence yields
[
\int_{E^c}G_R(s)\,ds\longrightarrow0.
\tag{4}
]

On (E), (3) gives
[
\int_EG_R(s)\,ds\leq4\pi C_0^2|E|.
\tag{5}
]
But
[
\int_0^P G_R(s)\,ds=\frac{A(R)}R\longrightarrow L.
]
Combining (4) and (5) and taking the limit proves
[
\boxed{|E|\geq\frac{L}{4\pi C_0^2}>0.}
\tag{6}
]

Thus a positive averaged (1/R)-normalized energy trace forces a positive-measure set of similarity phases with infinite spatial (L^2) energy.

## 3. Consequence for an exact physical DSS solution

For the backward DSS ansatz
[
u(t,x)=\tau^{-1/2}
W\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right),
\qquad \tau=T-t>0,
\]
the change of variables (x=\sqrt\tau y) gives
[
\|u(t)\|_2^2
=\tau^{1/2}
\left\|W\left(\log\frac{T}{\tau},\cdot\right)\right\|_2^2.
\tag{7}
]
If (u(t)\in L^2(\mathbb R^3)) for every (t<T), then the profile must have finite (L^2) norm at every similarity phase visited by the ansatz. As (t\uparrow T), the phase (log(T/\tau)) traverses every residue class modulo (P) infinitely often. Exact DSS therefore requires (E=\varnothing), contradicting (6).

Hence an exact global DSS profile satisfying (1)--(2) cannot itself generate a finite-energy physical solution on the whole interval (t<T).

## 4. Scope and research consequence

This excludes a particular shortcut: taking a nontrivial globally exact Type-I DSS profile with positive energy trace and declaring it to be the finite-energy blow-up solution.

It does not exclude:
- a locally DSS singular core with a non-DSS outer region;
- a finite-energy truncation whose cutoff error is controlled uniformly up to (T);
- asymptotically DSS solutions;
- non-DSS blow-up mechanisms.

The next constructive question is therefore a core-to-tail stability/gluing theorem. A cutoff argument must control the evolving commutator, pressure, and nonlinear flux uniformly as (t\uparrow T); one-time smallness is not enough.

The estimate (6) is an elementary measure-theoretic consequence of (1)--(2). Any use of (2) must separately cite and verify the PDE hypotheses that establish the trace limit.
