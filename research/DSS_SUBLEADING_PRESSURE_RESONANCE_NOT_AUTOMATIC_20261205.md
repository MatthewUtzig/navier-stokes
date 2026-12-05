# First subleading DSS pressure resonance is not automatic

**Date:** 2026-12-05
**Classification:** exact algebraic compatibility example; not a Navier–Stokes profile, profile-existence result, or blow-up proof.
**Purpose:** test whether incompressibility alone forces the first subleading pressure resonance to vanish.

## 1. Pressure hierarchy

For a formal log-cylinder expansion
\[
W\sim\sum_{k\ge0}r^{-1-2k}F_k(\eta,\theta),\qquad
q\sim\sum_{k\ge0}r^{-2-2k}P_k(\eta,\theta),
\qquad \eta=\log r-s/2,
\]
the pressure coefficient operator is
\[
\mathcal L_k
=\partial_{\eta\eta}-(3+4k)\partial_\eta
 +(2+6k+4k^2)+\Delta_{\mathbb S^2}.
\]
The zero-frequency spherical-harmonic eigenvalue at degree \(l\) is
\[
(2k+1)(2k+2)-l(l+1),
\]
so the pressure resonance occurs at \(l=2k+1\). In particular, the first subleading coefficient \(k=1\) has an \(l=3\) resonance.

For divergence-free coefficients, the quadratic pressure source at order \(k=1\) contains the cross term
\[
S_1=\partial_i\partial_j
  (W_{0i}W_{1j}+W_{1i}W_{0j}),
\quad W_0=r^{-1}F_0,\quad W_1=r^{-3}F_1.
\]
A bounded periodic pressure coefficient requires the zero-Floquet degree-three projection of this source to vanish. For trivial relative rotation, this is the ordinary phase-mean degree-three projection.

## 2. Explicit divergence-free homogeneous pair

Set \(r^2=x^2+y^2+z^2\) and define
\[
W_0=\nabla\!\left(\frac{xy}{r^2}\right)\times e_3,
\qquad
W_1=\nabla\!\left(\frac{x}{r^3}\right)\times e_2.
\]
The first field is homogeneous of degree \(-1\); the second is homogeneous of degree \(-3\). Both are divergence-free because each is a curl (up to an overall sign).

Exact differentiation gives
\[
S_1=\frac{6Q_5(x,y,z)}{r^{11}},
\]
where
\[
Q_5=z(21x^2y^2-x^2z^2+3y^4+2y^2z^2-z^4).
\]

The homogeneous degree-five polynomial has the harmonic decomposition
\[
Q_5=H_5+r^2H_3+r^4H_1,
\]
with
\[
H_1=\frac{18}{35}z,
\]
\[
H_3=\frac35 z(2x^2+7y^2-3z^2),
\]
and
\[
H_5=-\frac27z(6x^4-51x^2y^2+5x^2z^2
                 +6y^4+5y^2z^2-z^4).
\]
Each \(H_j\) is harmonic and homogeneous of degree \(j\). Consequently,
\[
S_1=6r^{-6}\big(H_5(\theta)+H_3(\theta)+H_1(\theta)\big).
\]
The resonant degree-three coefficient is therefore exactly \(6H_3\ne0\).

## 3. Forced secular pressure term

For \(k=1\),
\[
\mathcal L_1=\partial_{\eta\eta}-7\partial_\eta
                 +12+\Delta_{\mathbb S^2}.
\]
Since \(\Delta_{\mathbb S^2}H_3=-12H_3\),
\[
\mathcal L_1(\eta H_3)=-7H_3.
\]
With the pressure equation convention \(\mathcal L_1P_1=-S_1\), the resonant component is solved by
\[
\boxed{P_1^{\rm res}=\frac67\eta H_3.}
\]
Thus a log-free, bounded-periodic \(P_1\) is not available for this pair. The corresponding physical pressure contribution is of order \(r^{-4}\log r\); its gradient is of order \(r^{-5}\log r\), so this subleading logarithm does not contradict a leading \(O(r^{-3})\) pressure-gradient bound.

## 4. Interpretation

This is an exact counterexample to the implication

> divergence-free homogeneous coefficients alone force every higher pressure resonance to cancel.

It is **not** a counterexample to the Navier–Stokes profile theorem. The pair has not been shown to satisfy the nonlinear profile recurrence. The actual profile equations, the relative-DSS rotation representation, and the certificate constraints may impose additional cancellation.

The example can be regularized near the origin without changing its exterior tails: multiply the scalar vector potentials by a smooth radial cutoff that vanishes near zero and equals one outside a fixed ball, then take the same curls. This preserves divergence-free structure and the displayed asymptotic source.

## 5. Exact verification and next obligations

The accompanying `check_dss_subleading_pressure_resonance.py` uses only Python's standard library and rational arithmetic. It verifies:
- both divergences vanish exactly;
- the double-divergence cross source is exactly \(6Q_5/r^{11}\);
- the harmonic decomposition is exact and each component is harmonic;
- the degree-three pressure eigenvalue is zero;
- the secular coefficient is exactly \(6/7\).

Next mathematical obligations:
1. Insert the actual profile recurrence for \(F_0,F_1\) and determine whether it forces the zero-Floquet degree-three projection to vanish.
2. For nontrivial relative rotation \(Q\), project onto the fixed subspace of the induced degree-three representation; do not replace this with an ordinary scalar average.
3. If the projection does not vanish, include the required logarithmic pressure coefficient rather than assuming a log-free power series.
4. Repeat the same compatibility test at higher orders \(k\), where the resonant degree is \(2k+1\).
5. When the numerical certificate and serialization manifest are available, evaluate these projections with outward-rounded interval bounds.

**Disposition:** scratch-only exact algebraic improvement. No claim of an actual Navier–Stokes solution, finite-time singularity, or Clay-problem resolution.
