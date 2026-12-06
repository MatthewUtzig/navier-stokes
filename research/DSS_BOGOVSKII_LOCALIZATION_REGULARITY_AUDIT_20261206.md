# Bogovskii correction audit for localized DSS error fields

Date: 2026-12-06  
Status: exact divergence identity; regularity transfer conditional.

## 1. Setup

Let Ω be a bounded Lipschitz domain on which a Bogovskii right inverse is available (for example, a bounded domain star-shaped with respect to a ball). Let χ∈C_c^∞(Ω), E be divergence-free, and set Z₀=χE. Then
\[
g:=\operatorname{div}Z_0=\nabla\chi\cdot E.
\]
Because Z₀ has compact support in Ω,
\[
\int_\Omega g\,dx=\int_\Omega\operatorname{div}(\chi E)\,dx=0.
\]
Thus g has the compatibility condition required by the zero-mean Bogovskii operator.

## 2. Solenoidal correction

Let ℬ_Ω:L^p_0(Ω)→W^{1,p}_0(Ω)^3 satisfy div ℬ_Ω(g)=g. Define
\[
Z:=\chi E-\mathcal B_\Omega(\nabla\chi\cdot E).
\]
Then div Z=0 in Ω and Z has zero trace when the stated operator hypotheses hold. This is an exact way to construct a solenoidal localized field.

## 3. The price in the evolution equation

If χ is time-independent and ℬ_Ω is a fixed linear operator, then formally
\[
(\partial_t-\nu\Delta)Z
=(\partial_t-\nu\Delta)(\chi E)
-\mathcal B_\Omega(\nabla\chi\cdot\partial_tE)
+\nu\Delta\mathcal B_\Omega(\nabla\chi\cdot E).
\]
The first term has the pressure-aware cutoff identity in the companion note. The two additional terms are not free:
- The time derivative requires a justified mapping of the time derivative of E into the domain of ℬ_Ω.
- The Laplacian of ℬ_Ω(g) costs one further spatial derivative beyond the basic W^{1,p} Bogovskii bound unless it is interpreted in a weaker space and estimated there.
- If Ω or χ depends on similarity time, extra operator/cutoff commutators appear.

The standard W^{1,p} estimate for ℬ_Ω(g) does not by itself provide a parabolic maximal-regularity estimate for these terms.

## 4. Exactness versus regularity

The correction removes the divergence defect but does not remove the pressure/localization difficulty. In particular, the formal equation above must not be used at low regularity until the time derivative and Laplacian terms are defined in compatible Banach spaces and the relevant operator bounds are proved.

A valid route must specify:
1. the domain Ω and its uniform geometric constants;
2. the exponent p and the time-space class of g;
3. boundedness of ℬ_Ω in the spatial regularity scale used;
4. a legitimate estimate for ∂tℬ_Ω(g) and Δℬ_Ω(g);
5. uniformity as the cutoff radius grows, if a whole-space conclusion is sought.

## 5. Research consequence

This isolates the next obstruction after the pressure-aware cutoff identity: the natural Bogovskii repair restores solenoidality algebraically, but its evolution equation introduces derivative terms that are not controlled by L² tracking alone. Any proof claiming a localized divergence-free Stokes estimate must explicitly pay this regularity cost or use a different pressure/solenoidal localization strategy.

No profile existence, certificate validation, or blow-up result is claimed.
