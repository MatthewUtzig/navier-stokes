# Research session: explicit DSS strain-Sobolev obstruction

**Date:** 2026-12-05  
**Branch:** `research/explicit-sobolev-strain-profile-audit-20261205`  
**Status:** conditional necessary estimate; algebraic regression passed. No profile or blow-up certified.

## Result

For a smooth, nonzero, unforced three-dimensional discretely self-similar profile satisfying the polynomial-tail bounds in `lean/README.md`, the Betchov identity and sharp trace-free strain cubic inequality combine with the sharp ℝ³ Sobolev inequality to give

`max_s ||grad W(s)||_2 >= 3 sqrt(6) pi nu^(3/4)`.

This improves the earlier direct `grad W` interpolation threshold `sqrt(2) pi nu^(3/4)` by the exact factor `3 sqrt(3)`. It is a necessary amplitude condition only.

## Derivation audited

1. Rechecked the pointwise gradient-enstrophy identity under the formal polynomial tails and the periodic orthogonal return map.
2. Rechecked the matrix contraction
   `N = <A^T, A^T A>_F = tr(A^T A^2)`, with `A_ij = partial_j W_i`.
3. Rechecked the Betchov relation `N = (4/3) integral tr(S^3)` using the curl identity and vanishing boundary flux.
4. Rechecked the exact factorization for trace-free symmetric `3 x 3` matrices:
   `|S|^6 - 6(tr(S^3))^2 = 2(a-b)^2(2a+b)^2(a+2b)^2`.
5. Rechecked the divergence-free norm identities `||S||_2^2 = ||grad W||_2^2/2` and `||grad S||_2^2 = ||Delta W||_2^2/2`.
6. Rechecked the Sobolev/interpolation coefficient and the one-variable minimizer `r^2 = 3/(4 nu)`.

## Regression

Run:

```bash
python3 -B research/check_explicit_sobolev_strain_profile_threshold.py
```

Observed result: 6,561 exact trace-free matrix identities passed; the cubic factorization and sharp eigenvalue case passed; 218 divergence-free Fourier-mode norm identities passed; constant and optimizer reductions passed. The earlier direct-amplitude checker also passed.

## Limits

The regression checks algebra only. It does not prove the analytic Sobolev theorem, the PDE cutoff identities, the missing Appendix B interval certificate, existence of the DSS profile, or matching to smooth finite-energy initial data. The constant is explicit, not claimed optimal under the symmetric-gradient compatibility constraint. The next mathematical target is a sharper Korn-Sobolev inequality for trace-free symmetric gradients.

