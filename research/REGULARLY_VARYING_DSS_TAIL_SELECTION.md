# Regularly varying DSS tails and logarithmic modulation

**Date:** 2026-12-05  
**Status:** conditional asymptotic theorem extending the exact homogeneous-tail selection result.  
**Scope:** exact smooth unforced 3D similarity profiles with discrete orthogonal period closure. This is a profile-tail obstruction, not a profile construction or a blow-up theorem.

## 1. Hypotheses

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) be smooth, globally divergence-free, and solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nu>0.
\]
Assume discrete similarity closure for some \(S>0\) and fixed \(Q\in O(3)\):
\[
W(s+S,y)=QW(s,Q^{-1}y).
\]

Let \(L:(r_0,\infty)\to(0,\infty)\) be measurable, locally bounded, and slowly varying:
\[
\frac{L(\lambda r)}{L(r)}\longrightarrow 1
\quad (r\to\infty)
\]
for every fixed \(\lambda>0\). By the uniform convergence theorem for slowly varying functions, this convergence is uniform for \(\lambda\) in compact subsets of \((0,\infty)\). Potter bounds also imply that, for every \(\varepsilon>0\), \(L(R)=O(R^\varepsilon)\).

For some \(\alpha>0\), suppose
\[
W(s,r\theta)=r^{-\alpha}L(r)A(s,\theta)
+o\!\left(r^{-\alpha}L(r)\right)
\]
uniformly in \(s\in[0,S]\) and \(\theta\in S^2\), with \(A\in C^1_s C^2_\theta\). The little-o is uniform in both variables.

This includes logarithmic modulations \(L(r)=(\log r)^\gamma\) for every real \(\gamma\), as well as many slower oscillatory modulations. The coefficient \(A\) is required to be nonzero for the nontrivial-tail conclusions below.

## 2. Annular normalization

Define
\[
W_R(s,z):=\frac{R^\alpha}{L(R)}W(s,Rz),
\qquad
V(s,z):=|z|^{-\alpha}A(s,z/|z|).
\]
For each compact annulus \(K\Subset\mathbb R^3\setminus\{0\}\),
\[
W_R(s,z)
=|z|^{-\alpha}\frac{L(R|z|)}{L(R)}
 A(s,z/|z|)+o(1)
\longrightarrow V(s,z)
\]
uniformly on \([0,S]\times K\). The uniform convergence theorem is exactly what permits the convergence uniformly over the annulus, rather than only along a fixed ray.

The rescaled pressure is
\[
q_R(s,z):=\frac{R^{\alpha-1}}{L(R)}q(s,Rz).
\]
A direct change of variables gives the exact rescaled profile equation
\[
\partial_s W_R-\nu R^{-2}\Delta_z W_R
+L(R)R^{-1-\alpha}\operatorname{div}_z(W_R\otimes W_R)
+\frac12(z\cdot\nabla_z W_R+W_R)+\nabla_z q_R=0.
\tag{1}
\]

The diffusion coefficient is \(R^{-2}\). The nonlinear coefficient is \(L(R)R^{-1-\alpha}\), which tends to zero: choose \(\varepsilon=(1+\alpha)/2\) in the Potter bound to obtain
\[
L(R)R^{-1-\alpha}
=O\!\left(R^{-(1+\alpha)/2}\right).
\]
No derivative of \(L\) is used.

## 3. Weak annular limit

Take \(\Psi\in C_c^\infty(\mathbb R^3\setminus\{0\};\mathbb R^3)\), set \(\Phi=\nabla_z\times\Psi\), and test (1) against \(\eta(s)\Phi(z)\), where \(\eta\in C_c^\infty(0,S)\). Since \(\operatorname{div}\Phi=0\), the pressure vanishes exactly. Uniform convergence of \(W_R\), together with the two vanishing coefficients above, allows passage to the limit in the distributional identity. Thus
\[
\nabla_z\times\left(
\partial_sV+\frac12(z\cdot\nabla_zV+V)
\right)=0.
\]
Since \(V\) is homogeneous of degree \(-\alpha\), its vorticity
\(\Omega_V=\nabla_z\times V\) satisfies
\[
\partial_s\Omega_V+\frac{1-\alpha}{2}\Omega_V=0.
\tag{2}
\]

The slowly varying factor has disappeared from the limiting equation. The exact orthogonal DSS closure is inherited by \(V\), so the same monodromy argument as in PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md applies: if \(\alpha\ne1\), then \(\Omega_V=0\); if \(\alpha=1\), the leading coefficient is stationary in similarity time.

## 4. Harmonic-gradient classification and global flux

For \(\alpha\ne1\), the limit is curl-free and divergence-free, hence \(V=\nabla h\) for a harmonic scalar on punctured \(\mathbb R^3\). Homogeneity gives degree \(1-\alpha\). The spherical-harmonic eigenvalue equation leaves only the potential exponents \(\alpha=\ell+2\), \(\ell=0,1,\ldots\).

Global smoothness and incompressibility of \(W\) also imply zero flux through every sphere. The annular limit preserves this:
\[
\int_{|z|=1}V(s,z)\cdot n\,dS_z
=\lim_{R\to\infty}
\frac{R^{\alpha-2}}{L(R)}
\int_{|y|=R}W(s,y)\cdot n\,dS_y=0.
\]
At \(\alpha=2\), the only harmonic-gradient mode is the radial monopole \(V=-c|z|^{-2}n\), whose flux is \(-4\pi c\); it is therefore zero. The global zero-flux refinement is unchanged by the slowly varying normalization.

Consequently, a nonzero regularly varying leading tail can occur only for
- \(\alpha=1\), with a similarity-time-independent vortical leading coefficient; or
- \(\alpha=3,4,5,\ldots\), with a curl-free harmonic-gradient multipole.

In particular, every \(0<\alpha<3\), \(\alpha\ne1\), is excluded under the stated hypotheses. This includes the logarithmic energy endpoint \(\alpha=3/2\).

## 5. Logarithmic endpoint consequence

For
\[
W(s,r\theta)=r^{-3/2}(\log r)^\gamma A(s,\theta)
+o\!\left(r^{-3/2}(\log r)^\gamma\right),
\]
with any fixed \(\gamma\in\mathbb R\), the annular normalization is
\(R^{3/2}(\log R)^{-\gamma}W(s,Rz)\). The limit is still a nonzero homogeneous field of degree \(-3/2\) if \(A\ne0\), which the classification forbids.

This also covers logarithmically smaller tails that may have finite kinetic energy. For example, the radial energy integral of this leading term is comparable to
\[
\int^\infty r^{-1}(\log r)^{2\gamma}\,dr,
\]
which converges when \(\gamma<-1/2\). Thus the obstruction is not limited to the non-integrable logarithmic endpoint.

## 6. Approximate profiles

If the profile equation has residual \(\mathcal R\), define
\[
\mathcal R_R(s,z):=\frac{R^\alpha}{L(R)}\mathcal R(s,Rz).
\]
The minimal condition for the weak-limit argument is
\[
\nabla_z\times\mathcal R_R\longrightarrow0
\]
in distributions on every compact annular space-time region. A sufficient \(L^p\) condition, \(1\le p\le\infty\), is
\[
\frac{R^{\alpha-3/p}}{L(R)}
\|\mathcal R\|_{L^p((0,S)\times RK)}
\longrightarrow0,
\]
where \(3/p=0\) for \(p=\infty\). If
\(\mathcal R(s,y)=O(|y|^{-\beta}L(|y|))\) uniformly on large annuli, the normalized residual is \(O(R^{\alpha-\beta})\); hence \(\beta>\alpha\) suffices, while \(\beta=\alpha\) is borderline.

This is a certificate condition for approximate profiles, not evidence that any published approximate profile satisfies it. A finite-radius residual bound does not establish the required limit as \(R\to\infty\).

## 7. Scope and limitations

- The profile must solve the exact unforced equation, be globally smooth and divergence-free, and close after one similarity period up to a fixed orthogonal map.
- The asymptotic must be uniform in similarity time and angle, with a positive slowly varying \(L\) and a nonzero angular coefficient.
- The slowly varying hypothesis includes powers of logarithms and other sub-power modulations, but not arbitrary oscillatory or intermittent tails lacking a regularly varying normalized limit.
- No profile is constructed; no numerical certificate, Lean theorem, or external interval computation is verified.
- This is not a finite-time blow-up construction and does not solve the Clay problem.

**Research value:** this closes a precise class of logarithmically modulated \(r^{-3/2}\) tails left open by the pure-power normalization. It gives a testable far-field condition for any proposed DSS profile or approximate certificate.

## 8. References and reproduction

The slowly varying facts used are the uniform convergence theorem and Potter bounds; see N. H. Bingham, C. M. Goldie and J. L. Teugels, *Regular Variation*, Encyclopedia of Mathematics and its Applications 27, Cambridge University Press, 1987.

Run
~~~sh
python3 -B research/check_regularly_varying_dss_tail_selection.py
~~~
The checker verifies only the rational scaling exponents and endpoint algebra. It does not prove the uniform convergence theorem, Potter bounds, the weak PDE limit, or the spherical-harmonic classification.
