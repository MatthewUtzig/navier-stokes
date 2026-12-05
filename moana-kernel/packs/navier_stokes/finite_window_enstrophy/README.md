# Navier–Stokes finite-window enstrophy certificate pack

**Pack ID:** navier-stokes.finite-window-enstrophy  
**Domain:** pde.navier-stokes  
**ABI:** moana.kernel.pack.v1  
**Lifecycle:** experimental, unsigned development artifact

This is the first Moana Kernel domain pack. It evaluates the scalar consequence of the finite-window residual-robust enstrophy theorem.

## Input

A JSON certificate matching certificate.schema.json. It supplies:

- a positive rational lower bound A_lower for the space-time vorticity norm;
- nonnegative rational upper bounds C_upper for the curl residual and endpoint_gap_upper for the enstrophy endpoint mismatch;
- positive rational viscosity;
- declared source hashes and the method/precision claimed by the upstream interval computation.

The combined budget is computed exactly:
\[
\eta_+=\frac{C_+}{A_-}+\frac{D_+}{2A_-^2}.
\]

If eta is below 1/4, the theorem gives
\[
X_{\rm rms}\ge3\sqrt6\,\pi\,\nu^{3/4}(1-4\eta_+)^{1/4}.
\]

## Output and rigor boundary

verify.py uses only the Python standard library and exact Fraction arithmetic. It constructs rational lower enclosures for sqrt(6), pi (Machin's formula with alternating-series bounds), and both fourth-root factors. The product is therefore a rigorous rational lower bound **conditional on the supplied input bounds**.

The verifier does not recompute the PDE residual, validate smoothness/decay, establish that the supplied bounds are outward-rounded, open or hash source files, or prove profile existence. A passing output is a scalar arithmetic certificate, not a Navier–Stokes blow-up result.

Synthetic examples are marked example_only and cannot be mistaken for profile evidence. The manifest is unsigned and the kernel registry is preflight-only; this pack is not remotely dispatchable.
