# Odd-parity DSS coefficient class: pressure resonances vanish by symmetry

**Date:** 2026-12-05
**Classification:** all-order parity/solvability lemma and explicit leading-tail candidate; not a blow-up construction.

## 1. The parity mechanism

Write a homogeneous DSS velocity expansion
\[
W(x,s)=\sum_{k\ge0}W_k(x,s),\qquad
W_k(\lambda x,s)=\lambda^{-1-2k}W_k(x,s).
\]
The pressure source at coefficient order \(k\) is
\[
S_k=\partial_i\partial_j\sum_{a+b=k}(W_a)_i(W_b)_j.
\]

Suppose every velocity coefficient is inversion-odd:
\[
W_k(-x,s)=-W_k(x,s)\qquad\text{for every }k.
\]
Then each product \((W_a)_i(W_b)_j\) is even, and two spatial derivatives preserve parity. Hence every \(S_k\) is even.

The pressure operator at coefficient order \(k\) is
\[
\mathcal L_k
=\partial_{\eta\eta}-(3+4k)\partial_\eta
 +(2+6k+4k^2)+\Delta_{\mathbb S^2},
\qquad \eta=\log r.
\]
Its zero-frequency resonant spherical harmonic has degree
\[
L=2k+1,
\]
which is odd. Since \(S_k\) is even, its projection onto the entire odd-degree resonant eigenspace is identically zero:
\[
\boxed{\Pi_{L=2k+1}S_k=0\quad\text{for every }k\ge0.}
\]
Under the standard decaying whole-space pressure normalization (pressure fixed by the Riesz-transform Poisson solution, with no independently added odd harmonic multipoles), an all-odd velocity expansion has no pressure-logarithm obstruction from these resonant modes at any order.

The same parity class is closed under the projected velocity recurrence:
- similarity-time differentiation and dilation preserve parity;
- the Laplacian preserves parity;
- if both velocities are odd, \((W_a\cdot\nabla)W_b\) is odd;
- the Leray projection commutes with inversion.

Therefore, if the leading coefficient is odd and no even homogeneous modes are independently introduced, the recurrence preserves odd parity and the pressure-resonance exclusion continues to every order.

## 2. An explicit axisymmetric poloidal leading tail

A simple divergence-free homogeneous degree-\(-1\) odd field is the \(l=2\) poloidal mode
\[
U_2(x)=\frac1{r^4}
\begin{pmatrix}
x(2z^2-r^2)/2\\
y(2z^2-r^2)/2\\
z^3
\end{pmatrix}.
\]
Equivalently, with \(c=\cos\theta\) and \(P_2(c)=(3c^2-1)/2\),
\[
(U_2)_r=\frac{P_2(c)}{r},\qquad
(U_2)_\theta=\frac{1}{6r}\partial_\theta P_2(c),\qquad
(U_2)_\phi=0.
\]
It satisfies
\[
\nabla\cdot U_2=0,\qquad
U_2(\lambda x)=\lambda^{-1}U_2(x),\qquad
U_2(-x)=-U_2(x).
\]

For this leading field:
- the \(U_2\)-\(U_2\) pressure source is even;
- the first projected nonlinear velocity correction is odd;
- the \(U_2\)-\(W_1\) pressure source is even;
- all later odd-odd pressure sources remain even.

The independent exact-rational polynomial checker verifies the explicit \(U_2\) divergence-free, homogeneity, and inversion-parity identities, and checks the parity-sign closure for 33 coefficient orders. The all-order pressure projection statement is proved analytically above.

## 3. Why this changes the search direction

The earlier \(l=1\) poloidal leading field was inversion-even. Its actual first correction generated a nonzero odd \(L=3\) pressure resonance, preventing a periodic pressure expansion.

The \(l=2\) poloidal field is inversion-odd. Its entire coefficient hierarchy can remain odd, which removes every odd-degree pressure resonance by symmetry rather than by tuning individual coefficients.

This does **not** imply the velocity recurrence has a solution. It only removes one major obstruction. The remaining tasks are:
1. compute the exact first correction \(W_1\) for \(U_2\);
2. solve the coupled angular vector-harmonic recurrence;
3. check all nonresonant pressure coefficients and velocity solvability conditions;
4. establish convergence or a validated fixed-point construction;
5. match the exterior tail to a smooth finite-energy core;
6. prove stability and the required finite-time singularity behavior.

## 4. Exact verification

\`check_dss_odd_parity_profile.py\` uses exact rational polynomial/radial-rational arithmetic to verify the explicit \(U_2\) divergence-free and homogeneity identities, and the even parity of the first pressure sources. The all-order statement follows from the parity rules above, not from finite-order numerical extrapolation.

## 5. Scope

This identifies a structurally better candidate parity class for unforced DSS blow-up research. It does not establish a nontrivial global profile, a smooth finite-energy solution, a singularity, or a resolution of the Navier–Stokes problem.
