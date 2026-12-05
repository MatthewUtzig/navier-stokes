# Zero flux and the canonical spherical Hodge correction

**Date:** 2026-12-05  
**Status:** proved functional-analytic lemma; no smoothness at the origin is required. This strengthens the hypotheses used by \`DSS_LOGARITHMIC_SOLENOIDAL_CUTOFF_20261205.md\`.

## 1. Distributional zero-flux theorem

Let $W\in L^1_{\mathrm{loc}}(\mathbb R^3;\mathbb R^3)$ satisfy
$$
\nabla\cdot W=0
\quad\text{in }\mathcal D'(\mathbb R^3).
$$
For almost every $r>0$, define the spherical flux
$$
\Phi(r)=r^2\int_{S^2}W(r,\theta)\cdot\theta\,d\theta.
$$

**Claim:** $\Phi(r)=0$ for almost every $r>0$.

**Proof.** For any $\zeta\in C_c^\infty((0,\infty))$, the radial test function $\zeta(|x|)$ is smooth and supported away from the origin. Distributional incompressibility gives
$$
0=\int_{\mathbb R^3}W\cdot\nabla\zeta(|x|)\,dx
=\int_0^\infty\Phi(r)\zeta'(r)\,dr.
$$
Thus $\Phi'=0$ distributionally on $(0,\infty)$, so $\Phi=C$ almost everywhere for some constant $C$.

Now choose $\zeta\in C_c^\infty([0,\infty))$ that is identically one near $r=0$ and vanishes for large $r$. The radial function $\zeta(|x|)$ is smooth on all of $\mathbb R^3$ because it is constant near the origin. Testing the global divergence equation gives
$$
0=\int_0^\infty C\zeta'(r)\,dr
=C(\zeta(\infty)-\zeta(0))=-C.
$$
Hence $C=0$. \(\square\)

Consequently, for almost every radius,
$$
\boxed{\int_{S^2}rW_r(r,\theta)\,d\theta=0.}
$$
This is exactly the compatibility condition for the mean-zero spherical Poisson problem used by the logarithmic solenoidal cutoff. The result requires only local integrability and global distributional incompressibility; smoothness at the origin is unnecessary.
## 2. Canonical angular potential

Let $g\in L^2(S^2)$ have zero mean. Let $\varphi$ be the unique mean-zero weak solution of
$$
\Delta_{S^2}\varphi=g,
\qquad \int_{S^2}\varphi\,d\theta=0,
$$
and set
$$
\Psi=\nabla_{S^2}\varphi.
$$
Then $\operatorname{div}_{S^2}\Psi=g$.

Expand in an orthonormal spherical-harmonic basis:
$$
g=\sum_{\ell\ge1}\sum_{m=-\ell}^{\ell}g_{\ell m}Y_{\ell m},
\qquad
\Delta_{S^2}Y_{\ell m}=-\lambda_\ell Y_{\ell m},
\quad \lambda_\ell=\ell(\ell+1).
$$
The zero-mean condition removes the $\ell=0$ mode. Therefore
$$
\varphi=-\sum_{\ell\ge1,m}\frac{g_{\ell m}}{\lambda_\ell}Y_{\ell m},
\qquad
\Psi=-\sum_{\ell\ge1,m}\frac{g_{\ell m}}{\lambda_\ell}
\nabla_{S^2}Y_{\ell m}.
$$
Using $\|\nabla_{S^2}Y_{\ell m}\|_2^2=\lambda_\ell$,
$$
\boxed{
\|\Psi\|_{L^2(S^2)}^2
=\sum_{\ell\ge1,m}\frac{|g_{\ell m}|^2}{\ell(\ell+1)}
\le\frac12\|g\|_{L^2(S^2)}^2.
}
$$

The integrated Bochner identity on the unit sphere gives
$$
\|\nabla_{S^2}\Psi\|_2^2
=\|\Delta_{S^2}\varphi\|_2^2-\|\nabla_{S^2}\varphi\|_2^2
=\|g\|_2^2-\|\Psi\|_2^2.
$$
Hence the intrinsic tangent-field norm satisfies the exact identity
$$
\boxed{\|\Psi\|_{H^1(TS^2)}=\|g\|_{L^2(S^2)}.}
$$
In particular, by the two-dimensional Sobolev embedding, for every finite $p$,
$$
\|\Psi\|_{L^p(S^2)}\le C_p\|g\|_{L^2(S^2)}.
$$
## 3. Minimality and Hodge decomposition

The field $\Psi$ is not merely one possible solution of $\operatorname{div}_{S^2}X=g$: it is the unique solution of minimum angular $L^2$ norm.

Indeed, if $X$ is any tangential $L^2$ field with $\operatorname{div}_{S^2}X=g$, write $X=\Psi+Y$. Then $\operatorname{div}_{S^2}Y=0$, and
$$
\langle\Psi,Y\rangle_{L^2}
=\int_{S^2}\nabla_{S^2}\varphi\cdot Y\,d\theta
=-\int_{S^2}\varphi\,\operatorname{div}_{S^2}Y\,d\theta=0.
$$
Thus
$$
\boxed{\|X\|_2^2=\|\Psi\|_2^2+\|Y\|_2^2\ge\|\Psi\|_2^2,}
$$
with equality only for $Y=0$.

For a leading DSS tail $A(\theta)=A_r\theta+A_T$ satisfying
$$
A_r+\operatorname{div}_{S^2}A_T=0,
\qquad \int_{S^2}A_r=0,
$$
let $\Psi_A=\nabla_{S^2}\Delta_{S^2}^{-1}A_r$. Then
$$
A_T=-\Psi_A+T_A,
\qquad \operatorname{div}_{S^2}T_A=0.
$$
This is the spherical Hodge decomposition of the tangential coefficient. The radial coefficient is balanced by the unique minimum-$L^2$ gradient component; the divergence-free tangential component is irrelevant to the cutoff-divergence cancellation.

## 4. Consequence for the logarithmic cutoff

For a globally distributionally divergence-free profile, the zero-flux theorem makes $g(s,r,\cdot)=rW_r(s,r,\cdot)$ mean-zero for almost every $r$, even if the profile is initially known only in a weak class. The angular correction
$$
B=-\partial_r\chi\,\nabla_{S^2}\Delta_{S^2}^{-1}(rW_r)
$$
is therefore canonically defined for almost every radius.

The spectral and Sobolev estimates also give a direct version of the correction bound. If
$$
\sup_{r\in[\rho,\rho e^\ell]}\|rW_r(r,\cdot)\|_{L^2(S^2)}\le M,
$$
then
$$
\|B\|_{L^3(\mathbb R^3)}^3
\le C M^3\int_\rho^{\rho e^\ell}|\partial_r\chi|^3r^2\,dr
\le C M^3\ell^{-2}.
$$
Thus $\|B\|_3\le CM\ell^{-2/3}$ follows from an angular $L^2$ bound alone; a pointwise angular bound on $\Psi$ is not needed for this $L^3$ estimate.

## 5. Scope and limitations

1. Global distributional incompressibility is essential. If the equation is imposed only on $\mathbb R^3\setminus\{0\}$, the flux may be a nonzero constant; distributionally this is precisely a point-source term $C\delta_0$.
2. The angular potential is minimal in $L^2(S^2)$, not asserted to minimize every $L^p$ norm.
3. The result establishes compatibility and sharp angular control for the cutoff operator. It does not construct a DSS profile, verify the paper's stability threshold, or prove Navier–Stokes blow-up.

**Research consequence:** the zero-flux and angular-potential steps in the logarithmic localization argument can be justified at the distributional weak-profile level. The canonical correction has an explicit spherical-harmonic spectrum and an exact $H^1(TS^2)$ bound.
