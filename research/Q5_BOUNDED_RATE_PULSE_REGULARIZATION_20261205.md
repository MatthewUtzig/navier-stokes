# Finite-rate regularization of the Q5 initial endpoint debt

**Date:** 2026-12-05  
**Status:** exact closed-form admissible control family; asymptotic bridge only. It does not prove optimality under an L-infinity debt cap and is not an NS blowup result.

## Setup

Consider
\[
m'=\kappa m^2-a(t),\qquad 0\le a(t)\le L,\qquad
\int_0^T a(t)\,dt=D,
\]
with \(\kappa>0\), \(m(0)=m_0>0\), and \(0<D<m_0\).
Assume the target horizon is strictly below the impulse-model pole:
\[
1-\kappa T(m_0-D)>0.
\]

A bounded-density admissible approximation to the Q5 initial atom is
\[
a_L(t)=L\,\mathbf 1_{[0,D/L]}(t),
\]
provided \(D/L<T\).

## Exact pulse solution

Put \(q=\sqrt{L/\kappa}\). During the pulse,
\[
m'=\kappa(m^2-q^2).
\]
If \(q>m_0\), the solution is
\[
m(t)=q\tanh\!\left(\operatorname{artanh}(m_0/q)-\sqrt{\kappa L}\,t\right).
\]
Consequently, at the end of the pulse \(\delta=D/L\),
\[
m_\delta=q\tanh\!\left(
\operatorname{artanh}(m_0/q)-D\sqrt{\kappa/L}
\right).
\]
For all sufficiently large \(L\), the argument is positive because
\[
\sqrt{L/\kappa}\,\operatorname{artanh}(m_0\sqrt{\kappa/L})
\longrightarrow m_0>D.
\]
Thus the pulse does not drive the state through zero for sufficiently large L.

After the pulse, \(a_L=0\), and the exact Riccati flow gives
\[
m_L(T)=\frac{m_\delta}{1-\kappa(T-D/L)m_\delta},
\]
whenever the denominator is positive. Under the strict horizon margin above, this holds for all sufficiently large L.

## Convergence to the endpoint-atom value

Taylor expansion at zero gives
\[
m_\delta=(m_0-D)+O(L^{-1}).
\]
Also \(D/L=O(L^{-1})\). Since the terminal Riccati map is smooth at \(m_0-D\) under the strict horizon margin,
\[
m_L(T)=\frac{m_0-D}{1-\kappa T(m_0-D)}+O(L^{-1}).
\]
Therefore the measure-valued endpoint extremizer from the Q5 scalar lemma is approximable by ordinary bounded controls as the amplitude cap tends to infinity. This does not make the endpoint atom admissible for any fixed finite L.

## Scope

This removes one potential objection to using the relaxed measure-control lemma as a limiting model for bounded time-dependent debt. It does **not** prove that this pulse is optimal among all controls satisfying \(0\le a\le L\). It also does not produce an NS observable, a PDE debt estimate, or a blowup result.

For an NS application, one must construct a finite-variation observable M and prove, with correct distributional sign,
\[
dM\ge\kappa M^2\,dt-d\mu,
\qquad \mu\ge0,\qquad \mu([0,T])\le D<M(0^-),
\]
with a target horizon beyond the scalar pole. The pulse calculation is a scalar control approximation only; it cannot substitute for proving this PDE inequality.

## Reproduction

Run `python3 -B -W error research/check_q5_bounded_rate_pulse.py`. The companion floating-point regression checks the exact closed form against increasing caps and first-order convergence. It is diagnostic, not a rigorous interval certificate.
