# Alpöge–Buckmaster Theorem 1.1: exact strong-tracking audit

**Date:** 2026-12-06  
**Evidence level:** paper-statement audit; conditional on the existence of the stated profile.  
**Primary source:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, version 20 November 2026, Theorem 1.1, equations (1.2)–(1.7), Lemma 4.2.

## 1. Exact profile and recurrence

The paper defines a smooth nonzero profile \((W,q)\) on \(\mathbb R\times\mathbb R^3\) satisfying

\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \operatorname{div}W=0,
\]

and

\[
W(s+S,y)=R W(s,R^{-1}y),\qquad R\in O(3),
\]

with the whole-space decay bounds

\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_W(1+|y|)^{-2}.
\]

This is a profile on \(\mathbb R^3\), not a field periodic in y on a scaled spatial lattice.

For \(\tau=T-t\), the comparison solution is

\[
u_T^*(t,x)=\tau^{-1/2}W\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right).
\]

The relative-DSS isometry preserves the global gradient norm. Lemma 4.2 gives constants

\[
0<m\le \|\nabla W(s)\|_{L^2(\mathbb R^3)}\le M<\infty
\]

uniformly in s.

## 2. Whole-space strong tracking gives the rate directly

Theorem 1.1 gives, for the constructed smooth-data solution with T=1,

\[
\|\nabla(u(t)-u_1^*(t))\|_{L^2(\mathbb R^3)}
\le C(1-t)^{\kappa-1/4},\qquad \kappa>0.
\]

The scaling is exact:

\[
\|\nabla u_1^*(t)\|_2
=(1-t)^{-1/4}\|\nabla W(s)\|_2.
\]

Let \(\tau=1-t\). The triangle inequality gives

\[
\begin{aligned}
\|\nabla u(t)\|_2
&\ge \tau^{-1/4}\|\nabla W(s)\|_2-C\tau^{\kappa-1/4}\\
&\ge \tau^{-1/4}(m-C\tau^\kappa).
\end{aligned}
\]

Choose \(\tau_0>0\) such that \(C\tau_0^\kappa\le m/2\). Then for \(0<\tau\le\tau_0\),

\[
\|\nabla u(t)\|_2\ge \frac m2\tau^{-1/4}.
\]

The upper bound follows similarly:

\[
\|\nabla u(t)\|_2
\le \tau^{-1/4}(M+C\tau^\kappa)
\le (M+C\tau_0^\kappa)\tau^{-1/4}.
\]

Thus the stated strong-tracking estimate and the uniform nonzero profile-gradient bound imply the two-sided \(\dot H^1\) blow-up rate. This part of the paper's theorem is not merely qualitative convergence.

## 3. Torus local-tracking extraction

For the torus solution, Theorem 1.1 states

\[
\|u_{\rm per}(t)-u_T^*(t)\|_{H^1(B_{1/16})}
\le C\tau^{\kappa-1/4}.
\]

The comparison is local in physical coordinates, but the ball expands in similarity coordinates. The profile's gradient tail is uniformly square-integrable:

\[
\int_{|y|>R}|\nabla W(s,y)|^2dy
\le C\int_R^\infty (1+r)^{-4}r^2dr
\le \frac{C'}R.
\]

Using the uniform lower bound m, choose a fixed R0 large enough that

\[
\inf_s\|\nabla W(s)\|_{L^2(B_{R_0})}\ge m/2.
\]

For sufficiently small \(\tau\), \(R_0\sqrt\tau<1/16\). Scaling and the local error estimate give

\[
\begin{aligned}
\|\nabla u_{\rm per}(t)\|_{L^2(B_{R_0\sqrt\tau})}
&\ge \tau^{-1/4}\|\nabla W(s)\|_{L^2(B_{R_0})}
-C\tau^{\kappa-1/4}\\
&\ge \tau^{-1/4}(m/2-C\tau^\kappa).
\end{aligned}
\]

Hence the local comparison alone gives a positive lower bound of order \(\tau^{-1/4}\) for the torus H1 norm. The theorem also states the matching global upper and lower bounds.

## 4. Compatibility with the fixed-cell obstruction

The periodic fixed-cell obstruction in the DSS lattice notes assumes that the profile itself has both spatial period lattices \(\ell(s)\mathbb Z^3\) and \(\ell(s+S)R^{-1}\mathbb Z^3\).

The profile in Theorem 1.1 is instead a whole-space decaying field. The paper does not assume these spatial periods. The torus solution is constructed by a local comparison/dilation argument; this does not make W a spatially periodic field.

Therefore:

- the fixed-cell no-go result is a valid exclusion of a restricted spatially periodic DSS ansatz;
- it is not a contradiction to Theorem 1.1;
- it must not be used as evidence against the Alpöge–Buckmaster whole-space profile.

## 5. Remaining proof-chain bottleneck

Theorem 1.1's conditional profile-to-blow-up implication is explicit and supplies the strong \(\dot H^1\) tracking needed for the rate. The remaining decisive bottleneck is the profile-existence chain:

1. obtain the actual certificate bytes and verify the stated SHA-256;
2. obtain the external interval-arithmetic verifier and all inputs;
3. independently reproduce every Appendix B inequality with outward-rounded arithmetic;
4. rebuild the patched Lean package and check statement comparators;
5. reconcile the paper's smooth-profile conclusion and certificate proximity with the formal weak-profile statements.

No certificate reproduction or independent profile verification is claimed by this note.
