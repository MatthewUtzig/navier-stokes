# Explicit onset index for the DSS-to-physical L3 lower bound

**Date:** 2026-12-05  
**Status:** quantitative strengthening of DSS_PROFILE_TO_PHYSICAL_L3_GROWTH_RATE.md. It turns the phrase “for sufficiently large n” into a finite rationally computable onset index. It remains conditional on the profile tail theorem and the paper's stability estimate.

## 1. Existing phase-set and error bounds

Assume the period-averaged profile-tail estimate
\[
\int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
\ge K\log(R/R_*)
\]
and the pointwise upper tail \(|W(s,y)|\le C_W|y|^{-1}\) for \(|y|\ge R_*\). The phase-set argument gives
\[
|E_R|\ge\delta_0=\frac{3K}{16\pi C_W^3}.
\]
Using π<22/7, a rational lower bound is
\[
\boxed{\delta_{\rm lo}=\frac{21K}{352C_W^3}.}
\]
For a growth exponent \(0<\alpha<2\kappa\), set \(\beta=\kappa-\alpha/2>0\) and \(R_n=R_*e^{\alpha nP}\). On the shifted phase set \(E_n+nP\),
\[
\|W(s)\|_{L^3(A_n)}^3>\frac{K\alpha n}{4}.
\]
The similarity-variable stability estimate gives the annular error
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_*e^{-\beta nP},\qquad
C_*^6=C_e^6(4\pi/3)R_*^3.
\]
The desired half-profile inequality is equivalent to
\[
C_*^6e^{-6\beta nP}\le\frac{K^2\alpha^2n^2}{1024}.
\tag{1}
\]

## 2. A rational sufficient condition

Use \(e^{-x}\le(1+x)^{-1}\) and \(4\pi/3<88/21\). It is sufficient for (1) that
\[
\boxed{
1024\,C_e^6\frac{88}{21}R_*^3
\le K^2\alpha^2n^2(1+6\beta Pn).
}
\tag{2}
\]
The right side is strictly increasing for n≥1. Therefore the smallest positive integer satisfying (2) is a certified onset index for the annular error estimate.

Also require \(nP\ge s_0\), so the stability estimate applies throughout the shifted period. The final onset index is
\[
n_0=\min\left\{n\in\mathbb N:
n\ge\left\lceil\frac{s_0}{P}\right\rceil,\ 
1024\,C_e^6\frac{88}{21}R_*^3
\le K^2\alpha^2n^2(1+6\beta Pn)
\right\}.
\]
An exact-rational checker can find n0 by monotone doubling and binary search, with no floating-point logarithms or exponentials.

## 3. Explicit physical L3 lower bound

For every integer n≥n0 and every s in the shifted phase set,
\[
\boxed{
\|U(s)\|_{L^3(A_n)}^3
\ge\frac{K\alpha n}{32}.
}
\]
The physical L3 norm is invariant under Navier–Stokes scaling, so the same lower bound holds for u(t) on the corresponding physical annulus. The phase set has similarity-time measure at least δ_lo in each interval [nP,(n+1)P]. Under \(t=1-e^{-s}\), its physical-time measure is at least
\[
e^{-(n+1)P}\delta_{\rm lo}.
\]
Thus the construction yields a quantitative sequence of geometrically shrinking physical-time windows, each containing a set of times of explicitly bounded positive measure on which the critical L3 norm grows at least like n^(1/3).

## 4. Exact input contract and evidence boundary

The checker accepts one-sided rational enclosures:
- K lower bound; C_W upper bound;
- P lower bound; R_* upper bound;
- C_e upper bound; κ lower bound; s0 lower bound;
- growth exponent α with 0<α<2κ.

These values must come from independently verified profile and stability estimates. The checker only propagates rational inequalities. It does not validate the profile-tail theorem, the numerical profile certificate, the stability estimate, or existence of the physical solution.

**Classification:** explicit quantitative corollary; no independent blow-up theorem claimed.


## 5. Optimize the radius-growth exponent

The onset can be minimized over all admissible \(0<\alpha<2\kappa\), rather
than requiring the caller to guess \(\alpha\). Write
\[
C_{\rm req}=1024\frac{88}{21}C_e^6R_*^3,\qquad
A_n=1+6\kappa Pn.
\]
For a fixed period index \(n\), the right side of (2) is
\[
F_n(\alpha)=K^2n^2\alpha^2(A_n-3Pn\alpha).
\]
Its derivative is
\[
F_n'(\alpha)=K^2n^2\alpha(2A_n-9Pn\alpha).
\]
The unconstrained maximizer is
\[
\alpha_*(n)=\frac{2A_n}{9Pn}.
\]
It lies in the admissible interval exactly when \(3\kappa Pn>1\).
Consequently the supremum over \(0<\alpha<2\kappa\) is
\[
G(n)=
\begin{cases}
4K^2\kappa^2n^2,&3\kappa Pn\le1,\\[2mm]
\displaystyle\frac{4K^2(1+6\kappa Pn)^3}{243P^2},
&3\kappa Pn>1.
\end{cases}
\]
In the first regime the supremum is at the excluded endpoint
\(\alpha=2\kappa\), so feasibility requires \(G(n)>C_{\rm req}\).
In the second regime the interior maximizer is admissible, so
\(G(n)\ge C_{\rm req}\) suffices. The two formulas agree at
\(3\kappa Pn=1\), and \(G(n)\) is increasing.

Thus the globally earliest admissible period is the smallest integer
\[
n_{\rm opt}\ge\max\{1,\lceil s_0/P\rceil\}
\]
satisfying the appropriate strict/non-strict comparison above. It can be
found by monotone doubling and binary search using rational arithmetic.

An exact rational exponent is then selected:
- If \(3\kappa Pn_{\rm opt}>1\), take
  \(\alpha=\alpha_*(n_{\rm opt})\).
- Otherwise set
  \(\Delta=G(n_{\rm opt})-C_{\rm req}>0\),
  \(A=A_{n_{\rm opt}}\), and
  \[
  \epsilon=\frac{\Delta}
  {8K^2\kappa A n_{\rm opt}^2},\qquad
  \alpha=2\kappa-\epsilon.
  \]
  Since \(\Delta\le4K^2\kappa^2n_{\rm opt}^2\), we have
  \(0<\epsilon\le\kappa/(2A)<2\kappa\). In the boundary regime,
  \(0\le F_n'(\alpha)\le4K^2\kappa A n^2\) for
  \(0\le\alpha\le2\kappa\). The mean-value theorem therefore bounds the
  loss from the supremum by at most \(\Delta/2\), so the selected rational
  \(\alpha<2\kappa\) still satisfies (2).

For this fixed selected \(\alpha\), the right side of (2) increases with
every later integer \(n\), so the onset remains valid for all
\(n\ge n_{\rm opt}\). The exact-rational checker now implements this
global optimization, returns the chosen \(\alpha\) and \(\beta\), and
cross-checks the result against the original fixed-\(\alpha\) onset
search. This minimizes the onset of the sufficient annular comparison;
it does not improve or replace the profile-existence or stability
hypotheses.
