# DSS scale-map audit on the fixed reference torus

**Date:** 2026-12-06. **Status:** exact conditional coordinate/lattice lemma; not a blow-up theorem.

## Exact recurrence map

Let q(s,z)=W(s,ell(s)z) on the unit torus, with ell(s)=ell_0 exp(s/2). Suppose the expanding-lattice profile satisfies

    W(s+S,y) = R W(s,R^{-1} y),  S>0,

where R is orthogonal. Set c=exp(S/2)>1. Since ell(s+S)=c ell(s), direct substitution gives

    q(s+S,z) = R q(s,c R^{-1} z).

The induced fixed-cell map is a dilation composed with a rotation, not simply a rotation of the same torus coordinate. In general it does not descend to a torus automorphism. Thus fixed-cell periodicity or rotational recurrence cannot be inferred from Euclidean DSS without checking the lattice map.

## Lattice-compatible obstruction

Assume additionally that A=c R^{-1} is a nonsingular integer matrix. Then z -> A z mod Z^3 is a finite covering map of the unit torus and preserves normalized Haar measure. Therefore

    ||q(s+S)||_2^2 = integral_T3 |q(s,A z)|^2 dz = ||q(s)||_2^2.

But the fixed-cell energy identity gives ||q(s+S)||_2^2 <= exp(-S)||q(s)||_2^2. Since S>0, necessarily q(s)=0. Hence no nonzero smooth solution can satisfy both the stated fixed-cell PDE and an exact DSS relation with nonsingular integer scale-rotation matrix c R^{-1}.

For signed-permutation R, integer scale factors c>=2 are examples, with S=2 log(c). This is a restricted lattice-arithmetic obstruction, not a theorem for arbitrary DSS periods or rotations.

## Scope and obligations

For general c R^{-1}, the map need not descend to the unit torus; the simple covering-map norm identity is unavailable. The result applies only if the candidate supplies the exact expanding-lattice DSS relation and the same fixed-cell field obeys the energy identity without forcing, flux, or defect terms. It must not be transferred to an R3 profile or a periodic physical solution without deriving the coordinate/lattice correspondence.

The companion checker tests exact rational signed-permutation examples and determinant/lattice conditions. Such tests verify algebra only, not the PDE hypotheses or any candidate certificate.
