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


## 8. Rational/irrational dichotomy and a conditional no-DSS-blow-up corollary

The preceding cases fit a sharper dichotomy. Define the Fourier period subgroup

    L_A = { k in Z^3 : A^T k in Z^3 }.

Because q(s,.) has both Z^3 and A Z^3 as periods, every nonzero Fourier coefficient qhat_k(s) must have k in L_A. If rank(L_A)=3, choose three independent integer columns K in L_A. Then A^T K has integer entries and K^{-1} is rational, so A is rational. Conversely, if A is rational, a common denominator d gives d Z^3 subset L_A, hence rank(L_A)=3.

Therefore:

- If A is rational, the commensurable-lattice argument in Section 6 gives exact L2 norm preservation over one DSS period, contradicting the strict fixed-cell energy contraction unless q=0.
- If A is irrational, rank(L_A)<=2. All Fourier modes of q lie in a real subspace of dimension at most two. Choose a nonzero vector v orthogonal to span_R(L_A). Then k dot v=0 for every allowed Fourier frequency k, so q(s,z+tv)=q(s,z) for all real t. Thus q has a continuous spatial translation symmetry in at least one direction for every s.

The second case is a 2D3C (or lower-dimensional) flow: after an orthogonal change of coordinates, the velocity is independent of one spatial coordinate. Its horizontal two-dimensional velocity solves 2D incompressible Navier–Stokes, and the remaining component solves a linear advection-diffusion equation with smooth coefficients. The standard global regularity of 2D Navier–Stokes and the passive-scalar estimate exclude finite-time classical blow-up for this symmetry class.

Consequently, under all of the following hypotheses — (i) a smooth unforced solution on a fixed flat three-torus, (ii) the exact fixed-cell equation derived above, (iii) an exact expanding-lattice DSS relation with fixed S>0 and orthogonal R, and (iv) enough regularity for the energy identity and Fourier argument — the induced A=e^(S/2)R^{-1} forces either q=0 or a 2D3C symmetry class. Neither case gives a nonzero classical blow-up solution.

This is a conditional obstruction to an exact DSS blow-up ansatz on a fixed physical torus. It is not a no-blow-up theorem for arbitrary periodic Navier–Stokes solutions, and it does not refute a construction on R^3. Before comparing it with any paper's T^3 claim, verify that the paper actually assumes this exact physical-torus DSS relation, rather than using a Euclidean profile plus a separate localization/periodization argument.


## 9. Applicability check against Alpöge–Buckmaster (20 Nov 2026)

The paper's profile definition (Section 1.1, equation (1.2)) is on R x R^3 and its DSS relation is a Euclidean whole-space relation. The periodic-domain argument is separate: Section 6 periodizes a cutoff of the whole-space approximate solution and controls the periodization error. It does not assert that the exact profile W is itself periodic on the expanding physical similarity lattice at every similarity time. Therefore the fixed-physical-torus dichotomy in Section 8 does **not** presently apply to, and does not refute, the paper's T^3 construction. The relevant remaining audit is whether any intermediate periodized field is incorrectly treated as an exact DSS solution; the paper's stated cutoff/periodization framework appears specifically designed to avoid that identification.

Pinned source: Alpöge–Buckmaster, `paper/finite-time-blow-up-navier-stokes.pdf`, repository revision `ad53419`, Sections 1.1 and 6 (especially the profile definition and the periodization construction). This is a scope/applicability correction, not a validation of the paper's certificate or theorem.
