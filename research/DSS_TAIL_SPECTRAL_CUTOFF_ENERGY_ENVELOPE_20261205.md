# Sharp Sobolev-envelope bounds for the DSS leading-tail cutoff cost
**Date:** 2026-12-05 20:05 UTC  
**Parent:** `DSS_HOMOGENEOUS_TAIL_EXPLICIT_ANGULAR_CORRECTION_20261205.md`  
**Status:** exact consequence of the spherical-harmonic cutoff identity; no actual profile coefficients assumed.

## 1. Starting identity

For a mean-zero radial coefficient
[
A_r(\omega)=\sum_{\ell\geq1}\sum_m a_{\ell m}Y_{\ell m}(\omega),
\quad \lambda_\ell=\ell(\ell+1),
]
the explicit angular correction for the quintic radial cutoff satisfies
[
R\|\nabla z_R^{lead}\|_2^2
=\sum_{\ell,m}\left(\frac{40}{\lambda_\ell}+\frac{10}{7}\right)|a_{\ell m}|^2.
]
This identity is the exact Bochner/spectral formula in the parent note.

## 2. Two-sided coefficient-free envelope

Since \(\lambda_\ell\geq2\) for every nonconstant spherical harmonic,
[
\frac{10}{7}\leq\frac{40}{\lambda_\ell}+\frac{10}{7}
\leq20+\frac{10}{7}=\frac{150}{7}.
]
Parseval therefore gives the sharp universal envelope
[
\boxed{
\frac{10}{7R}\|A_r\|_{L^2(S^2)}^2
\leq\|\nabla z_R^{lead}\|_2^2
\leq\frac{150}{7R}\|A_r\|_{L^2(S^2)}^2.
}
]
The upper constant is attained on degree one. The lower constant is an infimum approached by concentrating the angular energy in increasingly high degrees; it is not attained by any finite-degree nonzero expansion.

## 3. Refined negative-Sobolev form

Define the spectral negative Sobolev norm by
[
\|A_r\|_{H^{-1}_0(S^2)}^2
:=\sum_{\ell\geq1,m}\frac{|a_{\ell m}|^2}{\lambda_\ell}.
]
Then the exact cost is
[
\boxed{
R\|\nabla z_R^{lead}\|_2^2
=40\|A_r\|_{H^{-1}_0(S^2)}^2
+\frac{10}{7}\|A_r\|_2^2.
}
]
Thus the cutoff energy depends on both the L2 size and the low-angular-frequency content of the radial tail. The L2-only envelope is convenient but loses this spectral information.

## 4. Consequence for certified coefficient data

If the certificate supplies angular coefficients, the exact weighted sum should be evaluated directly. If only an L2 upper bound is available, the degree-one extremizer gives the safe bound
[
\|\nabla z_R^{lead}\|_2
\leq\sqrt{\frac{150}{7}}\,R^{-1/2}\|A_r\|_2.
]
This improves the previous opaque angular constant to a closed-form coefficient-free bound. It does not verify that the actual Alpöge–Buckmaster profile has the assumed expansion or decay, and it does not prove blow-up.

## 5. Reproducibility

Run:
```sh
python3 -B -W error research/check_dss_tail_spectral_envelope.py
```
The companion checker tests the exact rational spectral weights, degree-one equality in the upper bound, and finite-support coefficient arrays. It is an algebraic regression only.
