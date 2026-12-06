# C19 relative-periodic Floquet index conversion and a sharp nonresonant resolvent bound

**Date:** 2026-12-06
**Status:** exact symmetry reduction and operator estimate, conditional on the profile symmetries stated in the Alpöge--Buckmaster manuscript. This is not a profile-existence or blow-up theorem.

## 1. Hypotheses and representation

Let
\[
\mathcal H=L^2(S^2;\mathbb C^3)
\]
and let rotations about the third axis act on vector fields by
\[
(U_\phi V)(\theta)=R_\phi V(R_{-\phi}\theta).
\]
This is a unitary representation. Its skew-adjoint generator is
\[
A=\left.\frac{d}{d\phi}U_\phi\right|_{\phi=0},
\qquad
U_\phi=e^{\phi A}.
\]
Write \(\mathcal H_n\) for the total representation-weight space
\[
U_\phi V=e^{in\phi}V,\qquad AV=inV.
\]
Here \(n\) is the weight of the full vector-field representation, including the vector-component rotation; it is not an unqualified scalar-component Fourier index.

Assume the profile \(W(s)\) is \(S\)-periodic and obeys the relative half-period return
\[
W(s+S/2)=U_{\pi/19}W(s).
\tag{1.1}
\]
These are the C19/half-period symmetries reported for the approximate profile in the Alpöge--Buckmaster manuscript. The exact profile is assumed to inherit them, as asserted there.

Applying (1.1) twice and using \(S\)-periodicity gives
\[
U_{2\pi/19}W(s)=W(s).
\]
Consequently only weights \(n=19j\), \(j\in\mathbb Z\), occur.

## 2. Keep the two temporal indices distinct

A fixed-frame Fourier mode has the form
\[
e^{2\pi i k_{\rm fix}s/S}v_{19j},
\qquad v_{19j}\in\mathcal H_{19j}.
\]
Substitution into (1.1) gives
\[
(-1)^{k_{\rm fix}}=e^{i\pi j},
\qquad
k_{\rm fix}\equiv j\pmod 2.
\tag{2.1}
\]

Set
\[
\Omega=\frac{2\pi}{19S},
\qquad
V(s)=U_{-\Omega s}W(s).
\]
Since \(\Omega S/2=\pi/19\), equation (1.1) is exactly equivalent to
\[
V(s+S/2)=V(s).
\]
Thus the co-moving field has ordinary half-period Fourier modes
\[
e^{4\pi i k_{\rm co}s/S}v_{19j}.
\]
The two indices are related by
\[
\boxed{k_{\rm fix}=2k_{\rm co}+j.}
\tag{2.2}
\]
Indeed, \(W=U_{\Omega s}V\), and on \(\mathcal H_{19j}\) the factor \(U_{\Omega s}\) contributes \(e^{2\pi i j s/S}\). Formula (2.2) also proves (2.1), since \(k_{\rm fix}-j=2k_{\rm co}\).

This distinction removes an ambiguity that can arise if the same symbol is used for the full-period fixed-frame index and the half-period co-moving index.

## 3. Exact Floquet spectrum

On co-moving modes the generator
\[
D=\partial_s+\Omega A
\]
has eigenvalue
\[
i\omega_{k_{\rm co},j}
=i\left(\frac{4\pi k_{\rm co}}S+
\frac{2\pi j}S\right)
=i\frac{2\pi}{S}(2k_{\rm co}+j)
=i\frac{2\pi}{S}k_{\rm fix}.
\tag{3.1}
\]
Therefore:
- resonance occurs exactly when \(k_{\rm fix}=0\), equivalently \(2k_{\rm co}+j=0\);
- a resonant mode necessarily has even \(j\) and \(k_{\rm co}=-j/2\);
- every nonresonant mode has the sharp integer-lattice gap
\[
\boxed{|\omega|\ge 2\pi/S.}
\tag{3.2}
\]

The stationary fixed-frame leading coefficient is precisely in the resonant sector. Its half-period invariance forces \(j\) even, so its allowed angular weights are
\[
n=19j\in38\mathbb Z.
\]
In co-moving coordinates its temporal index is \(k_{\rm co}=-j/2\), not zero in general. This is why the stationary leading tail must be retained as a resonant component rather than inverted using a nonresonant gap.

## 4. Nonresonant resolvent improvement for subleading homogeneous levels

For the homogeneous level with drift coefficient \(-m\), where \(m\ge1\), consider the transport-drift operator
\[
L_m=D-mI
\]
on the half-periodic co-moving Hilbert space
\[
\mathscr H=L^2(\mathbb R/(S/2)\mathbb Z;\mathcal H).
\]
The operator \(D\) is skew-adjoint. On a mode with integer
\(q=2k_{\rm co}+j=k_{\rm fix}\), the multiplier of \(L_m\) is
\[
-m+i\frac{2\pi q}{S}.
\]
Let \(P_{\rm res}\) project onto \(q=0\), and \(P_{\rm nr}=I-P_{\rm res}\). Parseval gives
\[
\|L_m^{-1}P_{\rm res}\|=\frac1m,
\]
and, using \(|q|\ge1\) on the nonresonant lattice,
\[
\boxed{
\|L_m^{-1}P_{\rm nr}\|
\le
\frac{1}{\sqrt{m^2+(2\pi/S)^2}}.
}
\tag{4.1}
\]
The bound is sharp for the abstract allowed integer lattice when a \(q=\pm1\) mode is present. In particular, the nonresonant inverse is strictly smaller than the drift-only bound \(1/m\). The improvement is uniform over all nonresonant angular and temporal indices; it uses the exact period \(S\), not its decimal approximation.

For \(m=0\), the resonant subspace is a kernel and no inverse exists there. For \(m\ge1\), drift regularizes the resonant subspace with inverse norm \(1/m\), while (4.1) gives the stronger bound on its orthogonal complement.

## 5. Scope and limitations

This is an operator estimate for \(\partial_s+\Omega A-mI\), not an inverse estimate for the full nonlinear profile linearization. It does not control mode-coupling terms, the Navier--Stokes angular Laplacian, pressure reconstruction, or the stability operator without additional hypotheses. To use (4.1) in a profile construction, one must identify the projected forcing, prove the relevant symmetry is preserved, and bound all remaining operators on the chosen function spaces.

The symmetry hypotheses themselves depend on the manuscript's stated profile/certificate symmetries. This note does not independently validate the missing numerical certificate, prove existence of the exact profile, or establish finite-time blowup.

## 6. Exact regression

Run:
`python3 -B research/check_dss_c19_floquet_index_resolvent_20261206.py`

The checker verifies the integer-index conversion, parity, resonant set, stationary-tail weights, nonresonant integer gap, and the coefficient inequality behind (4.1). It does not verify the functional-analytic operator theorem or any Navier--Stokes profile.
