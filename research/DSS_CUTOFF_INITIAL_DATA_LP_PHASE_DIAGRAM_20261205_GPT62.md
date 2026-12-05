# \(L^p\) phase diagram for the smooth DSS cutoff initial data

**Date:** 2026-12-05
**Status:** conditional scaling theorem for the smooth backward-DSS profile and Proposition 2.1 cutoff/correction construction.
**Purpose:** extend the critical-\(L^3\) budget to all finite \(p\), and sharpen the initial kinetic-energy estimate from \(O(R)\) to \(\Theta(R)\).

## 1. DSS shell scaling

Let \(u^*(0,x)\) be a nonzero smooth discretely self-similar velocity field with spatial scale ratio \(\Lambda>1\) and orthogonal monodromy:
\[
u^*(0,\Lambda x)=\Lambda^{-1}Q\,u^*(0,x).
\tag{1}
\]
Choose a base annulus \(A_*=\{r_*<|x|<\Lambda r_*\}\) outside the fixed support of the finite-dimensional correction space \(E\), with
\[
m_p:=\int_{A_*}|u^*(0,x)|^p\,dx>0.
\tag{2}
\]
For each \(k\geq0\), the scaled annulus \(A_k=\Lambda^kA_*\) satisfies
\[
\int_{A_k}|u^*(0,x)|^p\,dx
=\Lambda^{k(3-p)}m_p.
\tag{3}
\]
The factor \(\Lambda^{3k}\) from volume cancels \(\Lambda^{-pk}\) from velocity amplitude.

Let \(\bar u_R\) be the vector-potential cutoff, equal to \(u^*\) on \(B_{R/2}\) and supported in \(B_R\). Let \(u_0^{(R)}=\bar u_R(0)+\gamma_R\), where \(\gamma_R\in E\) and all elements of \(E\) are supported in a fixed ball \(B_{R_E}\). Take \(r_*>R_E\). The number of complete DSS shells preserved by the final datum is
\[
N_R=\max\left\{0,\left\lfloor\log_\Lambda\frac{R}{2r_*}\right\rfloor\right\}.
\tag{4}
\]
On each preserved shell, \(u_0^{(R)}=u^*(0)\).

## 2. Geometric-series calculation

The contribution of the \(N_R\) preserved shells to the \(p\)-th power of the norm is
\[
S_{N_R,p}
=m_p\sum_{k=0}^{N_R-1}\Lambda^{k(3-p)}.
\tag{5}
\]
Thus
\[
S_{N,p}=
\begin{cases}
m_p\dfrac{\Lambda^{N(3-p)}-1}{\Lambda^{3-p}-1},&p\ne3,\\[1.2ex]
m_3N,&p=3.
\end{cases}
\tag{6}
\]
Since \(\Lambda^{N_R}\) is comparable to \(R/(2r_*)\), this gives
\[
S_{N_R,p}\asymp
\begin{cases}
R^{3-p},&1\le p<3,\\
\log R,&p=3,\\
1,&p>3.
\end{cases}
\tag{7}
\]

## 3. Cutoff and correction do not change the phase diagram

On the transition annulus \(R/2\leq|x|\leq R\), the vector-potential construction gives
\[
|\bar u_R(0,x)|\leq C/R
\]
for a profile- and cutoff-dependent constant \(C\). Therefore, for every fixed finite \(p\geq1\),
\[
\int_{R/2\leq|x|\leq R}|\bar u_R(0,x)|^p\,dx
\leq C_p R^{3-p}.
\tag{8}
\]
The core \(B_{r_*}\) contributes a fixed finite amount. The incomplete outer DSS shell contributes at most one full-shell mass. The correction \(\gamma_R\) has fixed compact support and is uniformly bounded in every finite \(L^p\) norm: its \(\dot H^1\) norm is controlled by the Lipschitz correction map, Sobolev gives an \(L^6\) bound, and finite-dimensional norm equivalence controls \(p>6\).

Combining the lower bound from (5) with the upper bounds above gives
\[
\boxed{
\|u_0^{(R)}\|_{L^p}^p\asymp
\begin{cases}
R^{3-p},&1\leq p<3,\\
\log R,&p=3,\\
1,&3<p<\infty.
\end{cases}}
\tag{9}
\]
For \(p=\infty\), the smooth profile, cutoff, and fixed finite-dimensional correction give a uniform \(O(1)\) bound.

In particular:
\[
\boxed{\|u_0^{(R)}\|_2^2=\Theta(R),\qquad
\|u_0^{(R)}\|_3^3=\Theta(\log R),\qquad
\sup_{R\ge R_0}\|u_0^{(R)}\|_p<\infty\ (p>3).}
\tag{10}
\]
The \(\Theta(R)\) energy lower bound is new relative to the earlier cutoff note, which established only an \(O(R)\) upper bound.

## 4. Compatibility with the stability radius

The cutoff error satisfies
\[
\|\bar u_R(0)-u^*(0)\|_{\dot H^1}\leq K_\eta R^{-1/2}.
\tag{11}
\]
Every \(R\geq R_{\min}=\max\{1,K_\eta^2\varepsilon_0^{-2}\}\) is admissible for the stability theorem. There is no upper bound on \(R\). Consequently, the family can approach the DSS profile arbitrarily closely in \(\dot H^1\) while its \(L^p\) norms follow the three regimes in (9).

This separates the critical exponent cleanly:
- Below \(p=3\), the cutoff norm is dominated by the largest retained scales.
- At \(p=3\), each DSS shell contributes the same amount, producing logarithmic growth.
- Above \(p=3\), the shell contributions are summable and the norms remain bounded.

The result is consistent with small-data critical-\(L^3\) regularity: the constructed family is not small in \(L^3\), and its \(L^3\) norm becomes arbitrarily large as \(R\to\infty\).

## 5. Scope

This is a conditional consequence of the smooth DSS profile, the vector-potential cutoff, and the fixed-support finite-dimensional correction in Proposition 2.1. It does not prove profile existence, verify the numerical certificate, or automatically apply to the separate Lean weak-profile approximation route.

## 6. Exact-rational regression

Run:
\`\`\`sh
python3 -B -W error research/check_dss_cutoff_lp_phase_diagram.py
\`\`\`
The checker verifies the exact geometric sums for rational scale factors and integer \(p\) values on both sides of the critical exponent. It does not verify the DSS PDE, the analytic shell-mass identity, or the profile certificate.

## References

- Explicit cutoff constants: \`research/DSS_VECTOR_POTENTIAL_CUTOFF_EXPLICIT_CONSTANTS_20261205_GPT62.md\`
- Critical-\(L^3\) cutoff budget: \`research/DSS_CUTOFF_INITIAL_DATA_CRITICAL_L3_BUDGET_20261205_GPT62.md\`
- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*: https://github.com/tristanbuckmaster/navier-stokes
