# Erratum: compact-core mass in the zero-trace DSS pressure tail estimate

**Date:** 2026-12-06  
**Parent:** `ZERO_TRACE_DSS_EXPLICIT_PRESSURE_TAIL_CLOSURE.md`  
**Classification:** rigorous correction of a conditional Calderón–Zygmund estimate; not a blow-up result.

## Gap

The parent estimate assumes
\[
|F(y)|\le C_0(1+|y|)^{-2},\qquad |\nabla F(y)|\le C_1(1+|y|)^{-3}
\]
only for \(|y|\ge R_0\). Its middle-region proof integrates the pointwise bound over the entire ball \(|y|\le 2R\), including \(|y|<R_0\), where the stated hypotheses provide no pointwise control. The displayed middle-region bound therefore omitted a compact-core term.

## Corrected estimate

Assume additionally that \(F\in L^1(B_{R_0})\), and define the finite core mass
\[
M_0=\int_{|y|<R_0}|F(y)|\,dy.
\]
For \(R=|x|\ge 2R_0\), split the principal-value integral into the same three regions.

- **Near field** \(|z|<R/2\): cancellation and the exterior gradient bound are unchanged, giving at most \(16\pi c_K C_1 R^{-2}\) per tensor component.
- **Middle field** \(|z|\ge R/2, |y|\le2R\): since \(|K(z)|\le8c_KR^{-3}\),
  \[
  \int_{|y|\le2R}|F(y)|dy
  \le M_0+4\pi C_0\int_{R_0}^{2R}\frac{r^2}{(1+r)^2}dr
  \le M_0+8\pi C_0R.
  \]
  Hence the contribution is at most
  \[
  8c_KM_0R^{-3}+64\pi c_KC_0R^{-2}.
  \]
- **Far field** \(|y|>2R\): unchanged, at most \(4\pi c_KC_0R^{-2}\).
- **Local delta term**: bounded by \(C_\delta C_0R^{-2}\), since \(x\) is in the exterior region.

Thus, after summing the finite tensor components,
\[
|q(x)|\le C\left[
(C_0+C_1+C_\delta C_0)R^{-2}+M_0R^{-3}
\right].
\]
Since \(R\ge2R_0\), this implies
\[
|q(x)|\le C\left(C_0+C_1+C_\delta C_0+\frac{M_0}{2R_0}\right)R^{-2}.
\]

The desired \(O(R^{-2})\) rate survives, but its constant must include a compact-core integrability quantity. Smoothness of the actual profile on compact sets supplies this local integrability; it must be stated as a hypothesis rather than inferred from exterior decay.

## Scope and remaining obligations

This repairs only the compact-core omission in the pressure-tail estimate. It does not derive the exterior bounds from the profile equation, eliminate a harmonic pressure component, establish a uniform similarity-time constant, or close the separate \(H^{-1}\) pressure-gradient bootstrap. The zero-trace DSS route remains conditional and does not establish a Navier–Stokes singularity.
