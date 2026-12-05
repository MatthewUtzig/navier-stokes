# Exact endpoint extremizers for measure-driven Riccati debt

**Date:** 2026-12-05
**Evidence:** analytic scalar-control proof plus exact-rational finite-atomic regression.
**Scope:** this is a lemma for a scalar comparison model, not a Navier–Stokes blow-up theorem.

## Model and endpoint convention

Let \(\kappa>0\), \(T>0\), \(m_0\in\mathbb R\), and let \(\mu\) be a finite nonnegative Borel measure on \([0,T]\), with total mass
\[
D=\mu([0,T]).
\]
Consider the measure-driven Riccati equation
\[
dm=\kappa m^2\,dt-d\mu,\qquad m(0^-)=m_0.
\]
The state is right-continuous. An atom at \(0\) is applied before the open-interval evolution, and an atom at \(T\) is included in \(m(T^+)\). An admissible schedule must have a finite solution throughout the closed interval, including a finite terminal value.

## Exact endpoint-extremal theorem

Among all nonnegative debt measures of total mass \(D\), the smallest finite terminal state is
\[
\inf_{\mu([0,T])=D}m(T^+)=
\begin{cases}
\displaystyle\frac{m_0-D}{1-\kappa T(m_0-D)},
& m_0>0,\ D<m_0,\ \kappa T(m_0-D)<1,\\[8pt]
m_0-D,
& m_0>0,\ D\ge m_0,\\[4pt]
\displaystyle\frac{m_0}{1-\kappa Tm_0}-D,
& m_0\le0.
\end{cases}
\]
The extremizing schedules are:
- \(m_0>0,\ D<m_0\): \(\mu_*=D\delta_0\);
- \(m_0>0,\ D\ge m_0\): \(\mu_*=m_0\delta_0+(D-m_0)\delta_T\);
- \(m_0\le0\): \(\mu_*=D\delta_T\).

If \(m_0>0,\ D<m_0\), and \(\kappa T(m_0-D)\ge1\), no nonnegative debt schedule of that total mass has a finite trajectory through \(T\). At equality the pole is at \(T\); for a strict inequality it occurs earlier. Thus, when \(D<m_0\), the largest possible survival horizon is
\[
T_{\max}=\frac{1}{\kappa(m_0-D)},
\]
and is attained by spending the entire debt budget initially.

## Proof

For every finite measure-driven solution, integration of the Riccati equation gives
\[
m(T^+)=m_0-D+\kappa\int_0^T m(t)^2\,dt. \tag{1}
\]

**Case 1: \(m_0\le0\).** The debt-free trajectory is
\[
\bar m(t)=\frac{m_0}{1-\kappa t m_0}\le0.
\]
Set \(z=\bar m-m\). On every finite interval the difference satisfies, in the measure sense, \(dz=\kappa(\bar m+m)z\,dt+d\mu\) with zero initial difference. Its variation-of-constants formula has a positive integrating factor and nonnegative forcing, so \(z\ge0\). Thus \(m(t)\le\bar m(t)\le0\), and \(m(t)^2\ge\bar m(t)^2\). Applying (1),
\[
m(T^+)\ge m_0-D+\kappa\int_0^T\bar m(t)^2\,dt
=\bar m(T)-D.
\]
The terminal atom \(\mu=D\delta_T\) attains equality.

**Case 2: \(m_0>0\) and \(D\ge m_0\).** Equation (1) gives \(m(T^+)\ge m_0-D\). The schedule
\[
\mu=m_0\delta_0+(D-m_0)\delta_T
\]
resets \(m\) to zero at the initial endpoint, leaves it identically zero on \((0,T)\), and applies the residual debt at \(T\). It attains \(m(T^+)=m_0-D\).

**Case 3: \(m_0>0\) and \(D<m_0\).** Linearize by setting
\[
m=-\frac{y'}{\kappa y},\qquad
y(0)=1,\quad y'(0^-)=-\kappa m_0.
\]
In the distributional sense,
\[
y''=\kappa y\,\mu,\qquad
y'(t^+)=-\kappa m_0+
\kappa\int_{[0,t]}y(s)\,d\mu(s).
\]
Write \(b=m_0-D>0\). As long as \(y\) is positive, it is strictly decreasing: while \(y\le1\), the derivative formula gives \(y'(t^+)\le-\kappa(m_0-D)=-\kappa b<0\), so the derivative cannot first reach zero. Consequently
\[
0<y(t)\le1,\qquad y'(t^+)\le-\kappa b,
\qquad y(T)\le1-\kappa bT.
\]
If \(\kappa bT\ge1\), positivity cannot persist through \(T\), proving the no-finite-trajectory assertion. Otherwise,
\[
m(T^+)=-\frac{y'(T^+)}{\kappa y(T)}
\ge\frac{b}{y(T)}
\ge\frac{b}{1-\kappa bT}.
\]
The initial atom \(\mu=D\delta_0\) gives \(y(t)=1-\kappa bt\) and attains equality.

## Exact specialization to the Q5 counterexample

For the parameters recorded in PR #662,
\[
m_0=\frac1{10},\qquad D=\frac12,\qquad T=8,\qquad\kappa=1,
\]
the best single impulse gives \(-1/6\), and the PR's split schedule gives \(-7/22\). The exact unrestricted optimum is
\[
-\frac25,
\qquad
\mu_*=\frac1{10}\delta_0+\frac25\delta_8.
\]
Thus the two-impulse counterexample is not merely a counterexample to single-impulse concentration: the entire nonnegative-measure control problem has an exact solution with at most two endpoint atoms.

## Pointwise lower envelope

For \(m_0>0\), \(D<m_0\), and \(b=m_0-D\), the same linearization proof applies on every prefix \([0,t]\). For every \(t<T_*=(\kappa b)^{-1}\),
\[
m(t^+)\ge\frac{b}{1-\kappa bt}.
\]
This remains valid when \(D\) is only an upper bound, \(\mu([0,T])\le D\): the proof uses the full budget \(D\), even if some of it is never spent. The lower envelope diverges as \(t\uparrow T_*\). Thus the scalar model has a sharp budget-only survival barrier, not merely a terminal-state estimate.

## PDE interface and limitations

This result closes only the scalar measure-control subproblem. A Q5 application still has to derive the correct distributional comparison, for example a finite-variation observable \(M\) satisfying
\[
dM\ \ge\ \kappa M^2\,dt-d\mu,
\qquad \mu\ge0,\qquad M(0^-)=m_0,
\]
with a proved upper bound \(\mu([0,T])\le D<m_0\). The inequality direction is essential. If the actual PDE estimate has the opposite direction, this theorem does not imply PDE blow-up.

**Conditional comparison transfer.** Let \(m\) solve the scalar equality with the same \(\mu\), and suppose \(M\) remains finite on a common interval. Set \(z=M-m\). Subtracting the equations gives
\[
dz\ge\kappa(M^2-m^2)\,dt
=\kappa(M+m)z\,dt.
\]
Multiplication by the positive integrating factor
\[
\exp\!\left(-\int_0^t\kappa(M(s)+m(s))\,ds\right)
\]
shows that \(z\ge0\) from \(z(0^-)=0\). Hence
\[
M(t)\ge m(t)\ge
\frac{m_0-D}{1-\kappa t(m_0-D)}
\quad\text{for }t<T_*=\frac1{\kappa(m_0-D)}.
\]
The right side diverges as \(t\uparrow T_*\). Therefore any such \(M\) cannot remain finite through \(T_*\). For a target horizon \(T\), the budget-only sufficient threshold is
\[
D\le m_0-\frac1{\kappa T},
\]
when the right side is positive; strict inequality forces breakdown before \(T\), while equality gives the pole at \(T\). This is a rigorous conditional transfer lemma, not yet a Navier–Stokes result: the missing step is to identify an actual NS observable and prove the displayed differential inequality and debt budget.

The endpoint atoms are admissible in the relaxed finite-measure problem. If the PDE source is restricted to a bounded density, the atoms are not admissible and the constrained optimum may differ. Unbounded narrow pulses can approximate endpoint atoms in weaker control classes, but that approximation must be quantified for any application.

## Reproduction

Run the command: python3 -B -W error research/check_q5_distributed_measure_debt_extremal.py

The companion checker uses only fractions.Fraction, tests finite atomic schedules on rational time grids, and cross-checks the linearized y/slope recurrence against an independent direct Riccati-flow recurrence. Its explicit checks remain active under Python optimization flags. It is a regression check for the scalar theorem, not a proof of the PDE hypotheses.
