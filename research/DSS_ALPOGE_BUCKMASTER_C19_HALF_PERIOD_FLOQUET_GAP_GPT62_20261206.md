# C19 symmetry and half-period Floquet gap for the Alpöge--Buckmaster profile

Date: 2026-12-06  
Status: exact symmetry/Fourier reduction conditional only on the symmetries explicitly prescribed by the upstream certificate; not a new profile-existence or blow-up theorem.

## 1. Upstream symmetry data

Alpöge--Buckmaster state that the computed approximate profile is:
- invariant under rotation by \(2\pi/19\) about \(y_3\);
- invariant under rotation by \(\pi\) about \(y_1\);
- periodic in similarity time with period \(\overline S\approx0.36\);
- advanced by \(\overline S/2\) by a rotation through \(\pi/19\) about \(y_3\).

They state that the certificate prescribes these symmetries and that the exact profile produced by their theorem inherits them. The exact profile has the identity-isometry return after period \(S\), and also the relative return by rotation \(\pi/19\) after period \(S/2\). See the paper, Introduction, discussion of Figure 1 and the certificate symmetries (pp. 4--5).

The half-period relation is
\[
W(s+S/2)=\mathcal U_{\pi/19}W(s),
\]
where \(\mathcal U_\phi V(\theta)=R_\phi V(R_\phi^{-1}\theta)\) is the natural vector-field rotation action about \(y_3\).

## 2. C19 angular selection

Invariance under rotation by \(2\pi/19\) implies that every allowed angular weight \(n\) satisfies
\[
e^{2\pi i n/19}=1,
\qquad n=19j,\quad j\in\mathbb Z.
\]
This is the exact C19 Fourier selection rule.

For a fixed-frame temporal Fourier mode on the full period \(S\),
\[
e^{2\pi i k s/S}e^{in\phi},
\]
the half-period relation imposes
\[
(-1)^k=e^{i n\pi/19}.
\]
With \(n=19j\), this becomes
\[
(-1)^k=(-1)^j,
\qquad k\equiv j\pmod 2.
\]
Thus the C19 spatial symmetry and the half-period rotated return jointly impose a space-time parity selection rule. This is stronger than either symmetry considered separately.

## 3. Co-moving generator at the half-period

Choose the half-period \(S'=S/2\) and angular speed
\[
\Omega=\frac{\pi/19}{S/2}\,e_3
=\frac{2\pi}{19S}e_3.
\]
The unitary co-moving action from the preceding rotation-generator lemma has skew-adjoint generator
\[
\mathcal A_\Omega V
=\Omega\times V-(\Omega\times\theta)\cdot\nabla_{S^2}V.
\]
On angular weight \(n=19j\), its eigenfrequency is
\[
\kappa_j=\frac{2\pi}{19S}(19j)=\frac{2\pi j}{S}.
\]
The half-period temporal Fourier frequency is \(4\pi k/S\). Therefore the shifted Floquet frequency is exactly
\[
\boxed{
\omega_{k,j}
=\frac{4\pi k}{S}+\frac{2\pi j}{S}
=\frac{2\pi}{S}(2k+j).
}
\]

It follows, with no approximation to \(S\), that:
- exact resonance occurs iff \(2k+j=0\), equivalently \(j\) is even and \(k=-j/2\);
- every nonresonant mode has the sharp frequency gap
\[
|\omega_{k,j}|\ge\frac{2\pi}{S}.
\]

The gap is larger than the unrestricted rational-angle gap because the C19 symmetry removes all angular weights not divisible by 19.

## 4. Consequence for the stationary leading tail

Suppose the leading homogeneous coefficient \(a(\theta)\) is stationary in the fixed frame, as established separately by the leading-tail rigidity argument. Then the half-period return gives
\[
a=\mathcal U_{\pi/19}a.
\]
For an allowed C19 angular weight \(n=19j\), this requires
\[
e^{i n\pi/19}=(-1)^j=1,
\]
so \(j\) is even and
\[
\boxed{n\in38\mathbb Z.}
\]
Equivalently, the stationary leading tail lies entirely in the resonant angular subspace of the half-period co-moving generator. This is consistent with the zero-drift nature of the degree \(-1\) coefficient; it is not an invertible-resolvent problem.

For the strictly subleading homogeneous levels, the similarity drift is nonzero:
\[
\lambda_{-3}=-1,\qquad
\lambda_{-5}=-2,\qquad
\lambda_{-1-2m}=-m.
\]
Their periodic response remains bounded by the nonzero-drift skew-adjoint resolvent estimate. The exact C19/half-period decomposition additionally identifies which modes have zero shifted frequency and which have a frequency at least \(2\pi/S\).

## 5. Reflection symmetry

The additional rotation by \(\pi\) about \(y_1\) conjugates the \(y_3\)-axis rotation to its inverse. On azimuthal weights it pairs \(j\) with \(-j\), with the corresponding vector-component transformation. It does not change the frequency magnitudes or the resonance condition. A certificate basis can exploit this dihedral pairing to reduce duplicated mode blocks.

## 6. Why this matters computationally

The certificate's symmetry restrictions can be used to:
1. retain only C19 angular weights \(n=19j\);
2. impose the parity coupling between temporal and angular indices;
3. isolate the zero-drift resonant sector \(j\) even, \(k=-j/2\);
4. use the explicit nonresonant gap \(2\pi/S\) in interval bounds;
5. pair \(j\) and \(-j\) blocks using the half-turn symmetry.

This is a structural reduction for reconstructing and checking the missing certificate. It does not supply the certificate or its interval-arithmetic validation.

## 7. Exact regression

Run:
`python3 -B research/check_dss_c19_half_period_floquet_20261206.py`

The checker verifies the integer mode selection, parity rule, resonance condition, and exact lower bound for every nonresonant integer pair in a finite exhaustive window. The proof above establishes the all-integer statement. The checker does not validate the upstream numerical profile.
