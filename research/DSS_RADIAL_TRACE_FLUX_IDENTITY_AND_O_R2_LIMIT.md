# DSS radial L2 trace: period-averaged flux identity and O(r^-2) limit

**Date:** 2026-12-05  
**Status:** conditional derivation from the profile equation and uniform tail bounds.  
**Purpose:** derive the radial-trace estimate needed to produce positive mean-annular L3 mass.

## 1. Profile assumptions

Let \(W(s,y)\) solve
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\tag{1.1}
\]
Assume backward discrete self-similarity with period \(P\), possibly up to a fixed orthogonal rotation. Since balls and spheres are rotation-invariant, the spherical and ball integrals below are \(P\)-periodic in \(s\).

Assume uniform tail bounds
\[
|W(s,y)|\le C_0(1+r)^{-1},\quad
|\nabla W(s,y)|\le C_1(1+r)^{-2},\quad
|\nabla^2W(s,y)|\le C_2(1+r)^{-3},
\tag{1.2}
\]
and decaying pressure bounds
\[
|q(s,y)|\le C_q(1+r)^{-2},\qquad
|\nabla q(s,y)|\le C_{\nabla q}(1+r)^{-3}.
\tag{1.3}
\]
The pressure bounds follow from the separate pressure-kernel lemma when the pressure is the decaying Leray solution with no additional harmonic-gradient component.

Define the phase average \(\langle F\rangle=P^{-1}\int_0^P F(s)ds\) and
\[
S(R)=\left\langle\int_{\mathbb S^2}|RW(s,R\omega)|^2d\omega\right\rangle.
\tag{1.4}
\]

## 2. Period-averaged local energy identity

Take the dot product of (1.1) with \(W\):
\[
\partial_s\frac{|W|^2}{2}
+\frac{|W|^2}{2}
+\frac14y\cdot\nabla|W|^2
-W\cdot\Delta W
+W\cdot\nabla\frac{|W|^2}{2}
+W\cdot\nabla q=0.
\]
Integrate over \(B_R\) and average over one DSS period. The \(\partial_s\) term vanishes because the ball integral is periodic.

For the linear similarity terms, the divergence theorem gives
\[
\int_{B_R}\left(\frac{|W|^2}{2}
+\frac14y\cdot\nabla|W|^2\right)dy
=\frac14\left(
R\int_{\partial B_R}|W|^2dS
-\int_{B_R}|W|^2dy
\right).
\]
By polar coordinates and (1.4),
\[
\left\langle\int_{\partial B_R}|W|^2dS\right\rangle=S(R),
\qquad
\left\langle\int_{B_R}|W|^2dy\right\rangle
=\int_0^R S(r)dr.
\]
The diffusion, nonlinear transport and pressure terms give
\[
\boxed{
\frac14\left(RS(R)-\int_0^R S(r)dr\right)
+\mathcal E(R)+\mathcal F(R)=0,
}
\tag{2.1}
\]
where
\[
\mathcal E(R)=
\left\langle\int_{B_R}|\nabla W|^2dy\right\rangle
\]
and
\[
\mathcal F(R)=
\left\langle\int_{\partial B_R}
\left[-W\cdot\partial_rW
+\frac12(W\cdot n)|W|^2
+q(W\cdot n)\right]dS\right\rangle.
\tag{2.2}
\]

## 3. Bounds on the volume and boundary terms

From (1.2),
\[
\mathcal E'(R)=
\left\langle\int_{\partial B_R}|\nabla W|^2dS\right\rangle
=O(R^{-2}).
\tag{3.1}
\]
Also \(\mathcal E(R)\) converges to a finite limit because
\[
\int_R^\infty r^2(1+r)^{-4}dr=O(R^{-1}).
\]

Each boundary term in (2.2) is \(O(R^{-1})\):
\[
\int_{\partial B_R}|W||\partial_rW|dS=O(R^{-1}),
\]
\[
\int_{\partial B_R}|W|^3dS=O(R^{-1}),
\qquad
\int_{\partial B_R}|q||W|dS=O(R^{-1}).
\]
Differentiating the spherical representations of these terms and using (1.2)–(1.3) gives
\[
\boxed{
\mathcal F(R)=O(R^{-1}),
\qquad
\mathcal F'(R)=O(R^{-2}).
}
\tag{3.2}
\]
For example,
\[
\frac{d}{dR}\left(R^2\int_{\mathbb S^2}
W\cdot\partial_rW\,d\omega\right)
=O(R^{-2}),
\]
because the differentiated terms are bounded by
\(R|W||\partial_rW|\), \(R^2|\partial_rW|^2\), and
\(R^2|W||\partial_{rr}W|\), each of order \(R^{-2}\).

## 4. Radial trace derivative and limit

Define
\[
H(R)=RS(R)-\int_0^R S(r)dr.
\]
Then \(H'(R)=RS'(R)\). Equation (2.1) yields
\[
H(R)=-4(\mathcal E(R)+\mathcal F(R)).
\]
Differentiating and applying (3.1)–(3.2),
\[
R S'(R)=-4(\mathcal E'(R)+\mathcal F'(R))
=O(R^{-2}).
\]
Therefore
\[
\boxed{S'(R)=O(R^{-3}).}
\tag{4.1}
\]
The Type-I bound in (1.2) makes \(S(R)\) bounded. Since \(S'\) is integrable at infinity, a finite limit \(L_0=\lim_{R\to\infty}S(R)\) exists, and integrating (4.1) gives
\[
\boxed{
S(R)=L_0+O(R^{-2}).
}
\tag{4.2}
\]

This is precisely the radial trace estimate used in
`DSS_RADIAL_L2_TRACE_TO_MEAN_ANNULAR_L3.md`.

## 5. What remains to establish a positive trace

The flux identity proves existence of the limit and the \(O(R^{-2})\) rate under (1.2)–(1.3). It does not by itself prove \(L_0>0\).

The nonzero-trace step must be supplied separately. One route is to show that \(L_0=0\), together with (4.2), forces the recurrent profile to vanish by a Liouville/unique-continuation argument or by the stronger profile theorem already available.

Thus the full chain is:

1. Verify the profile tail bounds and decaying pressure normalization.
2. Apply the period-averaged flux identity to obtain \(S(R)=L_0+O(R^{-2})\).
3. Prove \(L_0>0\) for a nonzero recurrent profile.
4. Apply Hölder and logarithmic radial averaging to obtain the mean-annular L3 lower bound.
5. Apply the direct mean-annulus transfer to obtain positive-measure-time L3 blowup rate.

No pointwise-in-phase radial trace limit is required.
