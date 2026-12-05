# Non-homogeneous local tracking target beyond the b3/2 coefficient

**Date:** 2026-12-05  
**Status:** open research target; no improved estimate has been proved.  
**Depends on:** the annular phase lower bound, finite-codimension stability construction, and homogeneous transfer scaling audit.

## 1. Current transfer bottleneck

The profile supplies annular mass
\[
\int_{A_n}|W(s,y)|^3dy\ge\alpha n
\]
on a positive-measure phase set (or along a subsequence).

The existing global \(\dot H^1\) tracking estimate gives
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C e^{n/2-\kappa s},
\qquad \kappa<\frac14.
\]
Thus one needs \(s\gtrsim n/(2\kappa)\), and the transferred logarithmic coefficient approaches \(\alpha/2\).

The homogeneous weighted/higher-derivative scaling audit shows that merely changing homogeneous Sobolev norms preserves the same ratio between annular loss and drift-limited decay.

## 2. Exact estimate needed to improve the coefficient

Seek a genuinely local, profile-adapted stability estimate
\[
\boxed{
\|U(s)-W(s)\|_{L^3(A_n\cap\Omega_s)}
\le C e^{\eta n-\kappa s},
}
\tag{2.1}
\]
where \(\Omega_s\) captures the region carrying the profile's positive annular \(L^3\) mass.

If the profile mass lower bound remains \(\alpha n\) on that region, then choosing
\[
s_n=\frac{\eta}{\kappa}n+O(1)
\]
makes the error bounded, and the resulting logarithmic coefficient is
\[
\boxed{\frac{\alpha\kappa}{\eta}.}
\tag{2.2}
\]
The current global Sobolev estimate has \(\eta=1/2\), while the drift-limited stability rate has \(\kappa\uparrow1/4\), giving \(\alpha/2\).

Therefore a strict improvement requires
\[
\boxed{\eta<2\kappa.}
\tag{2.3}
\]
This is the concrete target. A stronger norm is useful only if it proves (2.1) with a better exponent ratio; changing notation or the homogeneous Sobolev order is insufficient.

## 3. Candidate mechanisms to investigate

1. **Profile-adapted angular localization.** Determine whether the annular mass occupies a geometric region on which the error has a better local Sobolev or capacity bound. The Type-I envelope limits how much mass can be hidden in exponentially shrinking angular sectors.

2. **Localized energy flux.** Derive annular energy estimates for the perturbation equation, retaining inward/outward flux and diffusion terms rather than replacing them by a global \(\dot H^1\) norm.

3. **Spectral gap after modulation.** The finite-dimensional correction removes unstable modes. Determine whether the remaining stable subspace has a local annular decay rate stronger than the drift-limited global rate.

4. **Vorticity/pressure cancellation.** Use divergence-free structure and the pressure Poisson equation to control the error on the profile's high-mass region without paying the full volume factor.

5. **Frequency-localized paraproduct estimates.** Separate low-frequency profile transport from high-frequency perturbation modes and seek a local \(L^3\) estimate with a smaller annular exponent.

6. **Nonlinear modulation.** Test whether phase, rotation and scale modulation can keep the perturbation orthogonal to the profile modes responsible for the worst annular growth.

## 4. Necessary consistency checks

Any proposed estimate (2.1) must be checked against:

- The exact initial localization tail \(E_0=-W\) outside the cutoff.
- The drift-only similarity semigroup.
- The stable and unstable spectral subspaces.
- The nonlinear perturbation terms.
- Pressure nonlocality.
- The positive-measure phase set carrying the profile mass.

In particular, an estimate with \(\eta<2\kappa\) cannot be asserted from a global homogeneous norm whose drift scaling enforces \(\eta=2\kappa\). It must use a genuine structural property of the PDE or the constructed profile.

## 5. Current conclusion

The coefficient \(b_3/2\) is the natural benchmark for the present global \(\dot H^1\)-to-local-\(L^3\) transfer. Beating it requires a new local stability mechanism, not a routine change of Sobolev norm.

This note records a target and candidate proof routes, not a theorem.
