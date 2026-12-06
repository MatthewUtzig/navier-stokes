

## Highest-priority new gap — complete order-19 pressure projection

The first D19/Floquet-allowed mean pressure resonance is (k,ell,m,n)=(19,39,±38,0). A model divergence-free poloidal pair at a=9,b=10 has a nonzero exact vector pressure-source coefficient, so symmetry and incompressibility alone do not force cancellation.

Outstanding work:
1. Recover the exact profile coefficient fields F_9 and F_10 from the authors' certificate or reconstruct them.
2. Extract the (ell,m,n)=(19,19,1) and (20,19,-1) poloidal projections.
3. Compute every contribution to the complete order-k=19 source projection, including all pairs a+b=19, all allowed harmonics, pressure/constraint corrections, and D19 partners.
4. Determine whether the complete resonant projection is nonzero or cancels.
5. If nonzero, certify the logarithmic pressure coefficient; if zero, identify the exact cancellation and advance to the next allowed order.

The model-pair calculation is not evidence that the actual profile has nonzero amplitudes in those modes.


## New exact representation — complete order-19 stress moment

For every opposite log-periodic Fourier pair and radial split (a+b=19), the resonant ((L,m,n)=(39,38,0)) pressure coefficient can be computed from the stress-Hessian moment rather than the differentiated source:

\[
\mathcal R_{39,38}^{(0)}=\sum_{a+b=19}\sum_{n\in\mathbb Z}\int_{S^2}F_{a,n,j}F_{b,-n,i}\,\partial_i\partial_j\overline{H_{39,38}}\,d\omega,
\]
with the D19/screw angular selection imposed. This is an exact coefficient functional, not a nonvanishing result.

Remaining obligations: recover the exact profile coefficient fields for every contributing radial/Fourier/angular mode; evaluate the complete sum with certified truncation and exterior-tail bounds; determine whether cancellations occur; certify the resulting pressure logarithm. The single (9,10) model pair does not establish that the actual profile has those amplitudes.


## Spectral-tail certificate requirements for the D19 stress moment

The sharp Hessian constant is
\[
C_H^\sharp=76\sqrt{37}\left(\frac{37}{38}\right)^{18}<287.
\]
The bilinear high-high refinement gives an angular error of \(O(N^{-2\alpha})\) when both factors have \(L^2_sH^\alpha_\omega\) bounds, and a Fourier error of \(O(M^{-2\alpha})\) when both opposite-frequency factors have \(H^\alpha_sL^2_\omega\) bounds. Retain the previous one-sided Fourier estimate if only one factor's time Sobolev norm is certified.

To turn the sharper bound into a certificate, the remaining requirements are:

1. Obtain certified \(L^2_sH^\alpha_\omega\) bounds for every radial coefficient field \(F_a\), \(a=0,\ldots,19\), including all poloidal and toroidal components.
2. Obtain certified \(H^\alpha_sL^2_\omega\) bounds for the same fields if using the symmetric high-high Fourier estimate.
3. Evaluate the finite ordered stress sum \(\mathcal R_{N,M}\) with outward-rounded interval arithmetic.
4. Prove the complete selected tail bound \(E_{N,M}\) is smaller than the certified modulus (or real-part margin) of the finite sum.

Until these coefficient norms and the finite sum are certified, the D19 stress resonance remains undetermined for the exact profile.


The truncation estimate is component-agnostic and must be applied to the complete poloidal/toroidal coefficient fields. In particular, retain the P-P, T-T, and mixed P-T/T-P sectors identified in \`DSS_D19_VECTOR_TYPE_PRESSURE_COUPLINGS_20261205.md\`; no sector may be discarded on a parity assumption alone. The required Sobolev norms must bound their combined full-vector coefficients (or provide separate certified norms for each sector and sum the resulting errors).


## Exact radial-pair symmetry reduction for the D19 stress coefficient (2026-12-06)

The Hessian kernel in the order-19 stress-multipole formula is symmetric. Therefore the ordered terms \((a,19-a,n)\) and \((19-a,a,-n)\) are identical. For odd total order 19,
\[
\mathcal R_{19}=2\sum_{a=0}^{9}\sum_n B_{a,19-a,n}.
\]
The twenty ordered radial splits reduce to ten independent unordered contractions. This does not remove any of the twenty coefficient fields, angular/time modes, or P-P/T-T/P-T/T-P sectors. Use symmetric Fourier cutoffs. The real-source spherical-harmonic conjugacy also makes the \(M=-38\) target the conjugate of \(M=38\), so only one target sign needs an independent nonvanishing certificate.

Remaining obligations are unchanged: recover all actual profile coefficient fields, evaluate the complete ten-pair sum with all allowed modes and pressure/constraint corrections, certify the spectral tails, and determine whether the exact coefficient is nonzero. See DSS_D19_RADIAL_SPLIT_SYMMETRY_REDUCTION_20261206.md and check_dss_d19_radial_split_symmetry.py.


## 2026-12-06 — D19 divergence-free angular-tail sharpness

The uniform degree-37 partner shift cannot be reduced to 36 using only the Hessian selection rule, D19/Floquet symmetry, and divergence-free constraints. An exact poloidal witness at radial orders 9 and 10 has a nonzero high-tail degree-40-by-degree-3 interaction at cutoff \(N=39\); the degree-40-by-degree-1 term vanishes. The complete four-term vector contraction is also nonzero, and the entire high tail paired with the second full field equals the nonzero degree-40-by-degree-3 term.

This is a model sharpness result, not an actual-profile coefficient. The actual coefficient, profile enclosures, complete finite sum, and released/reproducible certificate remain outstanding. See DSS_D19_DIVERGENCE_FREE_ANGULAR_BAND_SHARPNESS_20261206.md and its exact-rational checker.


## 2026-12-06 — one-sided compressive-strain DSS shadowing

A conditional relative-energy refinement now controls perturbations by the most compressive eigenvalue of the comparison strain, \(\Lambda_-=\|(-\lambda_{\min}S_p)_+\|_\infty\), rather than a two-sided gradient norm. For trace-free strain, \(\Lambda_-\le\sqrt{2/3}\|S_p\|_F\), with a sharp constant. A finite-q interpolation/Young estimate is also available for \(\sigma_-\in L^q\), \(q>3/2\), with the \(q=3/2\) smallness endpoint and \(q=\infty\) direct endpoint.

Under a weak-strong relative-energy inequality and an \(L^2+H^{-1}\) residual split, this yields a finite-window energy/dissipation estimate. Physical-energy reweighting removes the universal similarity-drift exponent. The actual candidate profile's compressive-strain budget and residual decay remain unverified; this is not yet a profile-stability theorem. See NS07_S15_DSS_ENERGY_SHADOWING_20261206.md.
