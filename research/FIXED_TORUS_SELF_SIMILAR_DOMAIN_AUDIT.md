# Fixed-torus domain scaling under backward self-similar coordinates

**Date:** 2026-12-05  
**Status:** exact domain-scaling audit; not a no-blow-up theorem on the torus.

## 1. Physical domain under the similarity map

Let the physical domain be the flat torus
\[
\mathbb T_L^3=\mathbb R^3/(L\mathbb Z)^3,
\]
and set \(\tau=T-t>0\), \(s=-\log(\tau/T)\), \(y=x/\sqrt\tau\). Under
\[
u(t,x)=\tau^{-1/2}W(s,y),
\]
a physical period vector \(Le_j\) in x becomes the period vector
\[
\ell(s)e_j,\qquad \ell(s)=L/\sqrt\tau=(L/\sqrt T)e^{s/2},
\]
in y. Thus the rescaled domain is the expanding torus \(\mathbb T_{\ell(s)}^3\), not a fixed torus. The lattice changes continuously with similarity time.

## 2. Consequence for profile formulations

A profile equation containing the similarity drift \(y\cdot\nabla W\) is naturally written on a fixed Euclidean space (or on a domain where this drift and the boundary conditions are compatible). It cannot simply be declared periodic on a fixed spatial torus: y is not a globally defined periodic coordinate and the rescaled physical lattice is time-dependent.

For a single spatial profile W(y) that is independent of s, compatibility with the physical torus at every similarity time would require W(y+ell(s)e_j)=W(y) for a continuum of values ell(s). Differences of such shifts give arbitrarily small translations in each coordinate direction. Continuity then forces W to be spatially constant. A decay or zero-mean normalization makes that constant zero.

This last argument is restricted to an s-independent spatial profile. It does **not** rule out an s-dependent profile W(s,y) on the expanding rescaled torus; that case requires a moving-lattice PDE and separate analysis.

## 3. Research implication

Do not transfer an R^3 backward-DSS profile theorem to the fixed physical torus alternative without an additional argument. A periodic-domain branch needs one of:
- a separate construction/regularity argument directly on the fixed physical torus;
- a blow-up construction formulated on the expanding rescaled torus, with the moving lattice and all associated terms controlled;
- a different coordinate/profile formulation compatible with the fixed physical lattice.

Fourier identities for fields on a fixed T^3 remain valid as standalone spatial identities. What is not automatic is inserting them into the Euclidean self-similar profile equation or identifying that fixed T^3 with the time-dependent rescaled physical torus.

## 4. Scope

This is a coordinate/domain compatibility obligation, not a theorem excluding blow-up on T^3. It does not contradict a construction that separately handles the expanding torus or the periodic-domain problem by another method.
