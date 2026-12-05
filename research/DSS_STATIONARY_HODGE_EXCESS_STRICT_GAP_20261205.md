# A strict Hodge-excess gap for stationary homogeneous DSS tails

**Date:** 2026-12-05  
**Status:** conditional compactness theorem; nonquantitative gap, not a profile-existence theorem or blow-up proof.  
**Parents:** `SPHERICAL_HODGE_GAP_FOR_CRITICAL_DSS_TAIL.md` and `DSS_HODGE_EQUALITY_STOKESLET_OBSTRUCTION_20261205.md`.

## 1. Objective

The sharp angular Hodge inequality gives
[
D(A):=\|\mathcal C A\|_{L^2(S^2)}^2
-\frac43\|A\|_{L^2(S^2)}^2\ge0.
]
Its nullspace is the finite-dimensional degree-one poloidal Stokeslet family
[
\mathcal E_1=\{A_b(\theta)=b+(b\cdot\theta)\theta:b\in\mathbb R^3\}.
]
The preceding far-field calculation shows that no nonzero member of \(\mathcal E_1\) satisfies the stationary homogeneous unforced profile equation. This note combines that exclusion with the spherical-harmonic spectral gap to obtain a **strict, but non-explicit, positive lower bound** on (D(A)) for normalized stationary profiles.

## 2. Conditional theorem

Fix viscosity \(\nu>0\) and amplitude \(m>0\). Consider smooth divergence-free homogeneous fields
[
V_A(x)=|x|^{-1}A(x/|x|),\qquad
\|A\|_{L^2(S^2)}=m,
]
which solve, distributionally on \(\mathbb R^3\setminus\{0\}\),
[
-\nu\Delta V_A+(V_A\cdot\nabla)V_A+\nabla Q=0
]
for some scalar pressure (Q). Then there exists
[
\delta=\delta(\nu,m)>0
]
such that
[
\boxed{D(A)\ge\delta.}
]
The theorem is conditional on the exact stationary homogeneous coefficient equation. It applies to a DSS profile only when the differentiated far-field asymptotics justify that equation.

## 3. Spectral coercivity near the equality family

Write the divergence-free angular field as
[
A=a\theta+B,\qquad a=-\operatorname{div}_{S^2}B,
\qquad
B=\nabla_{S^2}\psi+\theta\times\nabla_{S^2}\chi.
]
For a spherical-harmonic eigenvalue \(\lambda_\ell=\ell(\ell+1)\), the poloidal and toroidal contributions to (D(A)) have coefficients
[
d_p(\lambda)=\lambda^3-\frac43(\lambda^2+\lambda)
=\frac{\lambda(3\lambda+2)(\lambda-2)}3,
]
[
d_t(\lambda)=\lambda^2-\frac43\lambda
=\frac{\lambda(3\lambda-4)}3.
]
Only the poloidal \(\ell=1\) mode has zero excess. For poloidal \(\ell\ge2\), \(\lambda\ge6\), and for toroidal \(\ell\ge1\), \(\lambda\ge2\), both coefficients are strictly positive.

For a poloidal mode, the ambient-vector H1(S2) norm obeys

    ||A_psi||_H1^2 <= 2 lambda^3 + 7 lambda^2 + lambda
                   <= (115/36) lambda^3 <= (69/16) d_p(lambda), lambda >= 6.

For a toroidal mode, ||A_chi||_H1^2 = lambda^2 + lambda <= (9/2) d_t(lambda) for lambda >= 2. Applying ||X+Y||^2 <= 2||X||^2 + 2||Y||^2 to the poloidal and toroidal sums gives the explicit estimate

    ||A - Pi_E1 A||_H1(S2)^2 <= 10 D(A).                 (1)

The poloidal bound uses ||grad(lambda psi theta)||_2^2 = lambda^3 + 2 lambda^2 and ||grad(grad psi)||_2^2 = lambda^2, followed by the triangle-square inequality. The toroidal identity follows from the Bochner identity on S2. This supplies the compactness input.

## 4. Contradiction proof of a strict gap

Assume no positive \(\delta(\nu,m)\) exists. Then there is a sequence (A_n) of stationary homogeneous solutions with
[
\|A_n\|_2=m,\qquad D(A_n)\to0.
]
By (1), the component orthogonal to \(\mathcal E_1\) tends to zero strongly in (H^1(S^2)). The projections \(\Pi_{\mathcal E_1}A_n\) lie in a bounded subset of a finite-dimensional space, so a subsequence converges. Thus, after passing to a subsequence,
[
A_n\to A_*\quad\text{strongly in }H^1(S^2),
\qquad A_*\in\mathcal E_1,
\qquad \|A_*\|_2=m>0.
]

On any fixed annulus \(1<|x|<2\), the associated homogeneous fields converge strongly in (H^1). In three dimensions, (H^1\hookrightarrow L^4) on this bounded annulus. Since divergence-free fields satisfy
[
(V\cdot\nabla)V=\operatorname{div}(V\otimes V),
]
the nonlinear term is continuous from (H^1\) to (H^{-1}\) there. The Laplacian is also continuous from (H^1\) to (H^{-1}\). Taking curl of the stationary equation eliminates pressure and passes to the limit in distributions:
[
-\nu\Delta(\nabla\times V_{A_*})
+\nabla\times((V_{A_*}\cdot\nabla)V_{A_*})=0.
\tag{2}
]

But (A_*\in\mathcal E_1\) is a nonzero Stokeslet mode. Its Laplacian is a gradient, so
[
\Delta(\nabla\times V_{A_*})=0.
]
Its convective acceleration has nonzero curl:
[
\nabla\times((V_{A_*}\cdot\nabla)V_{A_*})
\ne0.
]
This contradicts (2). Therefore the infimum of (D(A)) over the normalized stationary class is strictly positive.

## 5. What the theorem buys us

- It upgrades the sharp geometric inequality from (D(A)\ge0) to (D(A)\ge\delta(\nu,m)>0) on the stationary homogeneous solution class.
- It proves that a stationary unforced far-field coefficient cannot even approach the degree-one Hodge-equality family while keeping fixed nonzero amplitude.
- It gives a certificate target: any proposed asymptotic coefficient should have Hodge excess bounded away from zero once the stationary coefficient equation and normalization are certified.

## 6. Limitations and next tasks

1. The gap is nonquantitative: the compactness contradiction does not compute \(\delta\).
2. The vector-spherical-harmonic estimate (1) should be expanded into a fully explicit norm calculation before formalization.
3. The actual DSS profile must be shown to possess the differentiated angular asymptotics and pressure coefficient needed to derive the stationary homogeneous equation.
4. This does not exclude time-dependent leading tails if the order-(r^{-1}) profile equation does not force \(\partial_sA=0\).
5. It does not rule out nonstationary, nonhomogeneous, or oscillatory far-field structures.

**Classification:** conditional nonquantitative strict spectral gap for stationary homogeneous solutions; no blow-up conclusion.
