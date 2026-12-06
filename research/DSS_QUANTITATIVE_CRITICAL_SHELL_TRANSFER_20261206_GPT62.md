# Quantitative critical-shell transfer from the log-periodic DSS characteristic tail

**Date:** 2026-12-06
**Parent:** `DSS_LOGPERIODIC_MOVING_CUTOFF_CHARACTERISTIC_LIMIT_20261206_GPT62.md`; `DSS_LOG_PERIODIC_ESS_COMPATIBILITY.md`
**Status:** conditional analytic corollary with an explicit finite-shell threshold and a uniform per-shell lower bound.
**Scope:** strengthens the critical-tail compatibility test; does not construct a profile or prove blow-up.

## 1. Inputs

Assume a smooth profile obeys the profile equation and uniform tail bounds in Section 1 of the parent characteristic-tail note. Its characteristic argument gives

\[
W(s,r\omega)=r^{-1}G(\log r-s/2,\omega)+E(s,r,\omega),
\qquad |E(s,r,\omega)|\le C_Er^{-3},\quad r\ge1.
\tag{1}
\]

Suppose in addition that the profile is DSS up to an orthogonal map:
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
The limiting coefficient therefore obeys
\[
G(\eta-S/2,\omega)=QG(\eta,Q^{-1}\omega).
\tag{2}
\]
Set \(\lambda=S/2\). Orthogonal invariance of surface measure and Euclidean length implies that
\[
A(\eta)=\int_{S^2}|G(\eta,\omega)|^3\,d\omega
\]
is \(\lambda\)-periodic, including when \(Q\ne I\).

## 2. Quantitative shell lower bound

Assume \(G\) is continuous and not identically zero. There are a closed interval \(I=[a,b]\) with \(0<b-a<\lambda\), an open angular patch \(\Omega\subset S^2\) with positive surface area, and \(g>0\) such that
\[
|G(\eta,\omega)|\ge g
\quad ((\eta,\omega)\in I\times\Omega).
\tag{3}
\]
By (2), the same lower bound holds on every translated interval \(I+k\lambda\).

The remainder in (1) is pointwise controlled, not merely little-o. Whenever
\[
r^2\ge 2C_E/g,
\tag{4}
\]
we have
\[
|W(s,r\omega)|\ge g/r-C_E/r^3\ge g/(2r)
\]
on the corresponding angular patch. For fixed similarity phase \(s\), the shell
\[
\mathcal S_k(s)=
\{r\omega:\ \log r-s/2\in I+k\lambda,\ \omega\in\Omega\}
\]
is disjoint from the other shells and lies beyond the threshold (4) for all sufficiently large \(k\). Consequently
\[
\begin{aligned}
\int_{\mathcal S_k(s)}|W(s,y)|^3\,dy
&\ge |\Omega|\frac{g^3}{8}
\int_{\exp(s/2+a+k\lambda)}^{\exp(s/2+b+k\lambda)}\frac{dr}{r}\\
&=\boxed{\frac{g^3}{8}|\Omega|(b-a)>0.}
\end{aligned}
\tag{5}
\]
The lower bound is independent of shell index and similarity phase. Summing over infinitely many disjoint shells gives \(W(s)\notin L^3(\mathbb R^3)\) for every \(s\).

This recovers the ESS-compatibility conclusion in the earlier note, but upgrades the qualitative uniform \(o(r^{-1})\) argument to a direct quantitative threshold using the characteristic theorem's explicit \(O(r^{-3})\) error.

## 3. Finite-radius version for certificate and profile diagnostics

For a computed or rigorously enclosed leading coefficient, the shell test has a finite stopping rule. Given certified lower bounds \(g\), \(|\Omega|\), \(b-a\), and an upper bound \(C_E\), choose the first integer \(k_0\) such that
\[
\exp\big(2(s/2+a+k_0\lambda)\big)\ge 2C_E/g.
\]
Every subsequent shell then contributes at least the constant in (5). A finite profile table can therefore certify a positive repeated-shell contribution only if it also certifies the tail remainder constant and the DSS twist. A plot or sampled maximum is insufficient to establish (3).

For an interval-certified angular/log-radius box, use a lower enclosure for \(|G|\) over the entire box, not a point sample. Use an upper enclosure for \(C_E\). All threshold comparisons should be performed with rational or outward-rounded arithmetic.

## 4. Consequence and non-consequence

If the full global profile has a nonzero continuous critical log-periodic leading coefficient satisfying (1), its critical \(L^3\) norm is infinite at every similarity phase. Thus the Escauriaza–Seregin–Šverák endpoint criterion does not rule out this branch by a finite \(L^3\) bound.

This is only a necessary compatibility observation. It does not show that the profile exists, that the actual Alpöge–Buckmaster certificate produces a nonzero \(G\), or that a finite-energy physical solution tracks the profile. In particular, it does not repair the absent certificate or establish the stability/finite-codimension argument. A localized physical solution requires a separate annular tracking theorem before the shell lower bound can be transferred to it.

## 5. Exact algebra regression

Run:

```sh
python3 -B -W error research/check_dss_quantitative_critical_shell_transfer_20261206.py
```

The checker verifies the geometric shell integral, the orthogonal-twist invariance of the angular norm, and the explicit remainder threshold using rational arithmetic. It is a symbolic/algebraic regression, not an interval verification of any candidate profile.

**Claim status:** conditional analytic corollary; no new profile, exact solution, certificate, or blow-up theorem is claimed.


## 6. Orthogonal-twist patch (important)

For nonidentity \(Q\), the angular patch generally rotates from shell to shell; it must not be held fixed. From (2), if the lower-bound patch on \(I\) is \(\Omega\), the corresponding patch on \(I+k\lambda\) is \(\Omega_k=Q^{-k}\Omega\). Replace \(\Omega\) by \(\Omega_k\) in the definition of \(\mathcal S_k(s)\). Since \(Q\) is orthogonal, \(|\Omega_k|=|\Omega|\), so the shell lower bound (5) is unchanged. The periodic scalar angular mass \(A(\eta)\) is invariant under the twist. This rotation is necessary for the pointwise patch argument; only the integrated angular mass is literally periodic without tracking a patch.

The preceding shell calculation is otherwise unchanged. This correction is recorded explicitly to prevent an incorrect fixed-patch interpretation.
