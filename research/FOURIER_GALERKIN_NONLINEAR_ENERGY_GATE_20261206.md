# Exact Fourier-Galerkin nonlinear energy gate

**Date:** 2026-12-06  
**Status:** exact finite-dimensional algebraic verification; not a continuum theorem.

For a real divergence-free trigonometric polynomial q on T^3, let P_K be an orthogonal Fourier cutoff to a symmetric finite mode set and let P be the Leray projector. The Galerkin convection is B_K(q)=P_K P((q·∇)q). Since q=P_K q and both projections are orthogonal,
[
langle q,B_K(q)angle
=langle q,(qcdot
abla)qangle
=rac12int_{T^3}qcdot
abla |q|^2,dx=0.
]
Also the zero Fourier mode of convection vanishes because (q·∇)q=div(q⊗q) for div q=0 and the integral of a periodic divergence is zero.

The companion checker constructs explicit real divergence-free Fourier fields from vector potentials using Gaussian-rational coefficients. It evaluates the convolution, Leray projection, mean mode and Parseval energy pairing with fractions only. It verifies exact identities without floating-point tolerances.

Run:
```sh
python3 -B -W error research/check_fourier_galerkin_energy_gate_20261206.py
```

**Research value.** A numerical search for vorticity or enstrophy growth must not create or destroy kinetic energy through aliasing, an incorrect pressure projection, or a zero-mode bug. This gate is a cheap exact regression test for the nonlinear Fourier kernel before expensive resolution studies. Every Python, Zig, or architecture-specific Moana backend should pass the same mode-convention and projection test.

**Limits.** This does not control truncation error, unresolved high-frequency transfer, time-discretization drift, moving-lattice derivatives, or convergence of Galerkin approximations to a continuum solution. Energy conservation of a finite-dimensional system neither proves nor excludes Navier–Stokes blow-up.
