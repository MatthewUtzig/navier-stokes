# Two-sided phase-tail bound for periodic DSS profiles

Date: 2026-12-06
Status: rigorous functional-analytic lemma; conditional DSS application; not a Navier--Stokes blow-up result.

## Theorem

Let H be a Hilbert space and let F:R->H be P-periodic and Holder continuous:
\[
\|F(t)-F(s)\|_H\le L|t-s|^\alpha,
\qquad 0<\alpha\le1.
\]
Let Q:H->H be a contraction and put
\[
B=\sup_{t\in[0,P]}\|QF(t)\|_H,
\qquad E=\int_0^P\|QF(t)\|_H^p\,dt,
\quad p\ge1.
\]
For L>0,
\[
\boxed{
B^p\le\max\left\{
\frac{2^p E}{P},
\left(2^{p-1+1/\alpha} E L^{1/\alpha}\right)^{
\frac{p\alpha}{p\alpha+1}}
\right\}.}
\]
For L=0, B^p=E/P.

This improves the corresponding nonperiodic one-sided estimate by exploiting both sides of every phase on the time circle.

## Proof

The map g(t)=||QF(t)|| is P-periodic and satisfies
|g(t)-g(s)|<=L d_P(t,s)^alpha, where d_P is circular distance. Let 0<b<B and choose t0 with g(t0)>=b. Set
\[
\delta=\min\{P/2,(b/(2L))^{1/\alpha}\}.
\]
For every point on the circular arc d_P(t,t0)<=delta, the Holder bound gives g(t)>=b/2. The arc has measure 2 delta (the endpoints are immaterial), hence
\[
E\ge 2\delta(b/2)^p=2^{1-p}b^p\delta.
\]
If delta=P/2, this yields E>=P b^p/2^p and therefore b^p<=2^p E/P. Otherwise,
\[
E\ge 2^{1-p}b^p(b/(2L))^{1/\alpha}
=\frac{b^{p+1/\alpha}}{2^{p-1+1/\alpha}L^{1/\alpha}},
\]
which gives the second term. Let b increase to B.

## DSS use

For an exact discretely self-similar profile with orthogonal spatial monodromy O, a radial spatial-tail projection Q_R commutes with O. Thus the scalar tail norm ||Q_R F(s)|| is periodic even when the H-valued profile is only monodromic, F(s+P)=O F(s). The theorem therefore applies to radial physical-space tails of vorticity or another Hilbert-valued field, provided that the *same field* has an R-independent phase Holder modulus and its integrated tail E_R tends to zero.

For vorticity, the previously recorded PDE estimate
\[
\|\partial_s\Omega\|_{H^{-1}}
\lesssim \|\Omega\|_{H^1}\|\Omega\|_2+\nu\|\Omega\|_{H^1}
\]
combined with a uniform H^1 bound gives a 1/2-Holder L2 modulus by Hilbert-scale interpolation. This is conditional on the uniform H1-vorticity envelope; it is not supplied by the Leray energy inequality.

## Scope and limitations

- Periodicity of the *tail norm* is essential to the two-sided improvement; arbitrary nonperiodic functions retain only the one-sided bound.
- The radial tail projection commutes with orthogonal monodromy; a nonradial cutoff need not.
- The lemma does not prove the needed uniform vorticity H1 bound for a candidate DSS profile.
- It does not construct a profile, verify a computer-assisted certificate, or establish smooth finite-energy blow-up.

Classification: RIGOROUS_LEMMA; CONDITIONAL_DSS_APPLICATION; NOT_A_BLOWUP_RESULT.
