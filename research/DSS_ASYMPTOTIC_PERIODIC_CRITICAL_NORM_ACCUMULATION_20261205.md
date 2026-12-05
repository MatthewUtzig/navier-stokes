# Asymptotically periodic critical-norm accumulation for DSS profiles

**Date:** 2026-12-05
**Status:** exact measure-theoretic lemma under an explicit integrable profile-defect hypothesis; not a Navier–Stokes profile-existence or blow-up theorem.

## Theorem

Let P>0 and let g be a nonnegative P-periodic function in L^1(0,P), with period mass
M = integral_0^P g(s) ds > 0. Let f be measurable on [s0,infinity), locally integrable, and suppose
f(s) = g(s) + r(s) almost everywhere, where r belongs to L^1([s0,infinity)).

Then for every integer N>=1,
| integral_{s0}^{s0+NP} f(s) ds - N M | <= ||r||_{L^1([s0,infinity))}.
Since g is P-periodic, its integral over every interval of length P equals M; no phase-alignment assumption is needed.

In particular,
integral_{s0}^{s0+NP} f(s) ds = N M + O(1),
and therefore the terminal integral diverges linearly. No pointwise convergence r(s)->0 is required; global L1 control of the defect is sufficient.

## Proof

By periodicity, each complete block has the same reference mass:
integral_{s0+nP}^{s0+(n+1)P} g(s) ds = M.
Summing N blocks gives integral g = NM. Since f-g=r,
|integral(f-g)| <= integral_{s0}^{s0+NP}|r(s)| ds <= ||r||_1.
This proves the estimate and the divergence because M>0.

## Navier–Stokes interpretation

For a similarity representation u(t,x)=tau^(-1/2) W(s,x/sqrt(tau)), tau=T-t=e^(-s), and a critical finite mixed norm satisfying 2/a + d/m = k+1, the physical terminal norm integral is the unweighted similarity-time integral
integral ||D_y^k W(s)||_m^a ds.

The exact DSS lemma uses f=g periodic. The theorem above permits an asymptotically DSS profile provided the *observable*
f(s)=||D_y^k W(s)||_m^a differs from a nonzero periodic reference observable by an L1(s)-function. This is a stronger and more precise hypothesis than merely saying W(s) converges to a periodic profile locally or weakly. One sufficient route, when a>=1 and norms are finite, is a quantitative bound on the norm-observable defect itself; convergence of W in a weak topology alone does not imply it.

The conclusion is only that this critical physical mixed norm is infinite. This is compatible with a singularity and is not itself a blow-up proof. A regularity criterion cannot be invoked to contradict it; rather, the lemma shows that a nonzero (asymptotically) DSS profile cannot belong to that finite critical physical mixed-norm class.

## Limits and next obligation

- The L1 defect hypothesis must be proved from the PDE/profile construction; it is not automatic from subsequential convergence or boundedness.
- The observable must be the exact one appearing in the physical norm and regularity criterion.
- For relative periodicity, norm invariance under the spatial action is required.
- This does not produce a profile, establish stability, or transfer a profile into a solution from admissible initial data.

**Classification:** rigorous conditional accumulation lemma; useful to rule out false finite-critical-norm claims for asymptotically periodic candidates.
