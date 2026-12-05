# Minimal DSS-to-physical critical-L3 transfer by recurrent phase-set overlap

**Date:** 2026-12-05
**Status:** conditional transfer theorem; no profile construction or Navier–Stokes blow-up theorem.

## 1. Improvement

The existing transfer chain uses stronger hypotheses than the final implication needs:
- a logarithmic period-averaged profile L3 lower bound;
- pointwise or time-averaged smallness of the tracking error;
- uniform late-window or positive-density control of contaminated phases.

The proof only needs two facts for each target amplitude M:
1. the profile exceeds 3M/2 on a positive-measure phase set at some finite radius;
2. on infinitely many repeated periods, the tracking error is below M/2 on a positive-measure subset of that same phase set.

The good subsets may shrink arbitrarily fast. No positive lower bound on their measures, no convergence rate, no density, no time continuity, and no period-average profile growth are required.

## 2. Hypotheses

Let P>0, T finite, and x_0 in R^3. Suppose:

1. W(s,y) is measurable in s and locally L3 in y for almost every s. Its centered-ball L3 norm is P-periodic:
   \[
   \|W(s+P)\|_{L^3(B_R)}=\|W(s)\|_{L^3(B_R)}
   \quad\text{for a.e. }s
   \]
   for every finite R. Orthogonal relative periodicity is sufficient.
2. U(s) is defined for all sufficiently large s, is locally L3 in space almost everywhere, and
   \[
   e_R(s):=\|U(s)-W(s)\|_{L^3(B_R)}
   \]
   is measurable for each finite R.
3. **Positive-measure high-profile phases (PH):** for every M>0, there exist a finite radius R_M and a measurable set E_M subset [0,P), with |E_M|>0, such that
   \[
   \|W(s)\|_{L^3(B_{R_M})}>\frac{3M}{2}
   \quad\text{for a.e. }s\in E_M.
   \]
4. **Subsequential positive overlap (SO):** for every M>0, infinitely many positive integers n satisfy
   \[
   \boxed{
   \left|\left\{s\in E_M+nP:
   e_{R_M}(s)<\frac M2\right\}\right|>0.
   }\tag{SO}
   \]
   No uniform lower bound on these positive measures is required.
5. The physical velocity is related to U by critical Navier–Stokes similarity scaling:
   \[
   u(t,x)=(T-t)^{-1/2}
   U\!\left(-\log(T-t),
   \frac{x-x_0}{\sqrt{T-t}}\right)
   \]
   for t sufficiently close to T.

## 3. Theorem

Under hypotheses 1–5,
\[
\operatorname*{ess\,sup}_{t<T}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]

### Proof

Fix M>0 and choose R_M and E_M from (PH). Periodicity repeats the same high-profile phase set as E_M+nP. By (SO), there is an unbounded sequence n_j such that
\[
G_{M,n_j}:=\left\{s\in E_M+n_jP:
e_{R_M}(s)<M/2\right\}
\]
has positive measure for every selected n_j. No uniform lower bound on |G_{M,n_j}| is needed.

For almost every s in G_{M,n_j}, the triangle inequality gives
\[
\begin{aligned}
\|U(s)\|_{L^3(B_{R_M})}
&\ge \|W(s)\|_{L^3(B_{R_M})}
-e_{R_M}(s)\\
&>3M/2-M/2=M.
\end{aligned}
\]

On each finite period interval [n_jP,(n_j+1)P], the map
\[
t(s)=T-e^{-s}
\]
is bi-Lipschitz, since its derivative e^{-s} is bounded above and below by positive constants there. It therefore maps G_{M,n_j} to a positive-measure physical-time set. Critical L3 scaling gives
\[
\|u(t(s))\|_{L^3(B_{R_M\sqrt{T-t(s)}}(x_0))}
=\|U(s)\|_{L^3(B_{R_M})}>M.
\]
The selected periods tend to infinity, so their physical-time images approach T. For every M>0, the global physical L3 norm therefore exceeds M on positive-measure time sets arbitrarily close to T. This proves the essential-supremum divergence. QED.

### Corollary: concentration on shrinking physical balls

Let M_k tend to infinity and let r_k>0 tend to zero be arbitrary sequences. For each k, choose R_k and E_k from (PH). By (SO), there are infinitely many indices n for which the good overlap G_{k,n} has positive measure. Choose a strictly increasing sequence n_k from these indices so large that
\[
R_k e^{-n_kP/2}<r_k.
\]
This is possible because R_k is fixed after M_k is chosen and the admissible indices are unbounded. A rationally checkable sufficient threshold is R_k/(1+n_k P/2)<r_k, using e^{-x}≤1/(1+x).

For every s in G_{k,n_k}, one has s≥n_kP, hence
\[
R_k\sqrt{T-t(s)}=R_ke^{-s/2}
\le R_ke^{-n_kP/2}<r_k.
\]
Thus the similarity ball is contained in B_{r_k}(x_0), and
\[
\|u(t(s))\|_{L^3(B_{r_k}(x_0))}
\ge \|u(t(s))\|_{L^3(B_{R_k\sqrt{T-t(s)}}(x_0))}
>M_k.
\]
The image t(G_{k,n_k}) has positive measure for every k and approaches T. Therefore the same hypotheses force unbounded critical-L3 mass on an arbitrary prescribed sequence of shrinking physical balls centered at x_0, along positive-measure time sets. No quantitative lower bound on those time-set measures is claimed.

## 4. Relation to earlier sufficient conditions

The new profile condition (PH) is weaker than unbounded period-averaged local L3 mass. In particular, either of the following is sufficient for (PH):
\[
\Phi(R):=\int_0^P\|W(s)\|_{L^3(B_R)}^3\,ds\longrightarrow\infty,
\]
or the stronger logarithmic bound
\[
\Phi(R)\ge K\log(R/R_*)\quad(R\ge R_*),\qquad K>0.
\]
Indeed, for a given M choose R with \(\Phi(R)>P(2M)^3\). If the set where the local norm exceeds 3M/2 had measure zero, the average would be at most (3M/2)^3, a contradiction.

The new tracking condition (SO) is weaker than:
- local pointwise tracking error tending to zero;
- a vanishing time-averaged L3 error on every selected phase window;
- uniform sliding-window convergence in measure;
- a global bad-time upper-density bound below the profile phase density;
- a Cesaro Lq moment bound that implies that density gap.

Each of those stronger conditions guarantees positive overlap in infinitely many periods. The converse need not hold.

## 5. Strictness examples

### 5.1 PH does not require an unbounded period-averaged L3 mass

Let phi be a nonzero smooth compactly supported divergence-free vector field. Let
\[
f(s)=\operatorname{dist}(s,P\mathbb Z)^{-\alpha}
\]
away from PZ, set f=0 on PZ, and choose 0<alpha<1/3. Then f is P-periodic, finite almost everywhere, unbounded in essential supremum, and belongs to L3(0,P). Set W(s,y)=f(s)phi(y). This is a measurable, divergence-free, relative-periodic profile field (with Q=I), though it is not asserted to solve the profile PDE.

For any ball containing the support of phi,
\[
\|W(s)\|_{L^3(B_R)}=f(s)\|\phi\|_{L^3}.
\]
For every M, the high-profile phase set has positive measure because f is essentially unbounded. Yet
\[
\Phi(R)=\|\phi\|_{L^3}^3\int_0^P f(s)^3\,ds
\]
is finite and constant for all sufficiently large R. Thus (PH) is strictly weaker than Phi(R) tending to infinity. This is a measure-theoretic profile example, not a Navier–Stokes solution.

### 5.2 SO does not require positive asymptotic density or vanishing moments

Take P=1, M=2, and a selected high-profile phase set E of measure 1/4 on which the profile norm is 8. On each repeated E+n, let the tracking error be zero on a subset of measure
\[
g_n=2^{-(n+4)},\qquad n=1,2,\ldots,
\]
and equal to 4 on the rest of E+n; set it to zero outside E+n.

Every period has a positive-measure good overlap, so (SO) holds. But g_n tends to zero and the cumulative good measure is bounded by the convergent series sum_n g_n=1/16. Thus the good-time density is zero and the limsup of per-period overlap measures is zero. The bad-time density on E tends to |E|/P, so the strict global-density gap fails. Meanwhile,
\[
\int_{E+n}e_R(s)^3\,ds
=64\left(\frac14-g_n\right)\longrightarrow16,
\]
so the time-averaged L3 error does not vanish and e_R(s) does not tend to zero.

These examples show the two new hypotheses are genuinely weaker than the common averaged and density-based sufficient conditions. They are not Navier–Stokes solutions.

## 6. Scope and unresolved obligations

This theorem is a transfer implication only. It does not:
- construct W satisfying the profile equation and (PH);
- construct a physical Navier–Stokes solution U satisfying (SO);
- establish smooth finite-energy unforced initial data;
- prove pressure, energy, far-field, interface, or perturbative estimates;
- verify the Alpöge–Buckmaster numerical certificate.

If u is independently known to be a smooth solution on [0,T), the conclusion rules out a smooth continuation through T by the critical L3 endpoint criterion. It does not supply the missing solution construction.

## 7. Reproducibility

Run:
python3 research/check_dss_l3_transfer_subsequence_phase_set.py

The exact-rational checker validates the finite-measure threshold example, infinitely many positive overlaps with zero asymptotic density, the triangle-inequality margin, critical L3 scaling, and positive physical-time measure on each finite period interval. It does not verify (PH), (SO), or any PDE hypothesis.
