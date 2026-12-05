# Angular-regularity lower bound for DSS tail localization cost

**Date:** 2026-12-05 20:2x UTC  
**Parent:** `DSS_TAIL_SPECTRAL_CUTOFF_ENERGY_ENVELOPE_20261205.md`  
**Status:** exact conditional inequality for the explicit leading-tail correction; not a profile-existence or blow-up result.

## 1. Setup

Let
[
A_r(\omega)=\sum_{\ell\geq1}\sum_m a_{\ell m}Y_{\ell m}(\omega),
\qquad \lambda_\ell=\ell(\ell+1),
]
be a mean-zero radial coefficient, with orthonormal spherical harmonics. Define
[
M^2=\|A_r\|_{L^2(S^2)}^2=\sum_{\ell,m}|a_{\ell m}|^2,
\quad
Q=\|\nabla_{S^2}A_r\|_2^2
=\sum_{\ell,m}\lambda_\ell|a_{\ell m}|^2.
]
Assume (0<M,Q<\infty).

For the quintic cutoff correction, the exact parent identity is
[
R\|\nabla z_R^{lead}\|_2^2
=40\sum_{\ell,m}\frac{|a_{\ell m}|^2}{\lambda_\ell}
+\frac{10}{7}M^2.
]

## 2. Interpolation lower bound

By Cauchy–Schwarz,
[
M^2
=\sum_{\ell,m}
\left(\frac{|a_{\ell m}|}{\sqrt{\lambda_\ell}}\right)
\left(\sqrt{\lambda_\ell}|a_{\ell m}|\right)
\leq
\left(\sum_{\ell,m}\frac{|a_{\ell m}|^2}{\lambda_\ell}\right)^{1/2}
Q^{1/2}.
]
Therefore
[
\sum_{\ell,m}\frac{|a_{\ell m}|^2}{\lambda_\ell}
\geq\frac{M^4}{Q}.
]
Substitution gives the data-conditioned estimate
[
\boxed{
\|\nabla z_R^{lead}\|_2^2
\geq\frac1R\left(40\frac{M^4}{Q}+\frac{10}{7}M^2\right).
}
]
This supplements the coefficient-free lower envelope (10M^2/(7R)). It is strictly stronger whenever (M>0) and (Q<\infty).

Equality in the interpolation step holds exactly when all nonzero harmonic coefficients have the same eigenvalue (lambda_\ell), i.e. the angular data are supported in a single degree. Thus the constant 40 is sharp for every single-degree profile. For mixtures of degrees the inequality is generally strict.

## 3. Interpretation

If independent analysis supplies an upper bound (Q\leq Q_{max}), then
[
\|\nabla z_R^{lead}\|_2^2
\geq\frac1R\left(40\frac{M^4}{Q_{max}}+\frac{10}{7}M^2\right).
]
This is a lower bound on the unavoidable leading-tail localization cost from only the angular L2 mass and an angular-derivative budget. It complements the existing upper bound, which uses the degree-one extremizer and the L2 mass alone.

The estimate does not provide (M) or (Q_{max}) for the actual candidate profile. It does not control the faster-decaying remainder, establish the stability threshold, or verify any numerical certificate.

## 4. Exact-rational regression

Run:
```sh
python3 -B -W error research/check_dss_tail_angular_regularization_bound.py
```

The checker verifies the inequality on rational finite spectra, exact equality for single-degree data, strictness for a two-degree mixture, and the monotonic effect of an upper bound on Q. It is an algebraic regression, not a PDE verification.
