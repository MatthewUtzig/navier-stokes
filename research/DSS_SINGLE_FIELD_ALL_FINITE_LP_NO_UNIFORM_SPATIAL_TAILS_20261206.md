# A single divergence-free pulse field with all finite spacetime Lp norms and no uniform spatial tails

Date: 2026-12-06  
Status: exact function-space counterexample; not a Navier–Stokes solution, DSS profile, or blow-up result.

## Theorem

Fix P>0. There exists a measurable vector field G:(0,P) x R^3 -> R^3 such that:

1. For every s<P, G(s,.) is smooth, compactly supported, and divergence-free.
2. ||G||_{L-infinity(0,P;L2(R3))} <= 1.
3. Integral_0^P ||grad G(s)||_2^2 ds < infinity.
4. For every finite p in [2,infinity), Integral_0^P ||G(s)||_p^p ds < infinity.
5. For every finite R>0, sup_{s<P} Integral_{|y|>R}|G(s,y)|^2 dy = 1.
6. For every p>2 and finite R>0, sup_{s<P} Integral_{|y|>R}|G(s,y)|^p dy = infinity.

Thus one and the same divergence-free field has every finite spacetime Lp norm (p>=2), finite integrated H1 seminorm, and bounded phasewise L2 norm, while failing uniform-in-phase spatial-tail tightness in L2 and every Lp with p>2.

## Construction

Choose phi in C_c^infinity(B(0,1)) so that
psi_0=(partial_2 phi,-partial_1 phi,0) is nonzero. Put psi=psi_0/||psi_0||_2. Then div psi=0, ||psi||_2=1, and psi is smooth and compactly supported.

Set r_n=2^{-n} and ell_n=c 2^{-n^2}, where c>0 is chosen so that sum_n ell_n<P. Choose pairwise disjoint intervals I_n contained in (0,P), of lengths ell_n, arranged consecutively with their only accumulation point at P. For each n choose a_n in C_c^infinity(I_n), 0<=a_n<=1, with max a_n=1. Let x_n=2^{n+2}e_1 and define
[
G(s,y)=sum_{n=1}^infty a_n(s)r_n^{-3/2}
psi((y-x_n)/r_n).
]
At most one term is active at each s. Every s<P has a neighborhood meeting only finitely many I_n, so the sum is locally finite in time away from P. Each spatial slice is smooth, compactly supported, and divergence-free. No continuity at the terminal phase P is asserted.

## Scaling and integrability

On I_n, a change of variables gives
[
||G(s)||_2^2=a_n(s)^2,qquad
||grad G(s)||_2^2=a_n(s)^2r_n^{-2}||grad psi||_2^2,
]
and, for every finite p>=2,
[
||G(s)||_p^p=a_n(s)^p r_n^{3-3p/2}||psi||_p^p.
]
Therefore
[
||G||_{L^infty_sL^2_y}le1,
]
[
int_0^P||grad G(s)||_2^2ds
le c||grad psi||_2^2sum_{nge1}2^{-n^2+2n}<infty,
]
and for each fixed finite p>=2,
[
int_0^P||G(s)||_p^pds
le c||psi||_p^psum_{nge1}2^{-n^2+n(3p/2-3)}<infty.
]
The last series converges because its exponent is a negative quadratic in n plus a fixed linear term. Crucially, the same sequence ell_n works for every finite p; only the convergence constant depends on p.

## Failure of uniform spatial tails

Fix R<infinity. Since |x_n| tends to infinity and r_n tends to zero, the support of the nth pulse lies outside B_R for all sufficiently large n. Choose s_n in I_n with a_n(s_n)=1. Then
[
int_{|y|>R}|G(s_n,y)|^2dy=1,
]
while
[
int_{|y|>R}|G(s_n,y)|^pdy
=r_n^{3-3p/2}||psi||_p^p
=2^{n(3p/2-3)}||psi||_p^p.
]
The L2 tail peak is exactly one. For every p>2, the Lp tail peak diverges as n tends to infinity.

## Consequence for DSS arguments

No implication from the collection
[
G\in L^infty_sL^2_y\cap\bigcap_{2\le p<infty}L^p_{s,y},
\qquad \nabla G\in L^2_{s,y},
\qquad \nabla\cdot G=0
]
to uniform-in-phase spatial-tail tightness is valid on the basis of these bounds alone. This is stronger than a family of p-dependent counterexamples: a single field defeats every finite p simultaneously.

A proof of uniform phase tails for an actual Navier–Stokes similarity profile must therefore use additional PDE information, such as a quantitative time modulus, pressure/elliptic structure, or stability estimate. The existing conditional vorticity Hilbert-triple route is an example of the kind of extra input that can overcome this purely kinematic obstruction, provided its strong profile derivative hypotheses are independently justified.

The construction does not solve Navier–Stokes, satisfy the pressure equation induced by an evolving velocity, or produce a blow-up profile. It is a sharp function-space obstruction only.

## Proof audit

- Divergence-free: psi is a compactly supported curl; translation and scalar dilation preserve zero divergence.
- Spatial smoothness: each time slice has at most one smooth compactly supported pulse.
- Local finiteness: I_n accumulate only at P, so the sum is locally finite on (0,P).
- H1 integral: the exact geometric exponent is -n^2+2n.
- Every finite Lp integral: the exact exponent is -n^2+n(3p/2-3), summable for each fixed finite p.
- Tail lower bounds: for all sufficiently large n, the entire nth support lies outside any prescribed finite ball.
- No PDE evolution or terminal-time regularity is claimed.

## Research disposition

This closes a function-space loophole: even simultaneous spacetime integrability at every finite exponent, plus divergence-free smooth spatial slices and finite integrated gradient energy, does not yield uniform phase tails. The next PDE question is whether the actual similarity equation supplies a quantitative time modulus under weaker hypotheses than a uniform second-derivative envelope.
