# Weighted-drift criterion for DSS vorticity time regularity

Date: 2026-12-06  
Status: conditional profile lemma; not a DSS existence result or blow-up theorem.

## Theorem

Let W(s,y) be a smooth divergence-free similarity profile on one phase period (0,P), with Omega=curl W and orthogonal spatial monodromy at the endpoints. Suppose
[
\Omega\in L^\infty_sL^2_y\cap L^2_sH^1_y,
\qquad
W\in L^\infty_sL^6_y,
\qquad
\nabla W\in L^\infty_sL^2_y.
]
Assume the exact vorticity profile equation can be written
[
\partial_s\Omega
+\operatorname{div}(W\otimes\Omega)
-(\Omega\cdot\nabla)W
-\nu\Delta\Omega
+b(s,y)\cdot\nabla\Omega
+C(s,y)\Omega=0,
]
where the drift coefficient satisfies |b(s,y)|<=c_b(1+|y|), the matrix coefficient C is bounded, and
[
(1+|y|)\nabla\Omega\in L^2((0,P)\times\mathbb R^3).
]
Then
[
\partial_s\Omega\in L^2(0,P;H^{-1}(\mathbb R^3)).
]
Consequently, the integrated Hilbert-triple spectral-tail theorem applies: the vorticity has uniformly tight high-frequency L2 tails over the full similarity phase, without assuming a uniform-in-phase H1 bound on Omega.

## Proof of the H^-1 time derivative

Interpolation between Omega in L-infinity L2 and L2 H1 gives Omega in L2 L3. The transport product satisfies
[
\|W\otimes\Omega\|_{L^2_sL^2_y}
\le \|W\|_{L^\infty_sL^6_y}
\|\Omega\|_{L^2_sL^3_y}<\infty,
]
so its divergence belongs to L2_s H^-1_y.

The stretching term satisfies
[
\|(\Omega\cdot\nabla)W\|_{L^2_sL^{6/5}_y}
\le \|\Omega\|_{L^2_sL^3_y}
\|\nabla W\|_{L^\infty_sL^2_y}<\infty.
]
Since L^{6/5}(R3) embeds continuously into H^-1(R3), this term is in L2_s H^-1_y.

The diffusion term is in L2_s H^-1_y because
[
\|\Delta\Omega\|_{H^{-1}}\le\|\nabla\Omega\|_2
]
and Omega belongs to L2_s H1_y.

The drift is an L2 vector field:
[
\|b\cdot\nabla\Omega\|_{L^2_{s,y}}
\le c_b\|(1+|y|)\nabla\Omega\|_{L^2_{s,y}}<\infty.
]
The bounded matrix term C Omega is also L2_sL2_y. Every term other than partial_s Omega is therefore in L2_s H^-1_y, proving the claim.

## Why this weakens the previous DSS input

A pointwise envelope |D²W(s,y)|<=C(1+|y|)^-3 implies |∇Omega|<=C(1+|y|)^-3. It therefore implies the weighted condition above, since
[
\int_{|y|>1}(1+|y|)^2|\nabla\Omega|^2dy
\lesssim\int_1^\infty r^2r^2r^{-6}dr
=\int_1^\infty r^{-2}dr<\infty.
]
The new hypothesis asks only for the weighted derivative in spacetime L2, not a pointwise-in-phase decay envelope. It is therefore a weaker sufficient condition for controlling the linear similarity drift in H^-1.

The ordinary spatial vorticity energy and Sobolev estimates handle transport, stretching and diffusion. The only extra DSS-specific input isolated here is the weighted drift integrability.

## Monodromy

If the endpoint identification is an orthogonal rotation, use rotation-invariant Fourier annuli in the integrated Hilbert-triple theorem. Rotations commute with the Laplacian spectral projections and preserve the L2, H1 and H^-1 norms, so the periodic Hilbert-space argument descends to the twisted phase loop.

## Limitations and proof obligations

- The exact similarity-vorticity equation must be derived from the chosen DSS convention, including the signs and coefficients of b and C.
- The weighted condition (1+|y|)∇Omega in L2_sL2_y must be proved for the candidate profile; it is not implied by the Leray energy inequality.
- The transport and stretching bounds require the displayed uniform L6 and L2 bounds on W and ∇W.
- This yields conditional high-frequency compactness only. It does not prove physical-space tail tightness, profile existence, certificate validity, or finite-time blow-up.
