# Energy-assisted weak-L3 receipt for DSS far-pressure summability

Date: 2026-12-05

Status: R1 conditional energy-to-pressure lemma. This result uses the rank-one pressure transfer from NS-24 as its interface. It replaces a uniform-in-log-time weak-L3 bound on the actual rescaled solution by a weighted summability condition on the local tracking error.

## 1. Setup

Let \(u\) be a smooth unforced 3D Navier--Stokes solution on
\([0,T)\times\mathbb R^3\), with viscosity \(\nu>0\), finite initial
energy \(E_0=\|u_0\|_2^2\), and the energy inequality
\[
\sup_{t<T}\|u(t)\|_2^2\le E_0,
\qquad
\int_0^T\|\nabla u(t)\|_2^2dt\le\frac{E_0}{2\nu}.
\]
Fix \(x_0\in\mathbb R^3\), put \(\tau=T-t\), and use normalized
self-similar variables
\[
y=\frac{x-x_0}{\sqrt{\nu\tau}},\qquad
s=-\log(\tau/\tau_0),\qquad
U(y,s)=\sqrt{\frac{\tau}{\nu}}\,
u(x_0+\sqrt{\nu\tau}\,y,T-\tau).
\]
Then
\[
\|U(s)\|_3=\nu^{-1}\|u(T-\tau)\|_3,
\qquad ds=\frac{dt}{T-t}.
\]

Choose dyadic scales \(\tau_n=2^{-n}\tau_0\), logarithmic cells
\(I_n=[n\log2,(n+1)\log2]\), and corresponding physical intervals
\(J_n=[T-\tau_n,T-\tau_n/2]\). Define
\[
D_n=\int_{J_n}\|\nabla u(t)\|_2^2dt.
\]
The intervals are disjoint, so \(\sum_nD_n\le E_0/(2\nu)\).
## 2. Energy estimate for the actual rescaled velocity

Let \(C_S\) be any valid Sobolev constant in
\(\|f\|_6\le C_S\|\nabla f\|_2\). Interpolation and Chebyshev give
\[
\|u(t)\|_{3,\infty}^2
\le\|u(t)\|_3^2
\le\|u(t)\|_2\|u(t)\|_6
\le C_SE_0^{1/2}\|\nabla u(t)\|_2.
\]
Using the scale invariance of the L3 norm and \(ds=dt/\tau\),
\[
\begin{aligned}
\int_{I_n}\|U(s)\|_{3,\infty}^2ds
&\le C_S\nu^{-2}E_0^{1/2}
\int_{J_n}\frac{\|\nabla u(t)\|_2}{T-t}\,dt\\
&\le C_S\nu^{-2}E_0^{1/2}D_n^{1/2}
\left(\int_{\tau_n/2}^{\tau_n}\tau^{-2}d\tau\right)^{1/2}\\
&=C_S\nu^{-2}E_0^{1/2}D_n^{1/2}\tau_n^{-1/2}.
\end{aligned}
\tag{2.1}
\]
The estimate is time-integrated; it does not assert a uniform weak-L3
bound as \(t\uparrow T\).

## 3. Pressure-debt summability criterion

Let \(W(y,s)\) be a DSS comparison profile with
\[
K_W=\operatorname*{ess,sup}_s\|W(s)\|_{L^{3,\infty}}<\infty,
\]
and define the local tracking error
\[
e_n=\operatorname*{ess,sup}_{s\in I_n}
\|U(s)-W(s)\|_{L^6(B_{4R})}.
\]
Assume the rank-one stress identity
\(F=U\otimes U-W\otimes W\), and use the NS-24 far-pressure receipt
\[
\mathcal P_n^{\rm far}
\le C_{\rm vel}R^{1/2}e_n
\int_{I_n}\left(
\|U(s)\|_{L^{3,\infty}(|y|>4R)}^2+
\|W(s)\|_{L^{3,\infty}(|y|>4R)}^2
\right)ds,
\]
where
\[
C_{\rm vel}=\frac8{\sqrt3}
\left(\frac{4\pi}{3}\right)^{1/3}<\frac{39}{5}<8.
\]
Combining this with (2.1) gives
\[
\mathcal P_n^{\rm far}
\le C_{\rm vel}R^{1/2}e_n
\left[
C_S\nu^{-2}E_0^{1/2}D_n^{1/2}\tau_n^{-1/2}
+(\log2)K_W^2
\right].
\]
Cauchy--Schwarz across the disjoint energy cells yields
\[
\sum_n e_nD_n^{1/2}\tau_n^{-1/2}
\le
\left(\sum_nD_n\right)^{1/2}
\left(\sum_n\frac{e_n^2}{\tau_n}\right)^{1/2}.
\]
Also, since \(\sum_n\tau_n=2\tau_0\),
\[
\sum_ne_n
\le\sqrt{2\tau_0}
\left(\sum_n\frac{e_n^2}{\tau_n}\right)^{1/2}.
\]
Therefore
\[
\boxed{
\sum_n\mathcal P_n^{\rm far}
\le C_{\rm vel}R^{1/2}
\left(\sum_n\frac{e_n^2}{\tau_n}\right)^{1/2}
\left[
\frac{C_SE_0}{\sqrt2\,\nu^{5/2}}
+(\log2)K_W^2\sqrt{2\tau_0}
\right].
}
\tag{3.1}
\]
In particular, the sufficient condition
\[
\boxed{\sum_n\frac{e_n^2}{\tau_n}<\infty}
\tag{3.2}
\]
makes the total far-pressure debt summable without assuming a uniform
weak-L3 bound on the actual rescaled velocity.

## 4. Floquet interpretation

If a stable DSS perturbation satisfies
\(e_n=O(2^{-\sigma n})=O((\tau_n/\tau_0)^\sigma)\), then
\[
\sum_n\frac{e_n^2}{\tau_n}<\infty
\quad\text{whenever}\quad \sigma>\frac12.
\]
At the threshold \(\sigma=1/2\), this energy-based geometric-series
argument no longer closes. Thus a Floquet decay exponent strictly larger
than \(1/2\) is a sufficient spectral condition for this pressure-tail
summability mechanism. It is not asserted to be necessary for blow-up or
for every possible pressure closure.

A simple sufficient profile-tail condition for \(K_W<\infty\) is
\[
\sup_{s,y}(1+|y|)|W(y,s)|\le A_W<\infty,
\]
which implies \(K_W\le(4\pi/3)^{1/3}A_W\).

## 5. Limitations

- Finite energy and the energy inequality prove (2.1), but do not prove
  (3.2); the tracking rate remains an independent hypothesis.
- The bound assumes a uniformly weak-L3 DSS comparison profile.
- The result controls one pressure-debt channel. It does not establish
  DSS profile existence, Floquet stability, finite-energy reconstruction,
  or finite-time blow-up.
- The argument is stated for smooth times before \(T\); any weak-solution
  extension must justify the pressure representation and limiting steps.
