# Theorem 1.1 gives critical gradient-norm accumulation with bounded remainder

**Date:** 2026-12-05
**Status:** rigorous corollary of the paper's Theorem 1.1, conditional on its DSS profile and construction. This is not an independent verification of the certificate.

## 1. Inputs from the whole-space theorem

Alpöge–Buckmaster, Theorem 1.1, gives a smooth whole-space solution (u) up to (t=1), with self-similar representation

[
u(t,x)=(1-t)^{-1/2}U(s,y),\qquad
s=-\log(1-t),\qquad y=x/\sqrt{1-t}.
]

For a backward DSS profile (W) of period (S>0), the theorem supplies constants A>0 and 0<kappa<1/4 such that

[
\|\nabla_y(U(s)-W(s))\|_{L^2_y}
\leq A e^{-\kappa s}.
]

The paper's Lemma 4.2 also states that the profile gradient norm is bounded above and below uniformly in similarity time: there are (0<c_*\leq K<\infty) with

[
c_*\leq \|\nabla W(s)\|_{L^2_y}\leq K.
]

Relative periodicity by a spatial isometry makes (s\mapsto\|\nabla W(s)\|_2) periodic with period (S).

## 2. Critical observable and positive period mass

For a first derivative in three dimensions, the scaling-critical relation is

[
\frac{2}{q}+\frac{3}{m}=2.
]

The pair (q=4,m=2) satisfies it. Define

[
f(s)=\|\nabla U(s)\|_2^4,
\qquad
g(s)=\|\nabla W(s)\|_2^4,
\qquad
M=\int_0^S g(s)\,ds.
]

The uniform profile bounds imply

[
0<S c_*^4\leq M\leq S K^4<\infty.
]

Thus (g) has a strictly positive, finite period mass in exactly the critical observable controlled by the theorem's global \(\dot H^1\) convergence.

## 3. Explicit integrable observable defect

The reverse triangle inequality gives

[
\left|\|\nabla U(s)\|_2-\|\nabla W(s)\|_2\right|
\leq A e^{-\kappa s}.
]

Both norms are at most (K+A e^{-\kappa s}). Applying the power inequality for (r\mapsto r^4),

[
|f(s)-g(s)|
\leq 4(K+A e^{-\kappa s})^3 A e^{-\kappa s}.
]

This defect is integrable on every tail. In fact, for any (s_0\geq0),

[
\begin{aligned}
\int_{s_0}^{\infty}|f(s)-g(s)|\,ds
&\leq4A\int_{s_0}^{\infty}
(K+A e^{-\kappa s})^3e^{-\kappa s}\,ds\\
&=\frac{(K+A e^{-\kappa s_0})^4-K^4}{\kappa}
=:R(s_0).
\end{aligned}
]

The last identity follows by the substitution (z=Ae^{-\kappa s}).

For every integer (N\geq1), periodicity now yields the explicit estimate

[
\boxed{
\left|
\int_{s_0}^{s_0+NS}\|\nabla U(s)\|_2^4\,ds
-NM
\right|
\leq R(s_0).
}
]

In particular,

[
\int_{s_0}^{s_0+NS}\|\nabla U(s)\|_2^4\,ds
=NM+O(1).
]

On each period block, the pointwise estimate gives E_n<=S^(1/4) A exp(-kappa(s_0+nS)), so the blockwise L^4_s L^2_y errors are summable. This is stronger than the (NM+o(N)) conclusion of the blockwise convergence lemma: here the paper's exponential \(\dot H^1\) convergence gives a uniform, explicit remainder.

## 4. Return to physical time

Write \(\tau=1-t=e^{-s}\). Then

[
\nabla_xu(t,x)=\tau^{-1}\nabla_yU(s,y),
\qquad dx=\tau^{3/2}dy,
\qquad dt=\tau\,ds.
]

Consequently,

[
\|\nabla_xu(t)\|_2^2
=\tau^{-1/2}\|\nabla_yU(s)\|_2^2,
\]

and therefore

[
\boxed{
\|\nabla_xu(t)\|_2^4\,dt
=\|\nabla_yU(s)\|_2^4\,ds.
}
]

The critical physical mixed norm thus diverges:

[
\int_0^1\|\nabla_xu(t)\|_{L^2_x}^4\,dt
=
\int_0^{\infty}\|\nabla_yU(s)\|_{L^2_y}^4\,ds
=\infty.
]

More precisely, its similarity-time accumulation over (N) profile periods is (NM+O(1)), with the explicit remainder above.

## 5. What this closes, and what it does not

This calculation closes the solution-to-profile convergence bridge for one critical observable: the paper's global \(\dot H^1\) estimate is stronger than the blockwise (L^4_sL^2_y) convergence required by the previous accumulation theorem.

It does **not** establish convergence in the other critical spaces (L^8_sL^4_y) for velocity or (L^2_sL^3_y) for the gradient. Those would require additional estimates.

It also does not independently verify that the paper's numerical certificate satisfies the stated inequalities. The manuscript says the certificate is not included and that its interval-arithmetic verification is outside Lean. The result here is a rigorous consequence of Theorem 1.1, not an independent proof of the theorem's hypotheses.

**Classification:** explicit conditional corollary; global \(\dot H^1\) profile convergence implies an (NM+O(1)) accumulation law for the scaling-critical (L^4_tL^2_x) gradient norm.
