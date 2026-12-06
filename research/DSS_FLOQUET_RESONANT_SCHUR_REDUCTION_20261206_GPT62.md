# Resonant Schur reduction for the DSS Floquet profile operator

**Date:** 2026-12-06
**Parent:** commit b071c93a74f09b312e1d760b4acbba87fb7ac7e2
**Status:** abstract operator lemma; applicability to a particular Navier–Stokes profile operator remains conditional on proving boundedness/domain hypotheses.

## Theorem

Let H=K⊕N be an orthogonal decomposition of Hilbert spaces, with K=ker(D) and N=K^perp. Suppose D=0 on K and D_N:=D|_{D(D)∩N}:D(D)∩N→N is bijective with bounded inverse R:N→N. For the C19 half-period Floquet operator above, R exists and ||R||≤S/(2π).

Let V:D(D)→H be bounded on H, and write its blocks
[
A=P_KV|_K,quad B=P_KV|_N,quad C=P_NV|_K,quad F=P_NV|_N.
]
Define E=D_N+F on D(D)∩N. If
[
|R F|_{N	o N}<1,
]
then E is bijective and
[
E^{-1}=(I+RF)^{-1}R,qquad
|E^{-1}|le rac{|R|}{1-|R||F|}.
]
Define the resonant Schur complement
[
S_K=A-BE^{-1}C:K	o K.
]
Then (L=D+V) is bijective from (Koplus(D(D)cap N)) to (Koplus N) if and only if (S_K) is bijective on K. In particular, invertibility of the nonresonant block E alone is not sufficient.

## Proof

In K⊕N coordinates,
[
L=egin{pmatrix}A&B\ C&Eend{pmatrix}.
]
For prescribed (f,g), the N equation is (Cx+Ey=g), hence (y=E^{-1}(g-Cx)). Substitution into the K equation gives
[
(A-BE^{-1}C)x=f-BE^{-1}g.
]
Thus unique solvability for every (f,g) is equivalent to unique solvability of the resonant equation with operator (S_K). The Neumann condition gives
(E=D_N(I+RF)) on the domain, and the displayed inverse follows. The norm estimate is the geometric-series bound.

## Floquet-specific quantitative threshold

Using (|R|le S/(2pi)), a sufficient condition for nonresonant invertibility is
[
|Q V Q|<2pi/S.
]
If the perturbation is block-diagonal in angular parity, the even-angular nonresonant sector permits the sharper sufficient threshold
[
|Q_{m even}VQ_{m even}|<4pi/S.
]
These are only sufficient conditions for E. The resonant Schur complement (S_K) still has to be controlled. In the full Navier–Stokes linearization, the required boundedness of V on the chosen Hilbert space and preservation of the operator domain must be proved rather than assumed.

## Research consequence

This gives a precise next target for a candidate discretely self-similar blow-up profile:
1. identify the resonant Fourier subspace K (all even angular indices with q=-j/2);
2. derive the exact pressure-projected nonlinear/linearized operator blocks A,B,C,F;
3. prove a norm bound on RF small enough to invert E, or use a more refined resolvent argument;
4. analyze the infinite-dimensional effective operator S_K.

A proof that only estimates nonresonant denominators but does not solve the resonant Schur equation is incomplete.

## Reproducibility

Run `python3 -B research/check_dss_floquet_schur_identity_20261206.py`. The script checks the finite-dimensional block determinant identity with exact rational arithmetic; the Hilbert-space theorem is proved above.
