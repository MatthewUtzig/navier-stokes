# Two-term renormalized cutoff-energy asymptotics

**Date:** 2026-12-05
**Status:** conditional asymptotic lemma; no profile existence or blow-up conclusion.
**Depends on:** `CUTOFF_PROFILE_ENERGY_IDENTITY.md`, Sections 5 and 8.

## 1. Setup

Let \(\chi\in C_c^\infty([0,\infty))\) be radial, equal to one on \([0,1]\), and zero on \([2,\infty)\). Define
\[
h(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho)
       =(\rho\chi(\rho)^2)'.
\]
Then \(h=1\) on \([0,1]\), \(h=0\) on \([2,\infty)\), and
\[
\int_0^2 h(\rho)\,d\rho=0.
\]

For a profile \(W(s,r\theta)\), the combined cutoff quantity from the localized energy identity is
\[
\mathcal R_R(s)=E_R(s)+D_R(s)
=\int_{S^2}\int_0^{2R}r^2|W(s,r\theta)|^2h(r/R)\,dr\,d\theta.
\]
The homogeneous leading tail \(r^{-1}A(s,\theta)\) contributes zero to this expression at order \(R\).

## 2. Two-term expansion

Assume, uniformly in \(s\) over a compact interval and in \(\theta\in S^2\), that for \(r\ge r_0\)
\[
W(s,r\theta)=r^{-1}A(s,\theta)
+r^{-1-\delta}B(s,\theta)+o(r^{-1-\delta}),
\qquad 0<\delta<1,
\]
where \(A,B\) are bounded and the remainder is uniform in the stated variables. Assume also that the contribution from \(r\le r_0\) to \(\mathcal R_R\) is uniformly bounded. These hypotheses imply
\[
r^2|W|^2=|A|^2+2r^{-\delta}A\cdot B+o(r^{-\delta})
\]
uniformly on the far field.

The \(|A|^2\) term integrates to zero over \(0\le r\le 2R\) because \(\int_0^2h=0\), up to the bounded interior replacement where the asymptotic expansion is not assumed. For the cross term,
\[
\begin{aligned}
\int_{r_0}^{2R}r^{-\delta}h(r/R)\,dr
&=R^{1-\delta}\int_{r_0/R}^{2}\rho^{-\delta}h(\rho)\,d\rho\\
&=R^{1-\delta}\left[
\delta\int_0^2\rho^{-\delta}\chi(\rho)^2\,d\rho+o(1)
\right].
\end{aligned}
\]
The last equality is integration by parts using \(h=(\rho\chi^2)'\); the lower boundary term vanishes because \(0<\delta<1\).

Consequently, provided the uniform little-o remainder is strong enough to integrate as \(o(R^{1-\delta})\),
\[
\boxed{
\mathcal R_R(s)=
2\delta R^{1-\delta}
\left(\int_0^2\rho^{-\delta}\chi(\rho)^2\,d\rho\right)
\left(\int_{S^2}A(s,\theta)\cdot B(s,\theta)\,d\theta\right)
+o(R^{1-\delta}).
}
\]

## 3. Interpretation

The first nonzero renormalized cutoff term is generally sublinear, of order \(R^{1-\delta}\), and its sign is determined by the angular cross-correlation \(\int_{S^2}A\cdot B\). There is no universal sign. In particular:

- If the angular cross-correlation is positive, the leading remainder is positive.
- If it is negative, the leading remainder is negative.
- If it vanishes, the next asymptotic term must be computed.
- If \(\delta\ge1\), the displayed scaling and integration-by-parts argument must be replaced: the radial integral is logarithmic at \(\delta=1\) and bounded at leading order for \(\delta>1\), subject to the corresponding remainder assumptions.

This is a necessary asymptotic diagnostic for a candidate profile, not a contradiction and not an existence theorem. It shows why the leading homogeneous cancellation alone does not determine the renormalized energy balance.

## 4. Proof obligations before applying to a candidate profile

1. Establish the two-term expansion from the actual profile equations or certificate, not by fitting a finite numerical range.
2. Prove uniformity in similarity time and angle.
3. Control the squared remainder in the radial integral strongly enough to obtain \(o(R^{1-\delta})\).
4. Justify the bounded interior contribution and any period average.
5. Compare the coefficient with the other terms in the exact localized energy identity.
6. Do not infer a contradiction unless all terms and signs are controlled.

## 5. Reproducibility

Run `python3 research/check_two_term_remainder.py`. The script verifies the integration-by-parts identity for the radial coefficient at rational test exponents and checks positivity of the coefficient for the chosen cutoff. It is an algebraic check only; it does not validate a Navier–Stokes profile.
