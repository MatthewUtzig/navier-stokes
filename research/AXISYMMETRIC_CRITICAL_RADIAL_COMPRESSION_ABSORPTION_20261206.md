# Critical radial-compression absorption threshold for the 5D swirl lift

**Date:** 2026-12-06  
**Status:** proved conditional energy estimate for smooth axisymmetric solutions; not a blow-up theorem.

## 1. Exact lifted equation

For a smooth axisymmetric three-dimensional Navier–Stokes solution, set
\[
\xi(r,z,t)=u^\theta(r,z,t)/r,\qquad a(r,z,t)=u^r(r,z,t)/r.
\]
Extend \(\xi\) radially to \(\mathbb R^4\times\mathbb R=\mathbb R^5\) and define
\[
V(x',z,t)=\big(a(|x'|,z,t)x',u^z(|x'|,z,t)\big).
\]
The swirl equation becomes
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5V=2a.
\]
Assuming sufficient decay and axis regularity to justify integration by parts,
\[
\frac12\frac{d}{dt}\|\xi\|_2^2+\nu\|\nabla_5\xi\|_2^2
=-\int_{\mathbb R^5}a\xi^2.
\tag{1}
\]
All norms and integrals in this note are over \(\mathbb R^5\), unless stated otherwise.

## 2. Critical Sobolev absorption

Let \(a_-:=\max\{-a,0\}\), and let \(S_5\) be any valid homogeneous Sobolev constant satisfying
\[
\|g\|_{L^{10/3}(\mathbb R^5)}\le S_5\|\nabla g\|_{L^2(\mathbb R^5)}
\]
for the relevant homogeneous Sobolev class. Then
\[
\begin{aligned}
-\int a\xi^2
&\le \int a_-\xi^2\\
&\le \|a_-\|_{5/2}\|\xi^2\|_{5/3}\\
&=\|a_-\|_{5/2}\|\xi\|_{10/3}^2\\
&\le S_5^2\|a_-\|_{5/2}\|\nabla_5\xi\|_2^2.
\end{aligned}
\]
Substitution into (1) yields
\[
\boxed{
\frac12\frac{d}{dt}\|\xi\|_2^2+
\big(\nu-S_5^2\|a_-(t)\|_{5/2}\big)\|\nabla_5\xi\|_2^2\le0.
}
\tag{2}
\]
In particular, if for almost every time in an interval \(I\),
\[
S_5^2\|a_-(t)\|_{L^{5/2}(\mathbb R^5)}\le(1-\delta)\nu
\quad (0<\delta\le1),
\tag{3}
\]
then
\[
\frac12\frac{d}{dt}\|\xi\|_2^2+
\delta\nu\|\nabla_5\xi\|_2^2\le0.
\tag{4}
\]
Thus the lifted swirl energy is nonincreasing on \(I\), and its gradient has the corresponding time-integrated bound.

## 3. Scaling check

Under the three-dimensional Navier–Stokes scaling
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\]
the quotient and radial strain scale as
\[
\xi_\lambda(x,t)=\lambda^2\xi(\lambda x,\lambda^2t),
\qquad a_\lambda(x,t)=\lambda^2a(\lambda x,\lambda^2t).
\]
For the five-dimensional radial lift,
\[
\|a_{\lambda,-}(t)\|_{L^{5/2}(\mathbb R^5)}
=\|a_-(\lambda^2t)\|_{L^{5/2}(\mathbb R^5)}.
\]
The threshold (3) is therefore scale invariant, as required for a critical absorption criterion.

## 4. Contrapositive diagnostic

If the lifted swirl energy has a strictly positive derivative at a time where (1) is valid, then (2) implies
\[
S_5^2\|a_-(t)\|_{5/2}>\nu.
\]
More generally, sustained positive energy production cannot occur while the critical compressive-strain norm remains uniformly below the viscosity threshold.

This isolates the quantity that an axisymmetric amplification scenario must control: the negative part of \(u^r/r\) in the five-dimensional lifted \(L^{5/2}\) norm. It does not show that this norm can reach or exceed the threshold along a smooth finite-energy solution, nor that crossing the threshold causes blow-up.

## 5. Hypotheses and open gates

- The derivation is for smooth axisymmetric solutions with sufficient decay, finite lifted norms, and boundary/axis terms justified.
- Extension to weak solutions requires a separate approximation, truncation, and lower-semicontinuity argument.
- The five-dimensional lift is a scalar transport-diffusion representation; it does not make \(V\) an arbitrary divergence-free five-dimensional Navier–Stokes velocity.
- The key open problem is to derive a dynamical estimate for \(a_-\) from the coupled meridional equations, or to construct a trajectory on which its critical norm becomes large while all compatibility conditions remain satisfied.
- The conditional estimate is a regularity/energy barrier, not evidence of finite-time singularity by itself.

## 6. Reproducibility

The proof uses only the exact lifted energy identity, Hölder with exponents \((5/2,5/3)\), and the homogeneous Sobolev embedding \(\dot H^1(\mathbb R^5)\hookrightarrow L^{10/3}(\mathbb R^5)\). The exponents satisfy \(2/(5/2)+1/(5/3)=1\). No numerical approximation is involved.
