# Sharp discrete-spectrum lower bound for DSS tail localization

**Date:** 2026-12-05 20:47 UTC  
**Parent:** `DSS_TAIL_SPECTRAL_CUTOFF_ENERGY_ENVELOPE_20261205.md`  
**Status:** exact conditional inequality; no actual profile coefficients or blow-up conclusion.

## 1. Setup

Write the mean-zero radial coefficient as
\[
A_r(\omega)=\sum_{\ell\geq1,m}a_{\ell m}Y_{\ell m}(\omega),
\qquad \lambda_\ell=\ell(\ell+1).
\]
Set
\[
M^2=\sum_{\ell,m}|a_{\ell m}|^2,\qquad
Q=\sum_{\ell,m}\lambda_\ell|a_{\ell m}|^2,
\qquad
S=\sum_{\ell,m}\frac{|a_{\ell m}|^2}{\lambda_\ell}.
\]
Assume \(0<M,Q<\infty\). The parent quintic-cutoff identity is
\[
R\|\nabla z_R^{lead}\|_2^2=40S+\frac{10}{7}M^2.
\]

## 2. The discrete spectral interpolation theorem

Let \(\mu=Q/M^2\). Choose \(k\geq1\) so that
\[
\lambda_k=k(k+1)\leq\mu\leq\lambda_{k+1}=(k+1)(k+2).
\]
Define the chord
\[
\mathcal L_k(\mu)=
\frac{\lambda_{k+1}-\mu}{\lambda_{k+1}-\lambda_k}\frac1{\lambda_k}
+
\frac{\mu-\lambda_k}{\lambda_{k+1}-\lambda_k}\frac1{\lambda_{k+1}}.
\]
Then
\[
\boxed{S\geq M^2\mathcal L_k(\mu).}
\]
Consequently,
\[
\boxed{
\|\nabla z_R^{lead}\|_2^2
\geq\frac{M^2}{R}
\left(40\mathcal L_k(Q/M^2)+\frac{10}{7}\right).
}
\]

This is a sharp discrete-spectrum refinement of the Cauchy–Schwarz bound
\(S\geq M^4/Q=M^2/\mu\). Since \(1/x\) is strictly convex, its chord between adjacent allowed eigenvalues lies strictly above \(1/\mu\) for interior \(\mu\); the new bound is strictly stronger except when \(\mu\) itself is an eigenvalue.

## 3. Proof

Define \(g\) on \([2,\infty)\) by linear interpolation of the values
\(g(\lambda_\ell)=1/\lambda_\ell\) on the discrete spectrum. On
\([\lambda_k,\lambda_{k+1}]\), its slope is
\[
\frac{1/\lambda_{k+1}-1/\lambda_k}
{\lambda_{k+1}-\lambda_k}
=-\frac1{\lambda_k\lambda_{k+1}}.
\]
These slopes increase with \(k\), so \(g\) is convex. Let
\(p_{\ell m}=|a_{\ell m}|^2/M^2\); these are nonnegative and sum to one.
Because \(g(\lambda_\ell)=1/\lambda_\ell\), Jensen gives
\[
\frac{S}{M^2}
=\sum_{\ell,m}p_{\ell m}g(\lambda_\ell)
\geq g\left(\sum_{\ell,m}p_{\ell m}\lambda_\ell\right)
=g(\mu)=\mathcal L_k(\mu).
\]
The finite-moment assumptions justify Jensen for this countable probability distribution (or by truncation and passage to the limit).

Sharpness: if \(\mu\) is strictly between \(\lambda_k\) and
\(\lambda_{k+1}\), place the spectral mass in those two adjacent degrees
with proportions
\[
p_k=\frac{\lambda_{k+1}-\mu}{\lambda_{k+1}-\lambda_k},\qquad
p_{k+1}=\frac{\mu-\lambda_k}{\lambda_{k+1}-\lambda_k}.
\]
This realizes the chord exactly. At an endpoint, a single degree realizes equality.

## 4. Relation to the earlier interpolation estimate

The previous estimate follows directly from Cauchy–Schwarz:
\[
S\geq M^4/Q=M^2/\mu.
\]
The discrete chord is the exact lower convex envelope of the function
\(1/\lambda\) restricted to the allowed spherical-harmonic eigenvalues.
Thus it uses the discrete spectrum, not merely the continuous convexity
bound. It also gives a sharp answer when the angular second moment \(Q\)
is known exactly.

If only \(Q\leq Q_{max}\) is known, the earlier Cauchy–Schwarz estimate
with \(Q_{max}\) remains directly usable. The discrete theorem as stated
requires the actual value of \(Q\), or a separate optimization over its
permitted interval.

## 5. Scope and limitations

This is a sharp spectral inequality conditional on the parent cutoff identity.
It does not provide \(M\), \(Q\), or the coefficients for the claimed
discretely self-similar profile. It does not control the faster-decaying
remainder, prove that the cutoff lies in a stability neighborhood, verify
a numerical certificate, or establish a Navier–Stokes singularity.

## 6. Reproduction

Run:
```sh
python3 -B -W error research/check_dss_discrete_spectral_envelope.py
```
The checker uses exact rational arithmetic and finite-support spectra.
It validates the interpolation formula, Jensen lower bound, sharp adjacent
two-degree mixtures, strict improvement over Cauchy–Schwarz at non-eigenvalue
means, and endpoint equality. It is an algebraic regression, not a PDE proof.
