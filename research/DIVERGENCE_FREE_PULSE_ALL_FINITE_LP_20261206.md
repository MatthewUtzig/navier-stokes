# One divergence-free pulse field with every finite spacetime Lp norm but no uniform spatial tails

Date: 2026-12-06
Status: exact function-space counterexample; not a Navier–Stokes solution, profile, or blow-up result.

## Theorem

For every period P>0 there is a measurable field G:(0,P)×R³→R³ such that:

1. For each s<P, G(s,·) is smooth, compactly supported and divergence-free.
2. ||G||_{L∞(0,P;L²)}≤1 and ∇G∈L²((0,P)×R³).
3. For every finite p∈[2,∞), G∈Lᵖ((0,P)×R³).
4. For every finite R, sup_{s<P}∫_{|y|>R}|G(s,y)|²dy=1.
5. For every p>2 and every finite R, sup_{s<P}∫_{|y|>R}|G(s,y)|ᵖdy=∞.

The same field works simultaneously for all finite p. This strengthens constructions in which the pulse duration exponent is selected after p is fixed.

## Construction

Choose φ∈C_c∞(B(0,1)) with ψ₀=(∂₂φ,−∂₁φ,0) nonzero, and set ψ=ψ₀/||ψ₀||₂. Then div ψ=0 and ||ψ||₂=1. Let r_n=2^(−n), x_n=2^(n+2)e₁, and ℓ_n=c·2^(−n²), where c>0 is small enough that Σℓ_n<P. Choose pairwise disjoint intervals I_n⊂(0,P), of length ℓ_n, whose only accumulation point is P. Choose a_n∈C_c∞(I_n), 0≤a_n≤1, max a_n=1. Define

G(s,y)=Σ_{n≥1} a_n(s) r_n^(−3/2) ψ((y−x_n)/r_n).

At most one term is active at each s. The intervals are locally finite in (0,P), so every time slice is smooth and compactly supported. Divergence-free structure is preserved by translation and isotropic scaling.

## Norm calculation

On I_n, changing variables z=(y−x_n)/r_n gives

||G(s)||₂²=a_n(s)²,
||∇G(s)||₂²=a_n(s)² r_n^(−2)||∇ψ||₂²,
||G(s)||_p^p=a_n(s)^p r_n^(3−3p/2)||ψ||_p^p.

Consequently,

∫₀ᴾ||∇G(s)||₂²ds ≤ c||∇ψ||₂² Σ_n 2^(−n²+2n)<∞,

and for each fixed finite p≥2,

∫₀ᴾ||G(s)||_p^pds ≤ c||ψ||_p^p Σ_n 2^(−n²+n(3p/2−3))<∞.

The quadratic negative term −n² dominates every fixed linear coefficient n(3p/2−3); hence all finite p norms are finite for this one field, not merely one p at a time.

For any finite R, all sufficiently large supports x_n+r_n supp ψ lie outside B_R. At a phase s_n where a_n(s_n)=1,

∫_{|y|>R}|G(s_n,y)|²dy=1,

whereas for p>2,

∫_{|y|>R}|G(s_n,y)|^pdy=r_n^(3−3p/2)||ψ||_p^p→∞.

This proves the assertions.

## Interpretation and PDE boundary

Even divergence-free structure, smooth compactly supported spatial slices, finite L∞_sL²_y, finite L²_sḢ¹_y, and membership in every finite spacetime Lᵖ do not imply uniform-in-phase spatial-tail tightness. A DSS or similarity-profile argument cannot obtain such uniform tails from these function-space bounds alone.

The example deliberately has no asserted uniform time modulus at the accumulation phase P. A valid PDE upgrade must derive additional evolution information for the *same field* (for example, a suitable time modulus, pressure estimate, or profile stability estimate). Velocity continuity cannot be substituted for vorticity or strain continuity. This is a kinematic counterexample only: G is not asserted to solve Navier–Stokes or its induced pressure equation, and no blow-up result follows.
