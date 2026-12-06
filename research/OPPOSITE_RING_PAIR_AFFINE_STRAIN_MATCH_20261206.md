# Opposite vortex-ring pair as a finite-energy source of local affine strain

**Date:** 2026-12-06
**Status:** exact thin-filament Biot–Savart axis expansion and scale match; no ring-collapse dynamics proved.

## 1. Axis strain from an opposite coaxial pair

For a thin circular vortex filament of radius R, circulation Γ, centered at z=z0, the induced axial velocity on the symmetry axis is
\[
u_z(z)=\frac{\Gamma R^2}{2(R^2+(z-z_0)^2)^{3/2}}.
\]
Take two equal-radius rings at z=±d, with circulation −Γ on the lower ring z=−d and +Γ on the upper ring z=+d. Their axial velocities cancel at the origin, but their derivatives add:
\[
u_z(0)=0,\qquad
\partial_z u_z(0)=\alpha
=\frac{3\Gamma R^2d}{(R^2+d^2)^{5/2}}>0.
\]
Near the axis, axisymmetry and incompressibility therefore give
\[
u_z=\alpha z+O(|x|^2/R^2),\qquad
u_r=-\frac{\alpha r}{2}+O(|x|^2/R^2).
\]
This is exactly the local affine strain used in the unsteady Gaussian Burgers-vortex model. Opposite circulation cancels the leading far-field circulation, so a pair of smooth finite-core rings is a plausible finite-energy strain source (unlike an infinite affine background).

For d=R=L,
\[
\alpha=\frac{3\Gamma}{2^{5/2}L^2}.
\]

## 2. Match to the exact Gaussian core scaling

The unsteady Gaussian Burgers-vortex model requires
\[
\alpha(t)=\frac{\kappa}{T-t},\qquad
a^2(t)=\frac{4\nu(T-t)}{\kappa-1},\qquad \kappa>1.
\]
If the ring pair keeps Γ fixed and d=R=L, matching its axis strain to α gives
\[
L^2(t)=\frac{3\Gamma(T-t)}{\kappa 2^{5/2}}.
\]
### Radial motion: a two-ring obstruction

The radial velocity induced on a target ring by a source ring is
\[
u_r=\frac{\Gamma_s R_s h}{4\pi}\int_0^{2\pi}
\frac{\cos\phi\,d\phi}
{(R_t^2+R_s^2-2R_tR_s\cos\phi+h^2)^{3/2}},\qquad h=z_t-z_s.
\]
For equal radii the integral is strictly positive by pairing each \(\cos\phi=t>0\) contribution with its \(-t\) partner. The prefactor h makes the kernel odd in the target-source separation. For the chosen orientation (lower source \(-\Gamma\), upper source \(+\Gamma\)), the upper target has h=+2d and is driven inward by the lower negative ring; the lower target has h=−2d and is driven inward by the upper positive ring. **Both rings contract at the same instantaneous radial rate.** Reversing both circulations makes both expand and reverses the axial strain. This is an encouraging radial sign match, but does not yet establish self-similar collapse: the axial separation dynamics, especially self-induced translation, must also be matched.

### Same-sign pair: corrected radial sign

If both rings have the same circulation sign, the odd dependence on h reverses the radial contribution on the lower target. For example, with \(\Gamma_-=-A\), \(\Gamma_+=-B\), the upper ring is driven inward by the lower source, but the lower ring is driven outward by the upper source. Unequal strengths can still make the axial strain positive in a comoving frame, but this sign choice does not contract both radii. The opposite-sign orientation in Section 1 is the useful one for simultaneous inward radial motion.

The core-to-ring scale ratio is then time-independent:
\[
\left(\frac aL\right)^2
=\frac{4\kappa 2^{5/2}}{3(\kappa-1)Re_\Gamma},
\qquad Re_\Gamma=\frac\Gamma\nu.
\]
Thus the Burgers core is geometrically smaller than the ring scale when
\[
Re_\Gamma>\frac{4\kappa 2^{5/2}}{3(\kappa-1)}.
\]
For κ=3 this threshold is approximately 11.31; substantially larger Reynolds number is needed for a strong slender-core separation.

## 3. General equal-radius ring-array sign lemma

The radial-kernel pairing argument gives a useful general statement. For equal-radius rings at distinct axial positions \(z_i\), the radial velocity of ring i is
\[
\dot R_i=\sum_{j\ne i}\Gamma_j\,\operatorname{sgn}(z_i-z_j)\,K(|z_i-z_j|),\qquad K(h)>0\quad(h>0).
\]
The sign depends on both source circulation and whether the source lies above or below the target. For a lower ring with negative circulation and an upper ring with positive circulation, both radial contributions are inward. At an axial observation point \(z_c\), the strain is
\[
\partial_z u_z(z_c)=\frac{3R^2}{2}\sum_j
\frac{\Gamma_j(z_j-z_c)}{(R^2+(z_j-z_c)^2)^{5/2}}.
\]
The radial-contraction inequalities and the strain-sign condition must therefore be solved together; circulation sign alone is insufficient. The lower-negative/upper-positive pair in Section 1 is the minimal two-ring configuration satisfying both instantaneous requirements: inward radial motion of both rings and positive axial extension.

### Three-ring example

A central ring can be added to the useful lower-negative/upper-positive pair. Take equal radii R and centers at z=−d,0,+d, with
\[
\Gamma_-=-A,\qquad \Gamma_0=C_0,\qquad \Gamma_+=B,
\quad A,B>0.
\]
The axis strain at the origin is
\[
\alpha(0)=\frac{3R^2d}{2(R^2+d^2)^{5/2}}(\Gamma_+-\Gamma_-)
=\frac{3R^2d(A+B)}{2(R^2+d^2)^{5/2}}>0.
\]
Writing K(h)>0 for the equal-radius radial kernel at positive separation, the three radial rates are
\[
\dot R_-=-C_0K(d)-BK(2d),\quad
\dot R_0=-(A+B)K(d),\quad
\dot R_+=-AK(2d)+C_0K(d).
\]
All three are inward whenever
\[
-\frac{B K(2d)}{K(d)}<C_0<\frac{A K(2d)}{K(d)}.
\]
In particular C0=0 gives inward motion of the two outer rings and of a passive central material loop. Because the axial kernel is even in h, a centered ring at z=0 induces the same axial velocity on both outer rings; it translates the pair but does not change their separation. Thus this central ring can tune radial motion but cannot by itself overcome the outer pair's self-induced separation. An off-center auxiliary ring or a larger asymmetric array is needed. This is an instantaneous thin-filament sign result only: axial drift, self-induction, finite-core corrections and the evolution of d/R have not been solved. Simultaneous \(\dot R_i<0\) does not prove self-similar finite-time collapse.

## 4. Why this is a useful bridge

- The affine strain need not be imposed from infinity: a correctly oriented opposite-sign coaxial pair or a tuned multi-ring configuration can generate the required local strain tensor in a comoving frame.
- The matched length scale is \(L(t)\asymp\sqrt{T-t}\), the same parabolic scale as the Gaussian core radius.
- The local swirl core has \(\|\omega\|_\infty\asymp(T-t)^{-1}\), so the inner model has the desired BKM divergence.
- Closed finite-core rings have finite energy; circulation signs and strengths can be chosen to create a nonzero axial strain while cancelling or controlling far-field moments.

## 5. The missing dynamical lemma

The axis expansion does **not** show that the ring pair shrinks with \(L^2\propto T-t\). Two rings can translate, leapfrog, deform, reconnect, or disperse. The actual ring-to-ring Biot–Savart velocity at each filament, including radial motion and finite-core corrections, must be computed and shown to produce the required collapse while preserving the positive axis strain.

For the lower-negative/upper-positive pair, mutual induction drives the rings toward one another axially, while each ring's self-induced translation drives them apart. For equal radii R and d=R, the dimensionless mutual axial kernel obeys
\[
K_z=\frac1{4\pi}\int_0^{2\pi}
\frac{1-\cos\phi}{[4+2(1-\cos\phi)]^{3/2}}\,d\phi
\leq\frac1{16\sqrt2}\approx0.0442,
\]
using that \(x/(4+2x)^{3/2}\) is increasing on \([0,2]\). The standard thin-core self-induction coefficient is \(S\approx[\log(8R/\delta)-1/4]/(4\pi)\), which is at least \((\log8-1/4)/(4\pi)\approx0.1455\) when \(\delta\leq R\). Thus this approximation predicts \(S>K_z\): the rings separate axially even while both radii contract. The simple two-ring pair therefore fails the required self-similar shape condition in this thin-core regime. A central core or additional rings must supply enough axial attraction to overcome self-induction. A self-similar collapse requires \(\dot d/d=\dot R/R<0\), not merely \(\dot R<0\). The required result is a coupled modulation system for ring radius R(t), separation d(t), ring circulation Γ(t), core radius a(t), and core circulation. It must include:
1. mutual-induction radial velocities of both rings;
2. viscous circulation change on material loops;
3. finite-core and curvature corrections;
4. pressure and nonlocal interactions with the central Gaussian core;
5. a finite-energy bound for the complete ring-pair/core configuration.

The thin-filament formula is only the leading-order strain at the axis. It is not a proof of finite-time collapse or Navier–Stokes blow-up.

### Conditional parabolic collapse scaling

For equal radii and separation \(h=\eta R\), the radial kernel has the form \(K(h)=k_r(\eta)/R\), where \(k_r(\eta)>0\). If a ring array maintained a fixed dimensionless shape and fixed circulations, its common radial law would therefore be \(\dot R=-C_\Gamma/R\), giving \(R^2\propto T-t\). Its central strain would scale like \(\alpha\sim\Gamma/R^2\sim(T-t)^{-1}\), exactly the rate required by the Gaussian Burgers core. The core radius also obeys \(a^2\propto T-t\), so \(a/R\sim\sqrt{\nu/\Gamma}\) remains constant. This is a scaling match only: the equal-radius two-ring examples above do not preserve their shape because unequal strengths produce unequal radial rates. The fixed-shape ring-array ODE is the next unresolved finite-dimensional problem. In dimensionless variables \(R_i=\rho_i L(t)\), \(z_i=z_c(t)+\zeta_i L(t)\), and \(\dot L=-c/L\), define
\[
K_r=\frac{\rho_s\Delta\zeta}{4\pi}\int_0^{2\pi}\frac{\cos\phi\,d\phi}{D^{3/2}},\qquad
K_z=\frac{\rho_s}{4\pi}\int_0^{2\pi}\frac{\rho_s-\rho_t\cos\phi}{D^{3/2}}\,d\phi,
\]
with \(D=\rho_t^2+\rho_s^2-2\rho_t\rho_s\cos\phi+\Delta\zeta^2\). A self-similar filament configuration must solve
\[
-c\rho_i=\sum_{j\ne i}\Gamma_jK_r(i,j),\qquad
-c\zeta_i+V=\sum_{j\ne i}\Gamma_jK_z(i,j)+\Gamma_iS_i,
\]
where \(S_i\) is the dimensionless self-induction term fixed by the core ratio \(\delta_i/R_i\), and V is the comoving translation. The center-strain condition is
\[
\frac32\sum_j\frac{\Gamma_j\rho_j^2(\zeta_j-\zeta_c)}{(\rho_j^2+(\zeta_j-\zeta_c)^2)^{5/2}}=2c\kappa,
\]
so that the induced strain matches \(\alpha=\kappa/(T-t)\) when \(L^2=2c(T-t)\). This algebraic fixed-point system is a concrete target for a bounded Python search, followed by a Zig implementation if the search becomes CPU-bound.

## 6. Exact scale checks

For d=R, \(\alpha\propto\Gamma/L^2\). If \(L^2\propto T-t\), then \(\alpha\propto(T-t)^{-1}\), and the Gaussian-core law gives \(a^2\propto T-t\). The ratio a/L remains constant, so the inner-core approximation does not become asymptotically better unless the initial Reynolds number is already large or the ring geometry is modified to improve the scale separation.

**Conclusion:** an opposite coaxial ring pair supplies the correct sign and tensor structure of the local affine strain at leading order. The unsolved part is proving that the finite-energy ring dynamics actually generate the required parabolic collapse.
