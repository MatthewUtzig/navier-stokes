# Temporal-character cancellation for period-averaged far-field cross terms

**Date:** 2026-12-05  
**Status:** exact conditional lemma; application requires a proved spatiotemporal symmetry of the actual profile coefficients.

## 1. Setup

Suppose the two-term far-field expansion has angular cross coefficient
\[
a(s)=\int_{\mathbb S^2}A(s,\theta)\cdot B(s,\theta)\,d\theta,
\]
and the profile variable \(s\) is periodic with period \(T>0\). At the borderline decay exponent \(\alpha=1\), the cutoff calculation gives a logarithmic term proportional to \(a(s)\log R\). In an argument based on period-averaged energy, the relevant coefficient is
\[
\bar a=\frac1T\int_0^T a(s)\,ds.
\]

Pointwise cancellation \(a(s)=0\) is stronger than needed to cancel the period-averaged logarithmic coefficient. The following exact criterion isolates the weaker condition.

## 2. Half-period anti-symmetry

Let \(a\in L^1(\mathbb R/T\mathbb Z)\). If
\[
a(s+T/2)=-a(s)\quad\text{for almost every }s,
\]
then
\[
\boxed{\int_0^T a(s)\,ds=0.}
\]

**Proof.** Translation invariance of Lebesgue measure on the circle gives
\[
\int_0^T a(s)\,ds
=\int_0^T a(s+T/2)\,ds
=-\int_0^T a(s)\,ds.
\]
Thus the integral is zero. QED.

More generally, if a measure-preserving shift \(\delta\) on the period circle satisfies \(a(s+\delta)=\zeta a(s)\) with a constant \(\zeta\ne1\), then \((1-\zeta)\bar a=0\), hence \(\bar a=0\). The half-period case is the real-valued \(\zeta=-1\) instance.

## 3. What a profile symmetry would need to imply

A spatiotemporal symmetry might act by
\[
A(s+T/2,g\theta)=\rho(g)A(s,\theta),\qquad
B(s+T/2,g\theta)=-\rho(g)B(s,\theta),
\]
where \(g\) is orthogonal and preserves surface measure. Taking the dot product and integrating over the sphere yields
\[
a(s+T/2)=-a(s).
\]
This would force the period-averaged cross coefficient to vanish even if \(a(s)\) is nonzero at individual times.

However, ordinary discrete self-similarity often combines a spatial isometry with a profile-period shift under which both coefficients transform with the same sign. That gives no anti-symmetry. The exact time shift and representation character must be read from the theorem's definitions and proved for both coefficients.

## 4. Consequences for the cutoff expansion

At \(\alpha=1\), a pointwise-in-time expansion can still contain \(2a(s)\log R\). If only \(\bar a=0\), then the logarithm cancels after averaging over a full profile period, but:
- the unaveraged localized energy can still grow logarithmically;
- the oscillatory-in-\(s\) contribution must remain controlled;
- lower-order remainders need a uniform integrable bound;
- the \(|B|^2\) term and pressure/transport/diffusion fluxes remain.

Thus this is a cancellation of one averaged coefficient, not a proof that the renormalized energy converges or that the profile exists.

## 5. Exact regression

The accompanying checker uses rational-valued periodic sample functions satisfying \(a(s+T/2)=-a(s)\), and verifies the full-period integral is exactly zero while the pointwise values need not vanish. It tests the algebraic criterion only.
