# Explicit peak-enstrophy amplitude bound under the formal polynomial-tail profile hypotheses

**Date:** 2026-12-05
**Status:** conditional necessary estimate for the profile class in the formal theorem statement; not a profile construction or a blow-up theorem.

## 1. Exact target class

Let \(W(s,y)\) and \(q(s,y)\) be smooth and solve the unforced three-dimensional profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Assume similarity-periodicity up to an orthogonal map \(Q\):
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,
\]
and the uniform bounds
\[
|\nabla^j W(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad
|\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
These are the stronger bounds recorded for \`PeriodicSimilarityProfileExists\` in \`lean/README.md\`. In particular, \(\nabla W,\nabla^2W\in L^2(\mathbb R^3)\). The velocity itself need not belong to \(L^2\); no unweighted kinetic-energy pairing is used below.

Set
\[
A=\nabla W,\quad S=\frac12(A+A^{\mathsf T}),\quad
\Omega=\frac12(A-A^{\mathsf T}),\quad \omega=\nabla\times W,
\]
and
\[
X(s)=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\Delta W(s)\|_2,\qquad G(s)=X(s)^2.
\]
Orthogonal similarity-periodicity preserves these scalar norms, so \(X,Y,G\) are \(P\)-periodic.

## 2. The enstrophy identity is justified by the polynomial tails

Taking the curl of the profile equation gives
\[
\partial_s\omega-\nu\Delta\omega+(W\cdot\nabla)\omega
-(\omega\cdot\nabla)W
+\frac12(y\cdot\nabla)\omega+\omega=0.
\]
The decay assumptions imply \(\omega=O(r^{-2})\) and
\(\nabla\omega=O(r^{-3})\), so \(\omega\in H^1(\mathbb R^3)\).
Moreover, the vorticity equation gives
\(\partial_s\omega\in L^2_{\rm loc}(ds;H^{-1}(\mathbb R^3))\): the diffusion is in \(H^{-1}\),
while \(W\cdot\nabla\omega\), \((\omega\cdot\nabla)W\), and
\((y\cdot\nabla)\omega\) are in \(L^2\) under the stated tails.
The standard \(H^{-1},H^1\) chain rule therefore justifies the enstrophy
time derivative.

Pair the vorticity equation with \(\chi_R\omega\), where
\(\chi_R(y)=\chi(|y|/R)\), \(\chi=1\) on \(B_1\), and \(\chi=0\) outside
\(B_2\). The only spatial cutoff errors are:

| Contribution | Annular factors | Order |
|---|---|---:|
| Diffusion | \(R^{-1}R^{-2}R^{-3}R^3\) | \(O(R^{-3})\) |
| Transport | \(R^{-1}R^{-1}R^{-4}R^3\) | \(O(R^{-3})\) |
| Similarity drift | \(R^0R^{-4}R^3\) | \(O(R^{-1})\) |

The shell volume is \(O(R^3)\). The drift term uses
\[
\frac14\int\chi_R\,y\cdot\nabla|\omega|^2
=-\frac34\int\chi_R|\omega|^2
-\frac14\int(y\cdot\nabla\chi_R)|\omega|^2.
\]
The amplitude term \(+\omega\) then leaves the positive coefficient
\(+\frac14\|\omega\|_2^2\). All displayed cutoff errors vanish.

For divergence-free \(W\), homogeneous Sobolev/Plancherel identities give
\[
\|\omega\|_2^2=\|\nabla W\|_2^2=G,\qquad
\|\nabla\omega\|_2^2=\|\Delta W\|_2^2=Y^2.
\]
Using \(N=-\int\omega\cdot S\omega\), proved in Section 3, the limit is
\[
\boxed{\frac12G'(s)+\nu Y(s)^2+N(s)+\frac14G(s)=0.}
\]
This derivation uses only the vorticity equation and the polynomial tails;
it does not pair the velocity with itself or require \(W\in L^2\).

## 3. Betchov identity under the same tails

For each fixed \(s\), put \(F=(W\cdot\nabla)W\). The hypotheses give
\[
F=O(r^{-3}),\qquad \omega=O(r^{-2}),\qquad S=O(r^{-2}).
\]
Since \(-\Delta W=\nabla\times\omega\), use
\[
\nabla\cdot(F\times\omega)
=\omega\cdot(\nabla\times F)-F\cdot(\nabla\times\omega).
\]
With the radial cutoff, the boundary term
\[
\int \nabla\chi_R\cdot(F\times\omega)
\]
is \(O(R^{-3})\). Also,
\[
\nabla\times F=(W\cdot\nabla)\omega-(\omega\cdot\nabla)W.
\]
The cutoff transport term is
\[
\int\chi_R\,\omega\cdot(W\cdot\nabla)\omega
=-\frac12\int\nabla\chi_R\cdot W\,|\omega|^2=O(R^{-3}).
\]
The limits therefore give
\[
\boxed{N(s)=-\int_{\mathbb R^3}\omega\cdot S\omega\,dy.}
\]
The skew part \(\Omega\) contributes zero to \(\omega\cdot(\nabla W)\omega\).

A direct algebraic expansion of \(A=S+\Omega\), using
\[
\Omega^2=\frac14(\omega\otimes\omega-|\omega|^2I),
\qquad \operatorname{tr}S=0,
\]
gives the pointwise identity
\[
\operatorname{tr}(A^{\mathsf T}A^2)
=\operatorname{tr}(S^3)-\frac14\omega\cdot S\omega.
\]
The cubic-gradient integrand in \(N\) is \(\operatorname{tr}(A^{\mathsf T}A^2)\). Integrating and combining the two representations of \(N\) yields
\[
\boxed{
\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy
=-\frac34\int_{\mathbb R^3}\omega\cdot S\omega\,dy,
\qquad
N(s)=\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy.
}
\]
This is the Betchov identity in the present convention. The pointwise matrix formula is local; the factor \(4/3\) is an integrated consequence of the vorticity formulation. The relative-periodic rapid-decay identity is also recorded in `research/RELATIVE_PERIODIC_PROFILE_ENSTROPHY_INVARIANCE.md`; the additional result here is the polynomial-tail justification and the explicit Sobolev peak-amplitude obstruction.

## 4. Exact strain norms and an explicit Sobolev constant

For divergence-free \(W\) with \(\nabla W,\nabla^2W\in L^2\), Plancherel in homogeneous Sobolev spaces gives
\[
\boxed{
\|S(s)\|_2^2=\frac12X(s)^2,\qquad
\|\nabla S(s)\|_2^2=\frac12Y(s)^2.
}
\]
Indeed, at frequency \(\xi\), \(\xi\cdot\widehat W(\xi)=0\) and
\[
\widehat S(\xi)=\frac{i}{2}
\big(\xi\otimes\widehat W+\widehat W\otimes\xi\big),
\quad
|\widehat S|^2=\frac12|\xi|^2|\widehat W|^2.
\]
Multiplication by \(|\xi|^2\) gives the second identity. The polynomial decay excludes nonzero polynomial ambiguities at frequency zero.

For symmetric trace-free \(3\times3\) matrices, the eigenvalue constraint
\(\lambda_1+\lambda_2+\lambda_3=0\) implies the sharp inequality
\[
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|_F^3.
\]
Equality is attained for eigenvalues \((2a,-a,-a)\). Hence
\[
|N(s)|\le\frac4{3\sqrt6}\|S(s)\|_3^3.
\]

Use the sharp three-dimensional Sobolev inequality
\[
\|f\|_6\le
\left(\frac4{3\pi^2}\right)^{1/3}\|\nabla f\|_2.
\]
Interpolation between \(L^2\) and \(L^6\), applied to \(|S|\) with
\(|\nabla|S||\le|\nabla S|\), gives
\[
\|S\|_3
\le\left(\frac4{3\pi^2}\right)^{1/6}
\|S\|_2^{1/2}\|\nabla S\|_2^{1/2}
=\left(\frac4{3\pi^2}\right)^{1/6}
\frac{(XY)^{1/2}}{\sqrt2}.
\]
Combining the estimates and simplifying the constants yields the explicit bound
\[
\boxed{
|N(s)|\le\frac{2}{9\pi}\,
X(s)^{3/2}Y(s)^{3/2}.
}
\]
The factor \(1/\sqrt6\) in the strain cubic inequality is sharp. The Sobolev interpolation step supplies a rigorous explicit constant; the resulting combined amplitude threshold is not asserted to be globally optimal.

## 5. Necessary peak-amplitude threshold

Because \(X\) is continuous and \(P\)-periodic, it attains a maximum \(X_*=X(s_*)>0\). At that point \(G'(s_*)=0\), so the enstrophy identity gives
\[
\nu Y_*^2+\frac14X_*^2=-N(s_*)=|N(s_*)|
\le\frac{2}{9\pi}X_*^{3/2}Y_*^{3/2}.
\]
Here \(Y_*>0\), since otherwise the left side is positive and the right side is zero. Put \(r=Y_*/X_*>0\). Rearrangement gives
\[
X_*\ge\frac{9\pi}{2}
\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\]
The scalar expression is minimized at \(r^2=3/(4\nu)\), where its value is \((4\nu/3)^{3/4}\). Therefore every profile in the stated class must satisfy
\[
\boxed{
\max_{s\in[0,P]}\|\nabla W(s)\|_2
\ge\frac{9\pi}{2}\left(\frac{4\nu}{3}\right)^{3/4}.
}
\]
For \(\nu=1\), the right side is approximately \(17.54148833\).

This is a necessary lower bound on the peak \(L^2\) gradient amplitude. It does not contradict the profile hypotheses: they impose no upper bound on this norm. It can reject a proposed profile only if a rigorous certificate proves an upper bound below the displayed threshold.

## 6. Verification and scope

\`check_betchov_sobolev_polynomial_tail.py\` provides:
- exact-rational checks of the pointwise strain/vorticity decomposition on trace-free matrices;
- exhaustive small-matrix checks of the sharp trace-free symmetric cubic inequality, including its equality case;
- exact rational checks of the cutoff error exponents;
- numerical regression of the Sobolev coefficient and the one-variable minimizer.

These checks are regression aids, not substitutes for the analytic arguments. The proof uses the formal profile's polynomial decay, not Schwartz decay, and never assumes \(W\in L^2\).

The result does **not** verify the unpublished numerical certificate, construct the DSS profile, establish its stability, or independently prove the profile-to-smooth-data implication. It is a new necessary condition for auditing that implication and any candidate profile. The main remaining numerical opportunity is to enclose \(\max_s\|\nabla W(s)\|_2\) rigorously and compare it with this threshold.

