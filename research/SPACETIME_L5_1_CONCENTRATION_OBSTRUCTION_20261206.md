# Spacetime concentration obstruction: energy-level bounds do not control the critical Lorentz time integral

Date: 2026-12-06 UTC

Status: exact function-space lemma with a rational scaling checker. This is **not** a Navier–Stokes solution, a counterexample to regularity, or a blowup construction.

## 1. The continuation quantity

In the axisymmetric five-dimensional lift, let \(\eta=\omega^\theta/r\). The potential estimate under investigation has the form

\[
\|a(t)\|_{L^\infty(\mathbb R^5)}
\le C\|\eta(t)\|_{L^{5,1}(\mathbb R^5)}.
\]

A sufficient continuation hypothesis along this route is therefore a finite time integral of the critical Lorentz norm,

\[
\int_0^T\|\eta(t)\|_{L^{5,1}}\,dt<\infty.
\]

The exact lifted energy identity gives an energy-level control of \(\|\eta(t)\|_2\), and its dissipation gives \(\eta\in L^2_tL^2_x\). We test whether these two energy-level bounds alone imply the required Lorentz integral.

## 2. Spacetime concentration family

Fix a nonzero smooth compactly supported function \(\varphi\) on \(\mathbb R^5\), radial in the first four variables, and a nonzero smooth bump \(\psi\in C_c^\infty((0,1))\). For integers \(k\ge1\), set

\[
\epsilon_k=2^{-2k},\qquad
\delta_k=2^{-(k+1)},\qquad
t_k=\sum_{j<k}\delta_j,
\]

and define disjoint time pulses

\[
\eta_k(t,X)=
\psi\!\left(\frac{t-t_k}{\delta_k}\right)
\epsilon_k^{-5/2}\varphi(X/\epsilon_k).
\]

For a finite partial sum \(\eta^{(N)}=\sum_{k=1}^N\eta_k\), the time supports are disjoint. Spatial dilation in dimension five gives

\[
\|\epsilon_k^{-5/2}\varphi(\cdot/\epsilon_k)\|_2
=\|\varphi\|_2,
\qquad
\|\epsilon_k^{-5/2}\varphi(\cdot/\epsilon_k)\|_{L^{5,1}}
=\epsilon_k^{-3/2}\|\varphi\|_{L^{5,1}}.
\]

Consequently, with constants depending only on the fixed bumps,

\[
\|\eta^{(N)}\|_{L^\infty_tL^2_X}
\le \|\psi\|_\infty\|\varphi\|_2,
\]

\[
\|\eta^{(N)}\|_{L^2_tL^2_X}^2
=\|\psi\|_2^2\|\varphi\|_2^2
\sum_{k=1}^N\delta_k
\le C,
\]

while

\[
\|\eta^{(N)}\|_{L^1_tL^{5,1}_X}
=\|\psi\|_1\|\varphi\|_{L^{5,1}}
\sum_{k=1}^N\delta_k\epsilon_k^{-3/2}.
\]

The last summand is exactly

\[
\delta_k\epsilon_k^{-3/2}
=2^{-(k+1)}2^{3k}=2^{2k-1},
\]

so the Lorentz time integral diverges as \(N\to\infty\), whereas both energy-level quantities remain uniformly bounded.

## 3. Conclusion and scope

There is no general functional inequality controlling \(L^1_tL^{5,1}_X\) by the pair \(L^\infty_tL^2_X\cap L^2_tL^2_X\), even for smooth finite sums with radial transverse profiles and disjoint compact time supports.

This rules out a specific shortcut: the lifted kinetic-energy equality plus the \(\eta\)-dissipation term cannot, by themselves, close the endpoint Lorentz continuation criterion.

It does **not** show that such a pulse family solves the coupled \((\xi,\eta,\phi)\) equations. The missing dynamical constraints include the elliptic relation \(-\Delta_5\phi=\eta\), the transport field \(V\), the swirl source \(\partial_z(\xi^2)\), and compatibility with a single smooth three-dimensional initial-value problem.

## 4. Next mathematical gate

The useful next question is whether the coupled equation

\[
\partial_t\eta+V\cdot\nabla_5\eta
=\partial_z(\xi^2)+\nu\Delta_5\eta
\]

provides a concentration-sensitive spacetime estimate not contained in the bare energy inequality. Candidate tools include localized weighted energy identities, parabolic potential estimates for the swirl source, and a scale-invariant Morrey/Lorentz estimate with explicit pressure and boundary terms.

Any proposed estimate must be checked against the pulse family above and must use the actual coupled equations rather than an unconstrained function-space ansatz.

## 5. Verification

The companion checker uses exact rational arithmetic to verify the dyadic scale exponents and finite partial sums. It verifies only the scaling obstruction; it does not numerically evaluate Lorentz norms or certify a PDE solution.
