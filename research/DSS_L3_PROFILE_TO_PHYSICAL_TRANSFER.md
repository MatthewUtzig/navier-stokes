# Transfer of the DSS logarithmic L3 tail to the physical solution

**Date:** 2026-12-05  
**Status:** conditional transfer lemma; not a profile construction or a blow-up theorem.  
**Parent:** \`research/DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md\` and \`research/LOCAL_DSS_FULL_SERRIN_RAY.md\`.

## 1. Purpose

The logarithmic trace argument proves that a nonzero strong DSS profile has an unbounded period-averaged local \(L^3\) norm as the observation radius grows. By itself, this is a statement about the profile, not the physical perturbative solution: a global \(L^6\) error does not control global \(L^3\).

The missing transfer can nevertheless be made using **finite-ball** Hölder, provided the \(L^6\) tracking error decays exponentially in similarity time. The order of choices is essential: first choose the radius that creates the desired profile \(L^3\) lower bound; only then shift that fixed-radius phase sufficiently far forward so the \(L^6\)-to-local-\(L^3\) error is small.

## 2. Hypotheses

Let \(P>0\), \(K>0\), \(R_*>0\), and let \(W(s,y)\) be a smooth profile satisfying:

1. \(W\) is relative-periodic with period \(P\), up to a fixed orthogonal transformation \(Q\):
   \[
   W(s+P,y)=QW(s,Q^{-1}y).
   \]
   In particular, centered-ball \(L^3\) norms are unchanged by a period shift.
2. For every \(R\ge R_*\),
   \[
   \int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds
   \ge K\log(R/R_*).
   \]
3. The map \(s\mapsto W(s)|_{B_R}\) is continuous into \(L^3(B_R)\) for every finite \(R\).
4. A rescaled physical solution \(U\) is defined for all sufficiently large \(s\) and obeys the tracking estimate
   \[
   \|U(s)-W(s)\|_{L^6(\mathbb R^3)}
   \le C e^{-\kappa s},\qquad C\ge0,\quad\kappa>0.
   \]
5. \(U\) and the physical velocity \(u\) are related by the Navier–Stokes similarity scaling
   \[
   u(t,x)=(T-t)^{-1/2}
   U\!\left(-\log(T-t),\frac{x-x_0}{\sqrt{T-t}}\right)
   \]
   for \(t<T\) sufficiently close to \(T\).

The logarithmic profile estimate in item 2 is supplied, for example, by the quantitative spherical-trace theorem under its own strong-profile assumptions. It is not assumed for arbitrary Leray–Hopf solutions.

## 3. Theorem: physical essential-supremum L3 blow-up

Under hypotheses 1–5,
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]

### Proof

Fix an arbitrary target \(M>0\). Choose \(R\ge R_*\) so large that
\[
\frac K P\log(R/R_*)>(2M)^3.
\]
By averaging over \(s\in[0,P]\), there is a phase \(s_R\in[0,P]\) with
\[
\|W(s_R)\|_{L^3(B_R)}>2M.
\]
By continuity in hypothesis 3, there is \(0<\delta\le P/4\) such that
\[
\|W(s)\|_{L^3(B_R)}>\frac{3M}{2}
\quad\text{for }|s-s_R|\le\delta.
\]
The period-shift covariance in hypothesis 1 preserves this centered-ball norm, so the same inequality holds on every shifted interval
\[
I_n=[s_R+nP-\delta,\ s_R+nP+\delta].
\]

On a finite ball, Hölder gives
\[
\|g\|_{L^3(B_R)}
\le |B_R|^{1/6}\|g\|_{L^6(B_R)}
\le \left(\frac{4\pi}{3}\right)^{1/6}R^{1/2}
\|g\|_{L^6(\mathbb R^3)}.
\]
Consequently, for \(s\in I_n\),
\[
\|U(s)-W(s)\|_{L^3(B_R)}
\le C\left(\frac{4\pi}{3}\right)^{1/6}R^{1/2}e^{-\kappa(s_R+nP-\delta)}.
\]
For this already-fixed \(R\), the right-hand side tends to zero as \(n\to\infty\). Choose \(n\) sufficiently large that it is less than \(M/2\), and also sufficiently large that the interval lies in the domain where the tracking relation holds. Then throughout \(I_n\),
\[
\|U(s)\|_{L^3(B_R)}
\ge \|W(s)\|_{L^3(B_R)}
-\|U(s)-W(s)\|_{L^3(B_R)}
>M.
\]

Under the critical Navier–Stokes scaling, the \(L^3\) norm is invariant:
\[
\|u(t)\|_{L^3(B_{R\sqrt{T-t}}(x_0))}
=\|U(-\log(T-t))\|_{L^3(B_R)}.
\]
The similarity-time interval \(I_n\) maps to a physical-time interval of positive measure, and its lower endpoint tends to \(T\) as \(n\to\infty\). Thus for every \(M>0\), the physical \(L^3\) norm exceeds \(M\) on a positive-measure time interval arbitrarily close to \(T\). This proves the essential-supremum divergence. \(\square\)

## 4. Explicit radius and shift conditions

The averaging step is satisfied if
\[
R>R_*\exp\!\left(\frac{P(2M)^3}{K}\right).
\]
For any such fixed \(R\), it suffices to choose \(n\) so that
\[
nP+s_R-\delta
>
\frac1\kappa
\log\!\left(
\frac{2C(4\pi/3)^{1/6}R^{1/2}}{M}
\right).
\]
If the logarithm's argument is at most one, this inequality is automatic for nonnegative left side. In all cases an integer \(n\) exists because \(P,\kappa>0\).

This makes the quantifier order explicit:
\[
M\ \longrightarrow\ R(M)\ \longrightarrow\ \delta(R,M)\
\longrightarrow\ n(R,M).
\]
The radius is not allowed to grow simultaneously with the shift without rechecking the transfer error.

## 5. What this closes and what it does not

This closes the **profile \(L^3\)-tail to physical \(L^\infty_tL^3_x\) transfer gap** under the stated exponentially decaying global \(L^6\) tracking hypothesis. It does not close any of the following:

- existence of a nonzero DSS profile satisfying the strong spatial decay and energy-trace identities;
- derivation of the logarithmic profile lower bound absent those hypotheses;
- existence of a nonlinear perturbative solution with the stated global \(L^6\) tracking estimate;
- construction of smooth compactly supported finite-energy initial data;
- compatibility of the profile and perturbation with all pressure, interface, and energy conditions of the claimed blow-up construction.

In particular, this is not a proof of unforced Navier–Stokes blow-up. It is a conditional implication that any proposed DSS construction with these inputs must satisfy.

## 6. Reproducibility

Run:
\`\`\`sh
python3 research/check_dss_l3_profile_physical_transfer.py
\`\`\`

The companion check verifies the finite-ball Hölder volume exponent, critical \(L^3\) scaling, the logarithmic radius threshold, and the existence of an integer period shift satisfying the decaying-error inequality using rational arithmetic for the algebraic exponents and bounds. It does not verify the analytic hypotheses or a PDE solution.
