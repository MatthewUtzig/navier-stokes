# Gauge-normalized pressure cutoff and the global-tail requirement

Date: 2026-12-06
Status: exact gauge identity; pressure bound conditional on global product control.

## 1. Remove the arbitrary pressure constant

Let A_t be a connected annulus containing supp ∇χ, and define c(t)=average_A Q(t,x). Since c depends only on time, replacing q=χQ by q₀=χ(Q−c(t)) yields the exact cutoff equation with the pressure commutator (Q−c)∇χ. This is invariant under Q↦Q+a(t): both Q−c and the normalized local pressure are unchanged.

## 2. A sufficient global pressure estimate

Suppose Q is the canonical whole-space double-Riesz pressure Q=R_iR_j F_ij with a fixed decaying gauge and F∈L^p(R³), 1<p<∞. Calderón–Zygmund boundedness gives ||Q||_Lp(R³)≤C_p||F||_Lp(R³). For a finite-measure annulus A,

||Q−(Q)_A||_Lp(A)≤2||Q||_Lp(A)≤2C_p||F||_Lp(R³).

Therefore ||(Q−(Q)_A)∇χ_R||_Lp(A_R)≤C_p||∇χ_R||∞||F||_Lp(R³). For a standard radius-R cutoff, ||∇χ_R||∞=O(R⁻¹). This sufficient estimate requires the full tensor F to be globally in L^p and the canonical pressure representation/gauge to be justified.

## 3. Why this does not close the DSS argument

For F=E⊗U+W⊗E, L² tracking of E alone does not imply the needed global product integrability. If F is controlled only locally, Q has a harmonic component on the cutoff annulus whose oscillation depends on exterior data. A purely local Calderón–Zygmund estimate cannot discard that harmonic component.

The gauge issue is now separated from the real analytic gap: gauge normalization removes arbitrary spatial constants; global CZ controls pressure if the complete nonlinear tensor has global L^p control; otherwise the harmonic/exterior pressure oscillation must be bounded independently.

## 4. Next decisive estimate

Prove or disprove, under the exact DSS hypotheses, a uniform phase-translated global L^p bound for E⊗U+W⊗E, or derive a sharp exterior harmonic-pressure bound from the profile tails. If the needed norm is equivalent to the desired H¹ tracking conclusion, record the route as circular.

No profile existence, maximal-regularity theorem, certificate validation, or blow-up result is claimed.
