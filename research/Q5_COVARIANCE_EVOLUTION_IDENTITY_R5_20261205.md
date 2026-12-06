# Q5 covariance evolution identity and determinant clock

**Status:** R1 exact evolution identity for a scalar transport-diffusion-reaction density. The Q5 application is conditional on writing the exact lifted q-equation in the stated conservative form. This is not a blow-up theorem.

## General covariance identity

Let f>=0 be smooth and sufficiently decaying on R^5, with positive mass and finite second moments, and suppose
[
\partial_t f+\nabla\cdot(Uf)=\nu\Delta f+R.
\tag{1}
]
Define
[
M=\int f,\qquad
\mu=M^{-1}\int x f,\qquad
y=x-\mu,
]
[
S=\int yy^T f,\qquad
\bar U=M^{-1}\int Uf.
]
Assume S is positive definite. Integration by parts gives
[
M'=\int R,
\qquad
\mu'=\bar U+M^{-1}\int yR.
\tag{2}
]
The unnormalized covariance evolves by
[
\boxed{
S'=\int\left[y\otimes(U-\bar U)+(U-\bar U)\otimes y\right]f
+2\nu M I_5
+\int yy^T R.
}
\tag{3}
]
No divergence-free assumption on U is used. In particular, any nonzero div_5 U must remain in R when the q-power equation is written in conservative form.

## Determinant clock

For positive-definite S,
[
\frac{d}{dt}\log\det S=\operatorname{tr}(S^{-1}S').
\tag{4}
]
If U is affine about the moving centroid,
[
U(x,t)=B(t)(x-\mu(t))+\bar U(t),
]
and R=0, then
[
S'=BS+SB^T+2\nu M I_5,
]
hence
[
\boxed{
(\log\det S)'=2\operatorname{tr}B+2\nu M\operatorname{tr}(S^{-1}).
}
\tag{5}
]
More generally, for affine U and a nonzero source R, define R_2=\int yy^TR. Then
[
S'=BS+SB^T+2\nu MI_5+R_2,
\qquad
(\log\det S)'=2\operatorname{tr}B+2\nu M\operatorname{tr}(S^{-1})
+\operatorname{tr}(S^{-1}R_2).
]
The source covariance term can have either sign.

Consequences:

1. For inviscid trace-free affine flow (tr B=0) with R=0, det S is exactly constant. Pure linear incompressible strain changes ellipsoid shape but not its volume.
2. For trace-free affine flow (tr B=0) with nu>0, M>0, and R=0, the diffusion contribution is strictly positive, so det S increases.
3. Therefore the affine-covariant interpolation floor
[
\int f^p\ge K_{5,p}^{\rm aff}
\frac{M^{(7p-5)/2}}{(\det S)^{(p-1)/2}}
]
does not by itself force blow-up under pure affine incompressible strain; diffusion alone weakens this particular lower bound. A blow-up route needs additional non-affine concentration, a source/reaction contribution, or a different PDE coercivity mechanism.

## Exact Q5 power equation bookkeeping

If a real scalar q obeys
[
\partial_t q+U\cdot\nabla q=\nu\Delta q+\alpha q,
]
then f=q^4 satisfies
[
\partial_t f+\nabla\cdot(Uf)
=\nu\Delta f+
(\nabla\cdot U+4\alpha)f
-12\nu q^2|\nabla q|^2.
\tag{6}
]
Thus in (1),
[
R=(\nabla\cdot U+4\alpha)q^4-12\nu q^2|\nabla q|^2.
]
The covariance source term in (3) separates into a potentially sign-indefinite reaction/divergence contribution and a negative-semidefinite gradient sink:
[
R_2=
\int yy^T(\nabla\cdot U+4\alpha)q^4
-12\nu\int yy^Tq^2|\nabla q|^2.
]
If the Q5 drift is affine with velocity-gradient matrix B, the resulting covariance-volume clock is
[
(\log\det S_4)'=
2\operatorname{tr}B+2\nu Z_4\operatorname{tr}(S_4^{-1})
+\operatorname{tr}(S_4^{-1}R_2).
]
For the Q5 convention whose p=4 moment identity is
[
M_4'+6\int A q^4+12\nu I_4=0,
\qquad I_4=\int q^2|\nabla q|^2,
]
the coefficient matching condition is
[
\nabla\cdot U+4\alpha=-6A.
]
Here B is the affine velocity-gradient matrix and A is the scalar coefficient in the Q5 moment identity. This is a bookkeeping check, not an assumed identity: verify it against the exact lifted Q5 equation before applying (3).

## Exact affine sanity check

Take B=diag(1,-1,0,0,0), S=diag(2,3,1,1,1), and nu M=1. Then tr B=0 and
[
\operatorname{tr}\left(S^{-1}(BS+SB^T)\right)=0,
\qquad
2\nu M\operatorname{tr}(S^{-1})=\frac{23}{3}.
]
Thus (5) gives (log det S)'=23/3. In the inviscid case the same trace-free affine flow gives zero determinant derivative.

## Next Q5 obligation

The exact standard axisymmetric swirl specialization and a covariance-weighted Fisher bound for the gradient-sink trace are now recorded in Q5_COVARIANCE_FISHER_EFFECTIVE_RANK_20261205.md. In particular, the q^4 source coefficient is div_5(U)+4 alpha = 2A-8A=-6A, and the viscous part of the log-determinant clock is nonpositive when the inverse-square-root covariance effective rank is at least 8/3.

The remaining obligations are to bound the A q^4 covariance source and the non-affine transport covariance C, including the off-diagonal radial/axial block, on the same actual PDE trajectory. The static affine-covariant and cross-covariance interpolation inequalities become dynamically useful only if these terms yield a favorable determinant or mass clock.
