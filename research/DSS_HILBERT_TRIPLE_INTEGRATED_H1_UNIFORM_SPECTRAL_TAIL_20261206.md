# Uniform spectral-tail bound from an H^-1 time modulus and integrated H1 energy

Date: 2026-12-06  
Status: exact abstract Hilbert-scale lemma; conditional PDE application only.

## Theorem (dyadic spectral bands)

Let f be periodic in phase with period P, valued in a Hilbert space with frequency operator A>=0. For N>=1, let Q_[N,2N] be the spectral projection onto frequencies lambda in [N,2N]. Assume
[
f\in L^\infty(0,P;L^2)\cap L^2(0,P;D(A^{1/2})),\qquad
\partial_s f\in L^\infty(0,P;D(A^{-1/2})).
]
Write
[
B=\|f\|_{L^\infty_sL^2},\quad
K=\int_0^P\|A^{1/2}f(s)\|_2^2ds,\quad
M=\|\partial_s f\|_{L^\infty_sD(A^{-1/2})}.
]
For M>0 and N0>=max(1,B/(2MP)), the high-frequency tail obeys
[
\boxed{
\operatorname*{ess\,sup}_{s\in(0,P)}
\|1_{[N_0,\infty)}(A)f(s)\|_2
\le 64^{1/3}(4/3)^{1/6}
\left(\frac{MK}{N_0}\right)^{1/3}.
}
]
Thus uniform spectral-tail tightness follows from a uniform H^-1 time derivative and an *integrated* H1 bound; no uniform-in-phase H1 bound is assumed.

For M=0, f is constant as a D(A^-1/2)-valued function and the direct estimate
[
\|1_{[N_0,\infty)}(A)f\|_2\le (K/(P N_0))^{1/2}
]
holds (up to the chosen homogeneous/inhomogeneous frequency convention).

## Proof

Use dyadic bands Q_j=1_[N_j,2N_j](A), N_j=2^jN0, and set a_j=||Q_jf(s0)||2 at a Lebesgue phase s0. On this band,
[
\|A^{-1/2}Q_jf(s0)\|_2\ge a_j/(2N_j).
]
The H^-1 derivative bound gives
[
\|A^{-1/2}Q_j(f(s)-f(s0))\|_2\le M|s-s0|.
]
Set delta_j=a_j/(4MN_j). For |s-s0|<=delta_j, the H^-1 norm of Q_jf(s) is at least a_j/(4N_j). Since the band has frequencies at least N_j, its H^-1 norm is at most its L2 norm divided by N_j; hence ||Q_jf(s)||2>=a_j/4. Also ||A^{1/2}Q_jf(s)||2>=N_j||Q_jf(s)||2. Periodicity supplies a one-sided interval of length delta_j. The condition on N0 and a_j<=B ensures delta_j<=P/2. Therefore
[
K_j:=\int_0^P\|A^{1/2}Q_jf(s)\|_2^2ds
\ge \delta_j N_j^2(a_j/4)^2
=\frac{N_j a_j^3}{64M}.
]
Thus a_j^2 <= (64 M K_j/N_j)^(2/3). Sum over j and use Holder:
[
\sum_{j\ge0}a_j^2
\le (64M)^{2/3}
\left(\sum_jK_j\right)^{2/3}
\left(\sum_jN_j^{-2}\right)^{1/3}.
]
Orthogonality gives sum K_j<=K, while sum N_j^-2=(4/3)N0^-2. Taking square roots yields the displayed bound. Apply this estimate to almost every s0 and use the continuous H^-1 representative plus the phase-periodic identification to obtain the essential supremum.

## Why this matters and what it does not prove

The bound weakens the *spatial regularity-in-phase* input needed by the previous Hilbert-triple route: integrated enstrophy suffices once a uniform H^-1 time modulus is independently available. It does not derive that modulus for Navier–Stokes. In the vorticity equation, diffusion contributes Delta Omega, whose H^-1 norm is controlled by ||grad Omega||2; an L-infinity-in-time derivative estimate therefore still appears to require stronger control than the energy inequality provides. The exact PDE must supply M without assuming the missing regularity.

For DSS profiles with orthogonal spatial monodromy, use rotationally invariant spectral bands; the projection commutes with the orthogonal action and the phase norms are preserved.

This is a conditional compactness lemma, not a regularity theorem, profile construction, certificate validation, or blow-up result. It controls high-frequency tails, not physical-space spatial tails.
