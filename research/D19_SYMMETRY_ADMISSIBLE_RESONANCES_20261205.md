# D19 symmetry-admissible pressure and toroidal resonances

**Date:** 2026-12-05  
**Status:** exact algebraic/symmetry audit conditional on the stated harmonic transformation laws and recurrence multipliers. It is not a refutation of the target profile theorem or its numerical certificate.

## Question

Can the D19 screw symmetry together with the proper half-turn about the first coordinate axis alone justify a uniform nonzero lower bound for the pressure and toroidal multipliers at every admissible mode?

The answer is no for the multiplier formulas audited below: there is an explicit family of symmetry-admissible zero modes.

## Screw selection

For the Fourier lattice
\[
E_\ell(\theta,\phi)
=\exp(i[2\pi(2\ell_2-\ell_1)\theta+19\ell_1\phi]),
\]
choose \(\ell=(2,1)\). This gives \(m=38\) and zero time-phase frequency. In the tail indexing, \(n=0\), and the screw parity rule is satisfied because
\[
n=0\equiv 38/19=2\pmod 2.
\]
The half-turn sends the azimuthal mode to its opposite partner. Under the audited scalar/vector harmonic transformation laws, an appropriate symmetric or antisymmetric pair is invariant; no independent meridional-reflection parity is used.

## Pressure resonance

For the audited pressure multiplier
\[
D_{M,\ell}=\ell(\ell+1)-4M^2+2M,
\]
choose \(\ell=2M-1\). Then for every integer \(M\ge20\), the fixed azimuthal index \(|m|=38\) is allowed by \(|m|\le\ell\), and
\[
D_{M,2M-1}
=(2M-1)(2M)-4M^2+2M=0.
\]
Thus the D19 screw/half-turn selection rules alone do not imply a positive pressure inverse gap.

## Toroidal velocity resonance

For the audited toroidal multiplier
\[
\lambda_T(M,\ell,0)=4M^2-6M+2-\ell(\ell+1),
\]
choose \(\ell=2M-2\). For every \(M\ge20\), \(|m|=38\le\ell\), and
\[
\lambda_T(M,2M-2,0)
=4M^2-6M+2-(2M-2)(2M-1)=0.
\]
The toroidal sector is divergence-free, so incompressibility alone does not remove this kernel. Under the stated half-turn vector-harmonic action, the even-\ell symmetric partner is invariant.

## Consequence and required repair

A modewise inverse estimate on the entire symmetry-allowed space cannot be inferred from these multipliers. A valid recurrence argument must instead split
\[
A_M=\Pi_{\rm res}A_M+(I-\Pi_{\rm res})A_M
\]
and:
1. prove an inverse bound only on the nonresonant complement;
2. derive exact pressure compatibility/moment conditions for resonant pressure modes from the global Poisson problem and the chosen decay/gauge;
3. impose the Fredholm adjoint-kernel compatibility condition or solve for resonant toroidal amplitudes as additional unknowns;
4. prove any extra reflection parity is genuinely present in the computed profile and preserved by the exact construction.

For pressure, a resonance can create a logarithmic radial term at the resonant power unless the corresponding source moment cancels. That compatibility must be proved, not assumed from angular symmetry.

## Scope boundary

This audit challenges only the claimed symmetry-only diagonal gap under the displayed multipliers and group action. It does not show that the resonant forcing is nonzero, that the recurrence is insoluble, that the numerical certificate fails, or that the unforced blow-up claim is false. The exact profile may satisfy additional identities not encoded by the minimal symmetry group; those must be demonstrated independently.
