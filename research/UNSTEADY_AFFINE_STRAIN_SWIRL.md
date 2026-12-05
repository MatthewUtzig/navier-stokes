# Time-dependent affine-strain swirl: exact heat reduction and finite-time core collapse

**Date:** 2026-12-05
**Branch:** research/unsteady-affine-strain-swirl-20261205
**Status:** exact unforced Navier–Stokes model in an infinite-energy affine-strain class; classical Burgers-vortex mechanism, not a finite-energy blow-up construction.

## 1. Correction and motivation

The previous similarity draft used \(a'/a=-\sigma\) while the radial strain was
\(u^r=-\sigma r/2\). The correct material radial scale is
\[
\boxed{\frac{a'}a=-\frac{\sigma}{2}}.
\]
The corrected reduction below supersedes the spurious Ornstein–Uhlenbeck equation from that draft.
The resulting heat-kernel representation is the standard dynamically stretched Burgers-vortex
mechanism. It is useful as a baseline and as a check on more complicated candidate mechanisms; it is
not claimed as a new finite-energy singularity.

## 2. Exact full Navier–Stokes affine-strain solution

In cylindrical coordinates, consider
\[
u^r=-\frac{\sigma(t)}2r,\qquad
u^z=\sigma(t)z,\qquad
u^\theta=f(r,t),
\]
where \(f\) is independent of \(z\) and the azimuthal angle. The divergence vanishes:
\[
\frac1r\partial_r(ru^r)+\partial_z u^z=-\sigma+\sigma=0.
\]
The azimuthal equation is
\[
\partial_t f-\frac{\sigma r}{2}\partial_r f-\frac{\sigma}{2}f
=\nu\left(f_{rr}+\frac1r f_r-\frac{f}{r^2}\right). \tag{2.1}
\]
The other two momentum equations are satisfied by choosing
\[
p(r,z,t)=
\left(\frac{\sigma'}4-\frac{\sigma^2}8\right)r^2
+\int_0^r\frac{f(\eta,t)^2}{\eta}\,d\eta
-\frac{\sigma'+\sigma^2}{2}z^2. \tag{2.2}
\]
Indeed, the radial momentum left side is
\[
\left(-\frac{\sigma'}2+\frac{\sigma^2}4\right)r-\frac{f^2}{r}
=-\partial_rp,
\]
and the axial momentum left side is \((\sigma'+\sigma^2)z=-\partial_zp\). The vector Laplacian
of the affine radial component and the scalar Laplacian of the affine axial component vanish. Thus,
whenever \(f\) solves (2.1), this is an exact unforced 3D Navier–Stokes solution for \(t<T\).

It is not a finite-energy solution: the affine components grow linearly in space, and a
\(z\)-independent swirl has infinite total energy along the axis. This is an exact model solution,
not a counterexample to the Clay problem.

## 3. Correct similarity reduction to heat flow

Let \(a(t)>0\) satisfy \(a'/a=-\sigma/2\), define similarity time by
\[
\frac{ds}{dt}=\frac{\nu}{a(t)^2},
\]
and set \(\rho=r/a(t)\), \(f(r,t)=a(t)^{-1}F(\rho,s)\). Substitution in (2.1) gives
\[
F_s=F_{\rho\rho}+\frac1\rho F_\rho-\frac{F}{\rho^2}. \tag{3.1}
\]
The strain terms cancel because the radial material scale is \(a'/a=-\sigma/2\).

Writing \(F=\rho G\) yields
\[
G_s=G_{\rho\rho}+\frac3\rho G_\rho. \tag{3.2}
\]
The radial lift \(G(y,s)=G(|y|,s)\), \(y\in\mathbb R^4\), therefore solves
\[
\partial_sG=\Delta_{\mathbb R^4}G.
\]
For radial \(G_0\in C_c^\infty(\mathbb R^4)\),
\[
G(y,s)=\frac1{(4\pi s)^2}\int_{\mathbb R^4}
e^{-|y-z|^2/(4s)}G_0(z)\,dz. \tag{3.3}
\]
The physical angular velocity is
\[
q(r,t)=\frac{f(r,t)}r=a(t)^{-2}G(r/a(t),s),\qquad
q(0,t)=\partial_r f(0,t)=a(t)^{-2}G(0,s). \tag{3.4}
\]
For nonnegative nonzero \(G_0\), \(G(0,s)>0\) for all \(s>0\). If \(G_0\in L^1(\mathbb R^4)\),
\[
G(0,s)\sim \frac{\int_{\mathbb R^4}G_0}{(4\pi s)^2}\quad(s\to\infty).
\]
This is the zero-circulation compact-swirl case; a nonzero-circulation vortex has a different far-field
tail and is more naturally tracked through its vorticity equation below.

## 4. Vorticity equation and Gaussian core width

Let \(\omega(r,t)=r^{-1}\partial_r(rf)\) be the axial vorticity. Its equation is
\[
\partial_t\omega-\frac{\sigma r}{2}\partial_r\omega
=\sigma\omega+\nu\left(\omega_{rr}+\frac1r\omega_r\right). \tag{4.1}
\]
Set \(\omega(r,t)=a(t)^{-2}\Omega(\rho,s)\) with the same \(a'/a=-\sigma/2\) and
\(ds/dt=\nu/a^2\). The stretching term cancels and
\[
\Omega_s=\Omega_{\rho\rho}+\frac1\rho\Omega_\rho, \tag{4.2}
\]
the two-dimensional radial heat equation.

For Gaussian initial vorticity of circulation \(\Gamma\),
\[
\Omega(\rho,0)=\frac{\Gamma}{4\pi\delta_0^2}
e^{-\rho^2/(4\delta_0^2)},
\]
the solution is
\[
\Omega(\rho,s)=\frac{\Gamma}{4\pi(\delta_0^2+s)}
e^{-\rho^2/[4(\delta_0^2+s)]}.
\]
The physical vorticity core width is
\[
\delta^2(t)=a(t)^2(\delta_0^2+s(t)).
\]
Differentiating and using \(a'/a=-\sigma/2\), \(s'=\nu/a^2\), gives the exact width equation
\[
\boxed{\frac{d}{dt}\delta^2=\nu-\sigma(t)\delta^2.} \tag{4.3}
\]
This is the standard time-dependent Burgers-vortex width law.

## 5. Finite-time collapse under \(\sigma(t)=\mu/(T-t)\)

Let \(\tau=T-t\). Solving (4.3) gives
\[
\delta^2=C\tau^\mu+\frac{\nu}{\mu-1}\tau,\qquad \mu\ne1,
\]
and
\[
\delta^2=\tau\left(C+\nu\log\frac1\tau\right),\qquad \mu=1.
\]
The constants are fixed by the initial core width. For \(\mu>1\), the leading width is proportional to
\(\tau\) (Leray core scaling). For \(0<\mu<1\), a positive \(C\tau^\mu\) term dominates. At
\(\mu=1\), the logarithmic correction appears. In each case the idealized core collapses at \(T\);
the vorticity amplitude is \(\Gamma/(4\pi\delta^2)\).

The constant similarity-strain parameter
\[
b=\frac{\sigma a^2}{2\nu}>0
\]
gives \(a=a_0e^{-bs}\), \(T-t=a_0^2e^{-2bs}/(2\nu b)\), and
\(\sigma(t)=1/(T-t)\). For nonzero circulation, the 2D heat kernel gives
\(\Omega(0,s)\sim\Gamma/(4\pi s)\), hence
\[
\omega(0,t)\asymp\frac{1}{(T-t)\log(1/(T-t))}
\]
up to constants. For compactly supported zero-circulation swirl, (3.3) instead gives the
faster-decaying \(G(0,s)\sim Cs^{-2}\), so the axis angular velocity scales like
\[
q(0,t)\asymp\frac{1}{(T-t)\log^2(1/(T-t))}.
\]
The tail/circulation class matters; the two rates must not be conflated.

## 6. A finite-horizon strain family and circulation dependence

For a useful parameter check, prescribe
\[
b(s)=\frac{\alpha}{1+s},\qquad
a(s)=a_0(1+s)^{-\alpha}.
\]
Then physical time has a finite endpoint exactly when \(\alpha>1/2\):
\[
T-t(s)=\frac{a_0^2}{\nu(2\alpha-1)}(1+s)^{1-2\alpha},
\qquad
\sigma(t)=\frac{2\alpha}{2\alpha-1}\frac1{T-t}.
\]
For nonzero-circulation Gaussian vorticity, \(\Omega(0,s)\asymp s^{-1}\), so
\(\omega(0,t)\asymp(1+s)^{2\alpha-1}\): it diverges for every \(\alpha>1/2\).
For compact zero-circulation swirl, \(G(0,s)\asymp s^{-2}\), so
\(q(0,t)\asymp(1+s)^{2\alpha-2}\): it decays for \(1/2<\alpha<1\), remains order one at
\(\alpha=1\), and grows for \(\alpha>1\). This is a precise warning that the far-field circulation
class changes the core-amplification law.

## 7. Research consequences and limits

1. The stationary smooth-decaying profile is trivial, but dynamic heat profiles are nontrivial.
2. The time-dependent affine-strain Burgers vortex is a known exact model; it is not a new finite-energy
   singularity mechanism.
3. Localizing the affine strain in \(z\) destroys the exact reduction. A valid next step must compute
   the divergence-free correction, pressure, meridional equations, and all cutoff residuals.
4. The more promising extension is the Gibbon–Fokas–Doering class
   \(u=(u_1(x,y,t),u_2(x,y,t),\gamma(x,y,t)z+W(x,y,t))\), where the axial vorticity and axial
   component have coupled geometric information beyond a one-directional Burgers vortex.
5. Numerical evidence in such reduced models is exploratory. A finite-energy 3D Navier–Stokes result
   requires a rigorous localization/stability argument with zero external force.

## References

- H. K. Moffatt and Y. Kimura, *Towards a finite-time singularity of the Navier–Stokes equations.
  Part 1. Derivation and analysis of dynamical system* (2019 preprint), §2.1 and equations (2.8)–(2.11):
  https://www.repository.cam.ac.uk/bitstream/1810/295280/3/Finite_time_singularity.pdf
- J. D. Gibbon, A. S. Fokas and C. R. Doering, *Dynamically stretched vortices as solutions of the
  3D Navier–Stokes equations*, Physica D 132 (1999), 497–510:
  https://www.damtp.cam.ac.uk/user/tf227/gibbon.pdf
- K. Ohkitani and J. D. Gibbon, *Numerical study of singularity formation in a class of Euler and
  Navier–Stokes flows*, Physics of Fluids 12 (2000):
  https://www.ma.imperial.ac.uk/~jdg/OGPoF.pdf
