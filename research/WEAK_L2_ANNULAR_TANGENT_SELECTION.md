# Weak-L2 annular tangent selection for periodic DSS profiles

**Date:** 2026-12-05
**Status:** conditional asymptotic theorem for the exact unforced 3D profile equation, extending the uniform-tail result to weak annular tangent limits.
**Scope:** this is a profile-selection and certificate-audit result. It does not construct a profile or a finite-time blow-up solution.

## 1. Setup and hypotheses

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) be smooth, divergence-free, and solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nu>0.
\]
Assume discrete similarity closure with period \(S>0\) and fixed \(Q\in O(3)\):
\[
W(s+S,y)=QW(s,Q^{-1}y).
\]

Fix \(\alpha>0\) and a sequence \(R_n\to\infty\). Define
\[
W_n(s,z)=R_n^\alpha W(s,R_nz).
\]
Assume:

1. For every compact annulus \(K\Subset\mathbb R^3\setminus\{0\}\),
   \[
   \sup_n\|W_n\|_{L^2((0,S)\times K)}<\infty.
   \]
2. Along a subsequence, \(W_n\rightharpoonup V\) weakly in \(L^2_{\rm loc}\) on space-time annuli.
3. The limit is distributionally homogeneous of degree \(-\alpha\):
   \[
   V(s,\rho z)=\rho^{-\alpha}V(s,z),\qquad \rho>0.
   \]

The homogeneity in item 3 is an explicit tangent-profile hypothesis; it is not implied by weak compactness alone. No uniform-in-\(s\) convergence, pointwise angular asymptotic, or derivative-tail estimate is assumed. The limit is divergence-free and inherits the orthogonal period closure.

## 2. Rescaled weak equation

For \(W_n=R_n^\alpha W(s,R_nz)\), the profile equation becomes
\[
\partial_sW_n+\frac12(z\cdot\nabla W_n+W_n)
-\nu R_n^{-2}\Delta W_n
+R_n^{-1-\alpha}\nabla\cdot(W_n\otimes W_n)
+\nabla q_n=0.
\]
The pressure scaling is immaterial below. Test against \(\eta(s)\Phi(z)\), where
\(\eta\in C_c^\infty(0,S)\), \(\Psi\in C_c^\infty(\mathbb R^3\setminus\{0\};\mathbb R^3)\), and
\(\Phi=\nabla_z\times\Psi\). Then \(\nabla\cdot\Phi=0\), so pressure vanishes exactly.

On each test annulus, the diffusion term is bounded by
\(C R_n^{-2}\|W_n\|_{L^2}\), and the convection term by
\(C R_n^{-1-\alpha}\|W_n\|_{L^2}^2\). Both tend to zero. The linear terms pass to the weak limit. Consequently,
\[
\nabla_z\times\left(
\partial_sV+\frac12(z\cdot\nabla_zV+V)
\right)=0
\]
in distributions. This argument uses only local \(L^2\) boundedness and weak convergence; it does not require strong convergence of \(W_n\otimes W_n\), because its coefficient tends to zero.

Writing \(\Omega=\nabla_z\times V\) and using distributional homogeneity,
\(z\cdot\nabla V=-\alpha V\), gives
\[
\boxed{\partial_s\Omega+\lambda\Omega=0,\qquad
\lambda=\frac{1-\alpha}{2}.}
\tag{1}
\]
The weak limit inherits
\[
\Omega(s+S,z)=\det(Q)\,Q\Omega(s,Q^{-1}z).
\tag{2}
\]

## 3. Main theorem: weak-L2 homogeneous tangent selection

**Theorem.** Under the hypotheses in Section 1, every homogeneous weak annular tangent \(V\) of an exact smooth unforced DSS profile satisfies:

- If \(\alpha\ne1\), then \(\nabla\times V=0\). Hence \(V\) is a divergence-free harmonic gradient on the punctured space. A nonzero such limit can only have \(\alpha=\ell+2\), \(\ell=0,1,2,\ldots\).
- The \(\ell=0\), \(\alpha=2\) radial monopole is excluded by the zero-flux identity inherited from global smooth incompressibility. Thus a nonzero limit with \(\alpha\ne1\) requires \(\alpha=3,4,5,\ldots\).
- If \(\alpha=1\), then \(V\) is independent of similarity time \(s\). This branch may be vortical.

In particular, every such homogeneous weak tangent with \(0<\alpha<3\), \(\alpha\ne1\), is zero. The theorem does not assert that a nonzero homogeneous tangent exists.

## 4. Proof of the classification

Choose a rotation-invariant annulus \(A=\{1<|z|<2\}\). Since \(V\in L^2_{\rm loc}\), its curl belongs to \(H^{-1}(A)\). The orthogonal action in (2) is an isometry of this Hilbert space, including when \(\det Q=-1\). Equation (1) gives
\[
\Omega(s+S)=e^{-\lambda S}\Omega(s).
\]
Taking \(H^{-1}(A)\) norms and using (2) shows
\[
\|\Omega(s)\|_{H^{-1}(A)}
=e^{-\lambda S}\|\Omega(s)\|_{H^{-1}(A)}.
\]
For \(\alpha\ne1\), \(e^{-\lambda S}\ne1\), so \(\Omega=0\) on every annulus.

Now \(\nabla\times V=0\) and \(\nabla\cdot V=0\). The punctured space \(\mathbb R^3\setminus\{0\}\) is simply connected, so distributionally \(V=\nabla h\); also \(\Delta h=0\). Elliptic regularity makes \(h\) smooth away from the origin. Homogeneity gives
\[
h(r,\theta)=r^k a(\theta),\qquad k=1-\alpha,
\]
and the spherical equation is
\[
\Delta_{S^2}a+k(k+1)a=0.
\]
Thus \(k(k+1)=\ell(\ell+1)\) for some integer \(\ell\ge0\). Since \(\alpha>0\) and \(\alpha\ne1\), the decaying possibilities are \(k=-\ell-1\), or \(\alpha=\ell+2\).

For \(\alpha=2\), only \(\ell=0\) occurs and \(V=c|z|^{-2}\theta\). Each \(W_n\) is globally smooth and divergence-free, so its flux through every centered sphere is zero. Equivalently, for every radial \(g\in C_c^\infty((1,2))\),
\[
\int_A W_n(s,z)\cdot\frac{z}{|z|}\,g(|z|)\,dz=0.
\]
Weak \(L^2\) convergence passes this identity to \(V\). For the monopole the left side is \(4\pi c\int_1^2g(r)\,dr\), hence \(c=0\). The first possible nonzero curl-free branch is therefore \(\alpha=3\).

When \(\alpha=1\), (1) gives \(\partial_s\Omega=0\). For almost every pair of times, \(U=V(s_1)-V(s_2)\) is homogeneous of degree \(-1\), divergence-free, and curl-free. It is a harmonic gradient. Its potential has the form \(a\log r+b(\theta)\); homogeneity eliminates angular dependence in \(a\), and harmonicity plus integration over \(S^2\) forces \(a=0\) and \(b\) constant. Thus \(U=0\), so \(V\) is independent of \(s\).

## 5. Quantitative residual stability away from the critical exponent

Suppose instead that the rescaled residual has a weak limit \(\mathcal G\), and that
\(g=\nabla\times\mathcal G\) belongs to
\(L^\infty((0,S);H^{-1}(A))\). Assume its period closure is inherited from the DSS residual. The limiting equation becomes
\[
\partial_s\Omega+\lambda\Omega=g.
\]
Define \((T_Qf)(z)=\det(Q)Qf(Q^{-1}z)\). Because \(A\) is rotation-invariant, \(T_Q\) is unitary on \(H^{-1}(A)\). With \(a=e^{-\lambda S}>0\), \(a\ne1\) lies off the unit circle, so \(T_Q-aI\) is invertible; the period relation gives
\[
(T_Q-aI)\Omega(s)=
\int_s^{s+S}e^{-\lambda(s+S-\tau)}g(\tau)\,d\tau.
\]
The reverse triangle inequality for a unitary operator gives
\(\|(T_Q-aI)^{-1}\|\le |1-a|^{-1}\). Since
\[
\int_0^S e^{-\lambda(S-\tau)}\,d\tau
=\frac{1-e^{-\lambda S}}{\lambda},
\]
we obtain the explicit bound
\[
\boxed{
\|\Omega\|_{L^\infty_sH^{-1}(A)}
\le \frac{1}{|\lambda|}\|g\|_{L^\infty_sH^{-1}(A)}
=\frac{2}{|1-\alpha|}\|g\|_{L^\infty_sH^{-1}(A)}.
}
\tag{3}
\]
The constant is independent of the DSS period \(S\). At \(\alpha=3/2\), it is exactly \(4\). The estimate degenerates as \(\alpha\to1\), correctly identifying the critical branch where period closure supplies no coercivity.

A sufficient residual-vanishing condition in the weak-\(L^2\) setting is
\[
R_n^{\alpha-3/2}
\|\mathcal R\|_{L^2((0,S)\times R_nK)}\longrightarrow0
\]
for every compact annulus \(K\). A pointwise bound
\(|\mathcal R(s,y)|\le C|y|^{-\beta}\) with \(\beta>\alpha\) implies this condition. A finite-radius residual bound alone does not establish the required limit.

## 6. Consequence for the natural \(O(|y|^{-1})\) profile bound

If a candidate profile satisfies
\[
|W(s,y)|\le C(1+|y|)^{-1}
\]
uniformly over one similarity period, then the critical rescalings
\(W_R(s,z)=R\,W(s,Rz)\) are uniformly bounded in \(L^\infty\) on every compact annulus. They therefore have weak \(L^2_{\rm loc}\) subsequential limits. If any such limit is nonzero and homogeneous of degree \(-1\), the theorem forces it to be independent of \(s\).

This is a necessary tail condition for an \(O(|y|^{-1})\) DSS profile, not an assertion that a nonzero homogeneous tangent exists. In particular, the pointwise \(O(|y|^{-1})\) estimate alone does not establish convergence of the rescalings, identify their angular profile, or prove blow-up. The condition gives a concrete target for checking approximate profiles: measure whether the normalized far-field vorticity becomes stationary over a similarity period.
## 7. Relationship to the broader weak-blowdown research

The broader research tree already contains a critical \(\alpha=1\) weak-vorticity blow-down analysis and a velocity-tangent transport/Liouville analysis. Those results retain log-periodic dependence in the joint similarity-time/log-radius variable and do not require a homogeneous velocity tangent.

The present theorem is complementary, not a replacement:

- It treats every \(\alpha>0\), rather than only the critical \(1/|y|\) normalization.
- It assumes only weak \(L^2_{\rm loc}\) compactness of the rescaled velocity, but explicitly requires the selected tangent to be homogeneous.
- For \(\alpha\ne1\), it forces the tangent to be curl-free and restricts its possible homogeneity exponents; the zero-flux condition removes the \(\alpha=2\) monopole.
- At \(\alpha=1\), it recovers time-independence only for a tangent that is exactly homogeneous in space. It does not rule out the more general log-periodic vorticity tangents studied elsewhere.
- The period-independent \(H^{-1}\) residual bound (3) is an additional quantitative stability statement for approximate profiles.

The next mathematical step is to test whether the candidate DSS profile has nonzero homogeneous weak tangents at exponents other than \(1\), and whether its critical \(1/|y|\) vorticity tangent is stationary or genuinely log-periodic. No claim of a blow-up construction follows from this tangent-selection theorem alone.
