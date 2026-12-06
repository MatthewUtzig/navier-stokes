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


## 6. Rational lattice maps: extension beyond integer matrices

The integer condition can be weakened. Suppose A is any nonsingular matrix with rational entries. Since both Z^3 and A Z^3 are commensurable full-rank lattices, their sum Lambda=Z^3+A Z^3 is a full-rank lattice. Periodicity of q(s,.) under Z^3 and the recurrence identity imply periodicity under A Z^3, hence under Lambda. Write m=[Lambda:Z^3] and n=[Lambda:A Z^3]. For f=|q(s,.)|^2, integration over fundamental domains gives

    integral_[0,1)^3 f = m integral_FLambda f,
    integral_A[0,1)^3 f = n integral_FLambda f.

The covolume identity gives n=|det A| m. A change of variables therefore yields

    integral_[0,1)^3 f(Az) dz
      = |det A|^{-1} integral_A[0,1)^3 f
      = integral_[0,1)^3 f.

Thus the same energy-contraction contradiction holds for every nonsingular rational A=cR^{-1}, not merely integer A. The integer case is the special case Lambda=Z^3. This extension still requires rational entries; no conclusion is asserted for an incommensurable/irrational lattice pair.


## 7. Dense-period obstruction for selected irrational maps

There is also a useful noncommensurable special case. The recurrence and periodicity imply that q(s,.) is invariant under the additive subgroup G=Z^3+A Z^3. If G is dense in R^3, continuity forces q(s,.) to be spatially constant. The fixed-cell energy identity then gives exponential decay of that constant mode; the DSS recurrence has equal vector magnitude across a period because R is orthogonal, so the constant must be zero.

A concrete example is A=sqrt(2) I (R=I and S=log 2). In each coordinate, the period group contains Z+sqrt(2)Z, which is dense in R: Pell solutions p_n^2-2q_n^2= +/-1 give nonzero periods |p_n-sqrt(2)q_n|=1/(p_n+sqrt(2)q_n) tending to zero, and an additive subgroup of R with arbitrarily small positive elements is dense. Hence a continuous q with both period families must be spatially constant, and the energy/DSS contradiction forces q=0.

More generally, a sufficient criterion for G to be dense is that there is no nonzero k in Z^3 with A^T k in Z^3. This follows from the character criterion for closed subgroups of R^3: any proper closed subgroup containing G has a nontrivial character x -> exp(2 pi i k dot x) that is one on both Z^3 and A Z^3, which would give such a k. This criterion is only sufficient for the present argument; when such a k exists, no nonzero profile is thereby established.
