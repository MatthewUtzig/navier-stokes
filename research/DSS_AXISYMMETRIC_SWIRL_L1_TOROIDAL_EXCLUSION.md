# Angular-momentum exclusion of the \(l=1\) toroidal DSS tangent

**Date:** 2026-12-05

**Status:** Conditional analytic obstruction and spectral-gap improvement. For a one-sign-swirl axisymmetric Navier–Stokes solution, finite conserved angular momentum and a strict global \(L^6\) similarity-tracking rate exclude the lowest toroidal mode of an odd axisymmetric far-field tangent. Higher toroidal modes are not excluded. This is not a profile-existence or blow-up theorem.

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

## 4. Improved Hodge gap while retaining higher swirl modes

Assume in addition that the cylinder tangent \(F\) is odd under the antipodal map and axisymmetric. The parity rules are those in [DSS_SYMMETRY_IMPROVED_HODGE_GAPS.md](DSS_SYMMETRY_IMPROVED_HODGE_GAPS.md):
- poloidal modes have even degree \(l\ge2\);
- toroidal modes have odd degree \(l\ge1\).

The theorem removes only the toroidal \(l=1\) mode. It does **not** remove higher swirl modes, so the remaining toroidal degrees satisfy \(l\ge3\). With \(A_l=l(l+1)\), the mode ratios obey
\[
R_{l,k}\ge\frac{A_l^2}{A_l+1},\qquad
T_{l,k}\ge A_l.
\]
The smallest remaining poloidal value is \(36/7\), at \(l=2,k=0\); the smallest remaining toroidal value is \(12\), at \(l=3,k=0\). Therefore
\[
\boxed{\displaystyle
\|\mathcal C F\|_{L^2}^2
\ge\frac{36}{7}\|F\|_{L^2}^2
}
\tag{17}
\]
for odd axisymmetric tangents satisfying the one-sign angular-momentum and strict-tracking hypotheses above. This extends the \(36/7\) result from the no-swirl class to a class that permits higher toroidal swirl modes.

**Relation to the periodic coefficient hierarchy.** The \(r^{-1}\) toroidal \(l=1\) term is the degree \(m=-1\) resonant channel in the periodic Fourier-resolvent analysis. This argument supplies an independent global angular-momentum matching condition \(a\equiv0\); it does not rely on nonresonance and does not imply that every degree-\(-1\) component vanishes. The zero-trace global-energy ODE condition \(L>0\) for a singular profile is a separate kinetic-tail constraint and is compatible with nonzero poloidal or higher-toroidal modes.

## 5. Exact scope and remaining obligations

1. The sign condition is on the physical solution: \(\sigma r u_\theta\ge0\). It follows from one-sign initial angular momentum density by the maximum principle for (1), subject to the stated smoothness and decay.
2. The total axial angular momentum must be finite and the integrations by parts in (3) justified.
3. The global similarity tracking rate must be **strictly** faster than \(e^{-s/4}\) in \(L^6\). At \(\kappa=1/4\), (6) is only bounded and the local convergence used in (11) is not obtained.
4. The far-field tangent expansion must be uniform on compact similarity-time periods and angular variables; the coefficient must be continuous and periodic.
5. Axisymmetry and an axis-preserving rotational monodromy are needed to identify the \(m=0\) toroidal \(l=1\) coefficient.
6. Odd parity is needed only for the spectral-gap corollary (17), not for the angular-momentum exclusion itself.
7. This result does not construct the DSS profile, prove the tracking estimate, establish the far-field expansion, or prove finite-time blow-up. It is a conditional obstruction that can be used to reject profile certificates with a nonzero \(l=1\) swirl coefficient.

**Evidence classification:** analytic conditional theorem with an exact-rational scaling/spectral regression. The checker samples even \(2\le l\le64\), odd \(3\le l\le65\), and \(k^2=j/32\) for \(0\le j\le256\); the all-mode lower bound follows from the displayed closed-form modal inequalities, not from this finite grid. The PDE sign and conservation identities are proved in the text; profile existence, tangent convergence, and the strict tracking rate remain external hypotheses.
