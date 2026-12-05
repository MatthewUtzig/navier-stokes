# Session update — weak-profile enstrophy identity

**Date:** 2026-12-05

## Mathematical result

Extended the cutoff enstrophy identity to the weak profile class recorded in lean/README.md:
\[
W\in L^\infty_sL^6_y,\qquad
\nabla W\in L^\infty_sL^2_y,\qquad
\nabla^2W\in L^2_{s,y}.
\]
These bounds imply \(\omega\in L^\infty_sL^2_y\cap L^2_sH^1_y\), without pointwise decay.

The vorticity equation gives \(\partial_s\omega\in L^2_sH^{-1}_{loc}\). For each compact radial cutoff, Lions–Magenes gives a continuous local \(L^2\) trace and the time endpoint term cancels under the distributional period/relative-period condition. The cutoff errors vanish:
- drift: \(o(1)\) by the spacetime \(L^2\) tail of \(\omega\);
- transport: \(O(R^{-1})\), using \(W\in L^\infty L^6\) and \(\omega\in L^2L^{12/5}\);
- diffusion: \(O(\nu R^{-1})\), by Cauchy–Schwarz.

This proves the same averaged identity:
\[
\overline{T}=\nu\overline{D}+\frac14\overline{G}.
\]

The weak-class product bounds are checked explicitly. With \(N(W)=\int(W\cdot\nabla)W\cdot(-\Delta W)\), the velocity/vorticity sign remains \(N=-T\).

## Verification

- Exact interpolation parameters for L3, L4 and L12/5 checked with rational arithmetic.
- Spatial Hölder exponent sums checked for transport, stretching, H-minus-one forcing and cutoff flux.
- Re-ran the weak-profile exponent checker, smooth cutoff checker and O(3) Fourier regression with one pinned low-priority CPU on X48.
- These scripts verify exponent bookkeeping and exact algebra, not the functional-analytic proof or profile existence.

## Scope and remaining formalization

This extends the identity to the weak profile spaces, assuming the period condition holds distributionally. The proof uses local Lions–Magenes traces and density to test the vorticity equation with the cutoff vorticity. A Lean formalization would need these trace and product lemmas explicitly. It does not prove profile existence, certificate validity or finite-time blowup.

## Fleet

No Moana workers were dispatched because the latest admission refresh reported zero verified eligible X24 workers. All checks were bounded, low-priority, single-core algebraic checks on X48.
