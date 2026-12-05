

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


The sharp Hessian constant \(C_H=76\sqrt{37}(37/38)^{18}<287\) is now established exactly. This improves the tail error budget but does not remove the outstanding need for certified coefficient-field Sobolev norms and a finite interval-enclosed stress sum.


## Finite-energy cutoff pressure matching — remaining assumptions

The interior pressure correction is now bounded by \(O(R^{-2})\), with gradient \(O(R^{-3})\), provided the exact profile and its divergence-free cutoff satisfy the stated pointwise \(1/r\) envelopes and agree inside \(B_R\). The remaining tasks are to verify those envelope constants for the actual DSS profile/cutoff construction, derive uniformity over the similarity period, and insert the pressure-gradient error into the nonlinear stability estimates. The lemma alone does not imply that the profile-to-blowup perturbation closes.
