# Correction: constant-strain swirl similarity profile

**Date:** 2026-12-05
**Status:** corrected derivation; supersedes the earlier version of this note.

## 1. Factor-of-two correction

The affine strain used here is
\[
u^r=-\frac{\sigma(t)}2r,\qquad u^z=\sigma(t)z.
\]
A material radial scale therefore satisfies
\[
\boxed{\ a'(t)/a(t)=-\sigma(t)/2\ },
\]
not \(a'/a=-\sigma\). The earlier draft used the latter scale despite the factor \(1/2\) in \(u^r\). That produced a spurious drift/reaction term in the similarity ODE. The earlier ODE and its claimed monotonicity proof are withdrawn.

## 2. Correct similarity equation

The azimuthal equation is
\[
\partial_t f-\frac{\sigma r}{2}\partial_r f-\frac{\sigma}{2}f
=\nu\left(f_{rr}+\frac1r f_r-\frac{f}{r^2}\right).
\]
Set \(a'/a=-\sigma/2\), \(ds/dt=\nu/a^2\), \(\rho=r/a\), and
\[
f(r,t)=a(t)^{-1}F(\rho,s).
\]
The stretching term and the derivative of \(a^{-1}\) cancel exactly, giving
\[
F_s=F_{\rho\rho}+\frac1\rho F_\rho-\frac{F}{\rho^2}. \tag{2.1}
\]
Writing \(F=\rho G\) gives
\[
G_s=G_{\rho\rho}+\frac3\rho G_\rho. \tag{2.2}
\]
Thus \(G\), lifted radially to \(\mathbb R^4\), solves the ordinary four-dimensional heat equation. There is no constant-\(\lambda\) Ornstein–Uhlenbeck drift in this correctly scaled variable.

## 3. Correct stationary-profile rigidity

A stationary \(F\) solves
\[
F''+\frac1\rho F'-\frac{F}{\rho^2}=0.
\]
The two independent solutions are \(\rho\) and \(\rho^{-1}\), so
\[
F(\rho)=A\rho+B/\rho.
\]
Smoothness of the swirl at the axis forces \(B=0\); decay at infinity forces \(A=0\). Hence there is no nonzero stationary profile that is both smooth at the axis and decays at infinity.

Equivalently, (2.2) at stationarity has \(G=A+B/\rho^2\); regularity at zero forces \(B=0\), and decay at infinity forces \(A=0\). This stationary no-go remains true, but its correct proof is harmonic, not the monotonicity argument in the earlier draft.

## 4. Dynamic profiles

For \(G_0\in C_c^\infty(\mathbb R^4)\) radial, the dynamic profile is
\[
G(y,s)=\frac1{(4\pi s)^2}\int_{\mathbb R^4}
e^{-|y-z|^2/(4s)}G_0(z)\,dz.
\]
This is a genuine time-dependent profile and is not covered by the stationary no-go. For nonnegative nonzero \(G_0\), the heat kernel gives \(G(0,s)>0\) for every \(s>0\).

The physical angular velocity is
\[
q(r,t)=\frac{f(r,t)}r=a(t)^{-2}G(r/a(t),s).
\]
Its axis value is \(q(0,t)=a(t)^{-2}G(0,s)\). Its behavior depends jointly on the imposed strain (through \(a\)) and the heat decay of \(G\).

## 5. Vorticity cross-check

The axial vorticity \(\omega=(1/r)\partial_r(rf)\) has the scaling
\[
\omega(r,t)=a(t)^{-2}\Omega(r/a(t),s),
\]
where \(\Omega_s=\Omega_{\rho\rho}+\rho^{-1}\Omega_\rho\), the two-dimensional radial heat equation. For Gaussian initial vorticity, the physical core width \(\delta(t)\) obeys
\[
\boxed{\ \frac{d}{dt}\delta^2=\nu-\sigma(t)\delta^2\ }.
\]
This is the standard time-dependent Burgers-vortex width equation. It is derived directly by writing \(\delta^2=a^2(\delta_0^2+s)\).

For \(\sigma(t)=\mu/(T-t)\), the width has the forms
\[
\delta^2=C(T-t)^\mu+\frac{\nu}{\mu-1}(T-t),\quad \mu\ne1,
\]
and
\[
\delta^2=(T-t)\left(C+\nu\log\frac1{T-t}\right),\quad \mu=1,
\]
with constants fixed by initial data. These cases distinguish the power-law and logarithmic core-collapse regimes.

## 6. Scope

This is the classical affine-strain/Burgers-vortex model. The affine background is not finite energy, and a \(z\)-independent vortex has infinite total energy along the axis. The model does not prove blow-up from finite-energy initial data for the unforced 3D Navier–Stokes equations.

## References

- H. K. Moffatt and Y. Kimura, *Towards a finite-time singularity of the Navier–Stokes equations. Part 1. Derivation and analysis of dynamical system* (2019 preprint), §2.1, especially equations (2.8)–(2.11): https://www.repository.cam.ac.uk/bitstream/1810/295280/3/Finite_time_singularity.pdf
- J. D. Gibbon, A. S. Fokas and C. R. Doering, *Dynamically stretched vortices as solutions of the 3D Navier–Stokes equations*, Physica D 132 (1999), 497–510: https://www.damtp.cam.ac.uk/user/tf227/gibbon.pdf
