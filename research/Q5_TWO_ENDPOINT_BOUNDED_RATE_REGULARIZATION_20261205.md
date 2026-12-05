# Bounded-rate approximation of the two-endpoint Q5 Riccati extremizer

**Task:** NS-19
**Base:** 2a8dcf3e3bf361819d534b6035e6efe39e10289a
**Evidence:** R2 — analytic asymptotic derivation, independently cross-checked closed forms, and high-precision regression.
**Scope:** scalar Riccati control only; this is not a Navier–Stokes blow-up result.

## 1. Statement

Let \(\kappa,T,m_0>0\), let \(b\geq0\), and put \(D=m_0+b\). Consider
\[
m'=\kappa m^2-a_L(t),\qquad m(0^-)=m_0,
\]
with a bounded nonnegative debt density \(0\leq a_L\leq L\) and total debt \(D\).

For \(L>D/T\), define the two disjoint endpoint pulses
\[
a_L(t)=L\,\mathbf 1_{[0,m_0/L]}(t)
      +L\,\mathbf 1_{[T-b/L,T]}(t).
\]
When \(b=0\), the second interval is empty. The pulse intervals are disjoint because their total length is \(D/L<T\), and
\[
0\leq a_L\leq L,\qquad \int_0^T a_L(t)\,dt=D.
\]

Let \(q=\sqrt{L/\kappa}\) and define the exact constant-rate pulse map
\[
P_L(x,d)=q\tanh\!\left(\operatorname{artanh}(x/q)
                    -d\sqrt{\kappa/L}\right),
\qquad |x|<q.
\]
For all sufficiently large \(L\), the solution is finite and its terminal value is exactly
\[
\begin{aligned}
m_1&=P_L(m_0,m_0),\\
g_L&=T-D/L,\\
m_2&=\frac{m_1}{1-\kappa g_Lm_1},\\
m_L(T)&=P_L(m_2,b).
\end{aligned}
\]
The last line is interpreted as \(m_L(T)=m_2\) when \(b=0\).

The bounded-rate family converges to the two-atom endpoint extremizer:
\[
\boxed{\displaystyle
m_L(T)\longrightarrow -b=m_0-D.}
\]
More precisely,
\[
\boxed{\displaystyle
m_L(T)=-b+\frac{\kappa(m_0^3+b^3)}{3L}
             +O(L^{-2}),}
\]
so
\[
\boxed{\displaystyle
\lim_{L\to\infty}L\bigl(m_L(T)+b\bigr)
=\frac{\kappa}{3}(m_0^3+b^3).}
\]
The first-order error coefficient is independent of the horizon \(T\).

## 2. Proof

During a pulse with constant debt rate \(L\), the equation is
\[
m'=\kappa(m^2-q^2),\qquad q=\sqrt{L/\kappa}.
\]
For \(|m(0)|<q\), separation of variables gives
\[
m(t)=q\tanh\!\left(\operatorname{artanh}(m(0)/q)
                         -\sqrt{\kappa L}\,t\right).
\]
A pulse of mass \(d\) has duration \(d/L\), hence its decrement in the hyperbolic argument is \(d\sqrt{\kappa/L}\). This proves the formula for \(P_L\).

Set \(\varepsilon=\sqrt{\kappa/L}\), so \(q=\varepsilon^{-1}\). The first pulse gives
\[
m_1=\varepsilon^{-1}
\tanh\bigl(\operatorname{artanh}(m_0\varepsilon)-m_0\varepsilon\bigr).
\]
Using \(\operatorname{artanh}x-x=x^3/3+O(x^5)\) and
\(\tanh x=x+O(x^3)\),
\[
m_1=\frac{m_0^3}{3}\varepsilon^2+O(\varepsilon^4)
   =\frac{\kappa m_0^3}{3L}+O(L^{-2}).
\]
In particular \(m_1\to0^+\). The debt-free gap has length \(g_L=T-D/L\), and its exact Riccati flow is
\[
m_2=\frac{m_1}{1-\kappa g_Lm_1}
   =m_1+O(m_1^2)
   =\frac{\kappa m_0^3}{3L}+O(L^{-2}).
\]
The denominator is positive for all sufficiently large \(L\). Also \(m_2/q\to0\), so the final pulse formula is valid.

For the terminal pulse, \(m_2\varepsilon=O(\varepsilon^3)\). Expanding once more,
\[
\begin{aligned}
m_L(T)
&=\varepsilon^{-1}
  \tanh\bigl(\operatorname{artanh}(m_2\varepsilon)-b\varepsilon\bigr)\\
&=-b+m_2+\frac{b^3}{3}\varepsilon^2+O(\varepsilon^4)\\
&=-b+\frac{\kappa(m_0^3+b^3)}{3L}+O(L^{-2}).
\end{aligned}
\]
For \(b=0\), the same conclusion follows directly from \(m_L(T)=m_2\).
All pulse solutions are finite because their exact expressions are hyperbolic tangents with finite arguments; the only intervening denominator is positive for sufficiently large \(L\). This proves the claim.

## 3. Relation to the measure extremizer

The measure-driven Riccati result merged in PR #737 (merge commit 6e1569bddadf68dfe700000ad8cd8ea1f0eb17c7) identifies
\[
\mu_*=m_0\delta_0+b\delta_T
\]
as an exact terminal minimizer when \(m_0>0\) and \(D=m_0+b\geq m_0\), with terminal value \(m_0-D=-b\). The construction above replaces both endpoint atoms by ordinary densities bounded by \(L\), preserves the exact total debt, and converges to that relaxed optimum as \(L\to\infty\).

This complements the already merged PR #749, which regularizes the single initial endpoint atom in the distinct regime \(0<D<m_0\). It does **not** prove optimality among controls subject to a fixed finite \(L^\infty\) cap.

## 4. Limitations and PDE interface

This is a scalar-control approximation. It does not identify an observable of a Navier–Stokes solution, prove a distributional inequality for that observable, or close the Q5 pressure/Fisher feedback. In particular, the endpoint-measure extremizer is a relaxed-control limit, not an admissible Dirac source for a fixed finite-rate PDE estimate.

A Navier–Stokes application still needs an actual finite-variation observable \(M\) and a correctly signed comparison such as
\[
dM\geq\kappa M^2\,dt-d\mu,\qquad
\mu\geq0,\qquad \mu([0,T])\leq D,
\]
with the required relation between \(D\), \(M(0^-)\), and the target horizon. This note supplies no such PDE inequality.

## 5. Reproduction

Run 'python3 -B -W error research/check_q5_two_endpoint_bounded_rate.py'. The checker compares the hyperbolic-tangent pulse formula with an independent linearized \(2\times2\) hyperbolic-flow formula using Decimal, verifies the exact mass/cap/gap bookkeeping, and checks the predicted first-order asymptotic on increasing caps. It is a high-precision regression, not an interval-arithmetic certificate.
