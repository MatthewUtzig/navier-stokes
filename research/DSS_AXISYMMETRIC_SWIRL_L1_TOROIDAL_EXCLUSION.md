# Full toroidal-tail exclusion from angular momentum for one-sign-swirl DSS tangents

**Date:** 2026-12-05

**Status:** Conditional analytic obstruction and spectral-gap improvement. For a one-sign-swirl axisymmetric Navier–Stokes solution, finite conserved angular momentum and a strict global \(L^6\) similarity-tracking rate force the entire leading \(\rho^{-1}\) toroidal far-field coefficient \(F_\theta\) to vanish, not only its \(l=1\) projection. This does not rule out subleading swirl terms or establish profile existence or blow-up.

## 1. Angular momentum for axisymmetric flow with swirl

Let \(r\) be cylindrical radius, \(z\) the axial coordinate, and \(u_\theta\) the azimuthal velocity. Set
\[
\Gamma(t,r,z)=r u_\theta(t,r,z).
\]
For a smooth axisymmetric solution of the unforced three-dimensional Navier–Stokes equations, the swirl equation gives
\[
\partial_t\Gamma+u_r\partial_r\Gamma+u_z\partial_z\Gamma
=\nu\left(\partial_{rr}-\frac1r\partial_r+\partial_{zz}\right)\Gamma.
\tag{1}
\]
Smooth axis regularity gives \(\Gamma=O(r^2)\) and \(\eta=u_\theta/r\) extends regularly across the axis. The scalar equation
\[
\partial_t\eta+u_r\partial_r\eta+u_z\partial_z\eta+2A\eta
=\nu\Delta_5\eta,\qquad
\Delta_5=\partial_{rr}+\frac3r\partial_r+\partial_{zz},\quad A=u_r/r,
\]
has the standard parabolic maximum principle on every compact time slab where \(A\) is bounded, after an exponential weight absorbs the bounded zeroth-order coefficient. Thus, under the usual decay at spatial infinity, if
\[
\sigma\Gamma(0,r,z)\ge0,\qquad \sigma\in\{-1,1\},
\tag{2}
\]
then \(\sigma\eta(t,r,z)\ge0\), hence \(\sigma\Gamma(t,r,z)\ge0\), for all later times.

The axial angular momentum is
\[
L_z(t)=\int_{\mathbb R^3}\Gamma(t,x)\,dx
=2\pi\int_0^\infty\int_{\mathbb R}\Gamma(t,r,z)\,r\,dz\,dr.
\tag{3}
\]
If this integral is finite initially and the solution has sufficient decay, it is conserved. Indeed, axisymmetric incompressibility gives
\[
\partial_r(ru_r)+\partial_z(ru_z)=0,
\]
so the transport contribution to \(dL_z/dt\) vanishes. The diffusion contribution reduces to
\[
2\pi\nu\int_{\mathbb R}\left[
r\partial_r\Gamma-2\Gamma
\right]_{r=0}^{r=\infty}dz=0,
\]
using \(\Gamma(0,z)=0\) and decay at infinity.

Consequently, for every bounded annulus \(A\subset\mathbb R^3\),
\[
0\le \sigma\int_A\Gamma(t,x)\,dx\le \sigma L_z,
\tag{4}
\]
where \(\sigma L_z\) is a fixed finite number. A natural invariant class is \(\eta_0=u_{\theta,0}/r\ge0\), since then \(\Gamma_0=r^2\eta_0\ge0\).

## 2. Similarity tracking and the physical tail

Let
\[
\tau=T-t=e^{-s},\qquad y=x/\sqrt{\tau},\qquad
V_u(s,y)=\sqrt{\tau}\,u(T-\tau,\sqrt{\tau}\,y).
\]
Suppose a candidate backward-DSS profile \(V\) satisfies the global tracking estimate
\[
\|V_u(s)-V(s)\|_{L^6(\mathbb R^3)}
\le C e^{-\kappa s},\qquad \kappa>\frac14.
\tag{5}
\]
Define its physical reconstruction
\[
u_{\rm prof}(t,x)=\tau^{-1/2}V(s,x/\sqrt{\tau}).
\]
The exact \(L^6\) scaling gives, for each fixed \(R<\infty\),
\[
\|u(t)-u_{\rm prof}(t)\|_{L^6(B_R)}
\le C e^{-(\kappa-1/4)s}\longrightarrow0
\quad(t\uparrow T).
\tag{6}
\]
The strict inequality \(\kappa>1/4\) is essential here.

Assume the axisymmetric far-field tangent has the uniform expansion
\[
V_\theta(s,\rho,\theta)
=\rho^{-1}F_\theta(\xi,\theta)+o(\rho^{-1}),
\qquad \xi=\log\rho-\frac{s}{2},
\tag{7}
\]
as \(\rho\to\infty\), uniformly in one similarity period and on the sphere. Here \(\rho=|y|\), \(\theta\) is the polar angle, and \(F_\theta\) is the azimuthal component of the cylinder tangent. Assume the rotational monodromy preserves the symmetry axis. Then the axisymmetric \(m=0\) coefficient
\[
a(\xi)=\frac{3}{8\pi}
\int_{\mathbb S^2}\sin\theta\,F_\theta(\xi,\theta)\,d\omega
\tag{8}
\]
is continuous and periodic with the cylinder period \(L=P/2\). It is exactly the coefficient of the \(l=1\) toroidal harmonic \(\sin\theta\,e_\phi\), because
\[
\int_{\mathbb S^2}\sin^2\theta\,d\omega=\frac{8\pi}{3}.
\]
Higher axisymmetric toroidal degrees are orthogonal to this projection.

For every fixed physical annulus \(0<r_-<|x|<r_+<\infty\), (7) and the similarity change of variables yield
\[
u_{{\rm prof},\theta}(t,\varrho,\theta)
=\varrho^{-1}F_\theta(\log\varrho,\theta)+o(\varrho^{-1})
\tag{9}
\]
uniformly on that annulus as \(t\uparrow T\). In particular, the angular-momentum density of the reconstructed tail has spherical average
\[
\int_{\mathbb S^2}\varrho\sin\theta\,
u_{{\rm prof},\theta}(t,\varrho,\theta)\,d\omega
=\frac{8\pi}{3}a(\log\varrho)+o(1).
\tag{10}
\]
## 3. Exclusion of a nonzero \(l=1\) toroidal coefficient

**Theorem.** Under (1)–(7), finite conserved \(L_z\), and the one-sign condition (2), the coefficient \(a\) in (8) vanishes identically.

**Proof.** Fix a bounded annulus \(A=\{r_-<|x|<r_+\}\). By (6), Hölder's inequality, and boundedness of the cylindrical radius on \(A\),
\[
\left|\int_A r\,(u_\theta-u_{{\rm prof},\theta})\,dx\right|
\le \|r\|_{L^{6/5}(A)}
\|u-u_{\rm prof}\|_{L^6(A)}
\longrightarrow0.
\tag{11}
\]
Thus the physical local angular momentum converges to the reconstructed profile-tail integral. Equations (9)–(10) give
\[
\lim_{t\uparrow T}\int_A\Gamma(t,x)\,dx
=\frac{8\pi}{3}\int_{r_-}^{r_+}\varrho^2a(\log\varrho)\,d\varrho.
\tag{12}
\]
By (2) and sign preservation, the left side has sign \(\sigma\). Since (12) holds for every annulus, continuity of \(a\) implies
\[
\sigma a(\xi)\ge0\qquad\text{for every }\xi\in\mathbb R.
\tag{13}
\]

Suppose \(a\) is not identically zero. Its periodicity, continuity, and (13) imply that for some \(\xi_0\),
\[
C_a:=\int_{\xi_0-L}^{\xi_0}e^{3\xi}\sigma a(\xi)\,d\xi>0.
\tag{14}
\]
Choose \(R_n=e^{\xi_0+nL}\). On the last logarithmic period,
\[
\int_{R_ne^{-L}}^{R_n}
\varrho^2\sigma a(\log\varrho)\,d\varrho
=e^{3(n-1)L}C_a
=c_a R_n^3,
\tag{15}
\]
where \(c_a=C_a e^{-3(\xi_0+L)}>0\) is independent of \(n\). For large \(n\), this annulus lies outside the fixed inner radius in (12). Equations (12) and (15) therefore imply
\[
\lim_{t\uparrow T}\sigma\int_{\{r_-<|x|<R_n\}}\Gamma(t,x)\,dx
\ge \frac{8\pi}{3}c_aR_n^3.
\tag{16}
\]
But (4) bounds the left side by the same finite conserved number \(\sigma L_z\), independently of \(n\). Letting \(n\to\infty\) is a contradiction. Hence \(a\equiv0\). \(\square\)

The argument does not require the \(l=1\) coefficient to have one sign a priori. The physical one-sign condition and local \(L^6\) convergence force its sign; periodicity then makes every nonzero coefficient carry angular momentum growing like \(R^3\).

## 4. Sign inheritance removes the entire leading toroidal tangent

The preceding theorem gives \(a\equiv0\). The same hypotheses yield a stronger conclusion: the full leading azimuthal coefficient \(F_\theta\), not just its \(l=1\) projection, vanishes.

**Lemma.** Under (1)–(9), \(\sigma F_\theta=0\) almost everywhere on the cylinder tangent. If the tangent representative is continuous, the equality holds pointwise.

**Proof.** Fix a compact physical annulus \(A=\{r_-<|x|<r_+\}\). By sign preservation, \(\sigma u_\theta(t)\ge0\). For real-valued functions, if \(f\ge0\), then \(g_-\le |g-f|\), where \(g_-=\max\{-g,0\}\). Apply this with \(f=\sigma u_\theta(t)\) and \(g=\sigma u_{{\rm prof},\theta}(t)\). Equation (6) gives
\[
\left\|\big(\sigma u_{{\rm prof},\theta}(t)\big)_-\right\|_{L^6(A)}
\le
\|u_\theta(t)-u_{{\rm prof},\theta}(t)\|_{L^6(A)}
\longrightarrow0.
\tag{18}
\]
By the uniform expansion (9), \(u_{{\rm prof},\theta}(t)\) converges uniformly on \(A\) to
\[
\varrho^{-1}F_\theta(\log\varrho,\theta).
\]
The negative part of this limit is therefore zero almost everywhere on \(A\). A countable cover by compact annuli gives
\[
\sigma F_\theta(\xi,\theta)\ge0
\quad\text{for almost every }(\xi,\theta).
\tag{19}
\]
For almost every \(\xi\), use \(a(\xi)=0\) and (8):
\[
0=\sigma a(\xi)
=\frac{3}{8\pi}\int_{\mathbb S^2}
\sin\theta\,\sigma F_\theta(\xi,\theta)\,d\omega.
\tag{20}
\]
The integrand is nonnegative and \(\sin\theta>0\) away from the axis, a set of full spherical measure. Hence \(F_\theta(\xi,\cdot)=0\) almost everywhere on \(\mathbb S^2\) for almost every \(\xi\). This is exactly the vanishing of the toroidal component in the tangent's \(L^2_{\rm loc}\) class. Continuity, when available, upgrades it to pointwise vanishing. \(\square\)

The logical distinction is important: the finite-angular-momentum argument first kills the signed \(l=1\) projection; the closedness of the one-sign cone under the strong local \(L^6\) tracking then makes the whole angular profile one-signed. A one-signed angular profile with zero \(l=1\) projection must vanish. This excludes every toroidal harmonic at the leading \(\rho^{-1}\) order, while leaving possible faster-decaying swirl in the remainder of (7) untouched.

## 5. Improved Hodge gap after full toroidal-tail exclusion

Assume in addition that the cylinder tangent \(F\) is odd under the antipodal map and axisymmetric. The parity rules are those in [DSS_SYMMETRY_IMPROVED_HODGE_GAPS.md](DSS_SYMMETRY_IMPROVED_HODGE_GAPS.md):
- poloidal modes have even degree \(l\ge2\);
- toroidal modes have odd degree \(l\ge1\).

The lemma above removes **all** toroidal modes from the leading tangent, including the higher odd degrees. Thus only the poloidal mode ratios remain:
\[
R_{l,k}\ge\frac{A_l^2}{A_l+1},\qquad A_l=l(l+1).
\]
The smallest remaining value is \(36/7\), attained at \(l=2,k=0\). Therefore
\[
\boxed{\displaystyle
\|\mathcal C F\|_{L^2}^2
\ge\frac{36}{7}\|F\|_{L^2}^2
}
\tag{21}
\]
for odd axisymmetric tangents satisfying the one-sign angular-momentum and strict-tracking hypotheses above. The earlier toroidal lower bound \(T_{l,k}\ge12\) after removing \(l=1\) is consistent but no longer needed: no toroidal leading mode survives.

**Relation to the periodic coefficient hierarchy.** The argument removes the complete leading toroidal coefficient function in (7), including the degree \(m=-1\) resonant \(l=1\) channel and all higher angular harmonics at that same radial order. It does not rule out subleading toroidal terms in the \(o(\rho^{-1})\) remainder, nor swirl confined to the physical core. The zero-trace global-energy ODE condition \(L>0\) for a singular profile is a separate kinetic-tail constraint.

## 6. Exact scope and remaining obligations

1. The sign condition is on the physical solution: \(\sigma r u_\theta\ge0\). It follows from one-sign initial angular momentum density by the maximum principle for (1), subject to the stated smoothness and decay.
2. The total axial angular momentum must be finite and the integrations by parts in (3) justified.
3. The global similarity tracking rate must be **strictly** faster than \(e^{-s/4}\) in \(L^6\). At \(\kappa=1/4\), (6) is only bounded and the local convergence used in (11) is not obtained.
4. The far-field tangent expansion must be uniform on compact similarity-time periods and angular variables; the coefficient must be continuous and periodic.
5. Axisymmetry and an axis-preserving rotational monodromy are needed to identify the \(m=0\) toroidal \(l=1\) coefficient.
6. Odd parity is needed only for the spectral-gap corollary (21), not for the angular-momentum or full-toroidal sign-inheritance conclusions.
7. This result does not construct the DSS profile, prove the tracking estimate, establish the far-field expansion, or prove finite-time blow-up. It is a conditional obstruction that can be used to reject profile certificates with any nonzero leading toroidal far-field coefficient. It does not exclude faster-decaying swirl in the remainder or swirl in the core.

**Evidence classification:** the angular-momentum theorem and the full-toroidal sign-inheritance corollary are analytic conditional arguments. The exact-rational checker verifies the scaling thresholds, angular projection normalization, logarithmic shell scaling, and the existing modal inequalities; it does not numerically verify the sign-inheritance lemma. The all-mode poloidal lower bound follows from the displayed closed-form inequality, not from a finite grid. The PDE sign and conservation identities are proved in the text; profile existence, tangent convergence, and the strict tracking rate remain external hypotheses.
