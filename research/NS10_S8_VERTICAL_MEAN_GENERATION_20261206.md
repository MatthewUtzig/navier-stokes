# NS-10-S8: vertical-mean generation by meridional radial flux

Date: 2026-12-06 UTC
Parent: NS-10-S5 full-swirl source energy audit; NS-10-S6 critical Besov source criteria; NS-10-S7 Lorentz-critical time source
Evidence: R1 — exact mean-mode transport identity and explicit smooth finite-energy counterexample
Scope: axisymmetric-with-swirl Navier–Stokes on \(\mathbb R^3\); no blow-up conclusion

## 1. Question

Several source-response and Fourier arguments isolate nonzero axial frequencies. Before using a zero-vertical-mean reduction, one must check whether the subspace \(\bar q=0\) is invariant under the full meridional transport.

Use
\[
q=\frac{\omega_\theta}{r},\qquad \eta=\frac{u_\theta}{r},
\qquad U=(u_r,u_z),\qquad
D_t=\partial_t+U\cdot\nabla_{r,z},
\]
and the lifted equation
\[
D_tq=\partial_z(\eta^2)+\nu\Delta_5q,
\qquad
\Delta_5=\partial_{rr}+\frac3r\partial_r+\partial_{zz}.
\]
For smooth fields decaying in \(z\), define
\[
\bar q(r,t)=\int_{\mathbb R}q(r,z,t)\,dz,
\qquad
C(r,t)=\int_{\mathbb R}u_r(r,z,t)q(r,z,t)\,dz.
\]

## 2. Exact vertical-mean equation

The axisymmetric incompressibility condition is
\[
\partial_ru_r+\frac{u_r}{r}+\partial_zu_z=0.
\]
Equivalently, for the five-dimensional lift,
\[
\operatorname{div}_5U
=\partial_ru_r+\frac{3u_r}{r}+\partial_zu_z
=2\frac{u_r}{r}.
\]
Use
\[
U\cdot\nabla q=\operatorname{div}_5(Uq)-q\operatorname{div}_5U.
\]
Integrating in \(z\), with the axial boundary term zero, gives
\[
\begin{aligned}
\int_{\mathbb R}U\cdot\nabla q\,dz
&=\frac1{r^3}\partial_r\left(r^3 C\right)
 -\frac2r C\\
&=\partial_r C+\frac1r C
=\frac1r\partial_r(rC).
\end{aligned}
\]
Also
\[
\int_{\mathbb R}\partial_z(\eta^2)\,dz=0,
\qquad
\int_{\mathbb R}\Delta_5q\,dz
=\left(\partial_{rr}+\frac3r\partial_r\right)\bar q.
\]
Therefore
\[
\boxed{
\partial_t\bar q+\frac1r\partial_r(rC)
=\nu\left(\partial_{rr}+\frac3r\partial_r\right)\bar q.
}
\tag{1}
\]
In particular, \(\bar q(0)=0\) implies
\[
\partial_t\bar q(0)=-\frac1r\partial_r(rC(0)),
\]
not zero in general. If a decaying solution is to preserve \(\bar q\equiv0\), it must additionally satisfy \(C\equiv0\) at each time (the necessary condition follows from (1) and radial decay).

## 3. Explicit smooth divergence-free data with zero mean and nonzero mean derivative

Choose a nonzero \(\varphi\in C_c^\infty(\mathbb R)\), set
\[
g=\varphi',\qquad
A=\int_{\mathbb R}(g')^2\,dz>0,
\]
and rescale \(\varphi\) so that \(A=1\), if desired. Then
\[
\int g\,dz=0,\quad
\int g'g\,dz=0,\quad
\int g''g\,dz=-A,\quad
\int g''g'\,dz=0,
\]
and all integrals of compactly supported derivatives vanish.

Set
\[
f(r)=r^2e^{-r^2},\qquad h(r)=r^4e^{-r^2},
\qquad
\Psi(r,z)=f(r)g(z)+h(r)g'(z).
\]
Define the meridional velocity through the axisymmetric streamfunction:
\[
u_r=-\frac{\Psi_z}{r},\qquad
u_z=\frac{\Psi_r}{r}.
\]
Then
\[
\partial_ru_r+\frac{u_r}{r}+\partial_zu_z=0
\]
identically. Its swirl quotient is chosen independently as
\[
\eta(r,z)=\epsilon e^{-r^2}\chi(z),\qquad
u_\theta=r\eta,
\]
where \(\epsilon\ne0\) and \(0\ne\chi\in C_c^\infty(\mathbb R)\). Thus the data have nonzero swirl and
\[
\int_{\mathbb R}\partial_z(\eta^2)\,dz=0.
\]

The vorticity quotient is
\[
q=-\frac{\Psi_{rr}-r^{-1}\Psi_r+\Psi_{zz}}{r^2}.
\]
It is a linear combination of \(g,g',g'',g'''\), so
\[
\bar q(r,0)=0\quad\text{for every }r>0.
\]
The radial profiles satisfy \(f=O(r^2)\), \(h=O(r^4)\) at the axis. Hence \(u_r=O(r)\), \(u_z=O(1)\), and \(u_\theta=O(r)\); the corresponding three-dimensional axisymmetric field is smooth at \(r=0\). Gaussian radial decay and compact axial support give finite energy.

The radial flux is
\[
C(r,0)=\frac1{r^3}\int_{\mathbb R}
\Psi_z\left(\Psi_{rr}-\frac1r\Psi_r+\Psi_{zz}\right)dz.
\]
The axial integration-by-parts identities reduce this to
\[
C(r,0)=\frac{A}{r^3}
\left[
fh''-hf''-\frac{fh'-hf'}r
\right].
\]
For the stated \(f,h\), direct differentiation gives
\[
\boxed{C(r,0)=-8A r(r^2-1)e^{-2r^2}.}
\tag{2}
\]
Consequently
\[
\frac1r\partial_r(rC(r,0))
=16A(2r^4-4r^2+1)e^{-2r^2}.
\]
Since \(\bar q(r,0)=0\) and the integrated swirl source vanishes, (1) yields
\[
\boxed{
\partial_t\bar q(r,0)
=-16A(2r^4-4r^2+1)e^{-2r^2},
\qquad
\partial_t\bar q(0,0)=-16A\ne0.
}
\tag{3}
\]
Thus the zero-vertical-mean subspace is not invariant, even for smooth finite-energy divergence-free axisymmetric data with nonzero swirl.

## 4. A flux-controlled energy receiver for the generated mode

Assume the radial boundary terms vanish. Define
\[
M(t)^2=\int_0^\infty |\bar q|^2r^3\,dr,\qquad
G(t)^2=\int_0^\infty |\partial_r\bar q|^2r^3\,dr,
\]
and the single radial-flux norm
\[
C_*(t)^2=\int_0^\infty (r+r^3)|C(r,t)|^2\,dr.
\]
Multiply (1) by \(\bar q r^3\), integrate in \(r\), and integrate the radial-flux term by parts. This gives the exact identity
\[
\frac12\frac{d}{dt}M^2+\nu G^2
=\int_0^\infty (2r^2\bar q+r^3\partial_r\bar q)C\,dr.
\tag{4}
\]
The two terms on the right are bounded by \(2MC_*\) and \(GC_*\), respectively. Young's inequality therefore yields
\[
\frac12\frac{d}{dt}M^2+\frac\nu2G^2
\le M^2+\left(1+\frac1{2\nu}\right)C_*^2,
\]
hence
\[
\frac{d}{dt}M^2
\le 2M^2+\left(2+\frac1\nu\right)C_*^2.
\]
In particular,
\[
M(t)^2\le e^{2t}M(0)^2+
\left(2+\frac1\nu\right)
\int_0^t e^{2(t-s)}C_*(s)^2\,ds.
\tag{5}
\]
For zero initial mean, this bounds the generated mean mode by the time-integrated radial flux. It does not derive the required \(L^2_t C_*\) bound from the standard energy class; that is the remaining same-trajectory debt.

## 5. Consequence for frequency reductions

A proof that discards the axial zero mode cannot justify that step from the identity \(\int\partial_z(\eta^2)dz=0\) alone. The meridional flux \(C=\int u_rq\,dz\) generates the missing mode.

Any valid zero-mode elimination must supply an additional mechanism, for example:
- a same-trajectory proof that \(C\equiv0\);
- a controlled radial-flux correction/compensator in the low-frequency equation; or
- a direct estimate for \(\bar q\) and its coupling to the nonzero modes.

This is a precise obstruction to an invariant-subspace shortcut. It is not a blow-up result, does not establish a lower bound on the full Q4 source, and does not rule out a coupled mean-mode estimate.

## 6. Exact-rational validation

The accompanying checker uses only fractions.Fraction. It verifies:
- the radial derivative polynomials for \(f,h\);
- the exact cross-term numerator in the flux;
- the formula (2) and its radial divergence;
- the nonzero axis value in (3);
- the exact Young-to-Gronwall coefficient conversion in (5).

The compact-support axial moment identities and streamfunction smoothness are established analytically above; the checker verifies the resulting radial coefficient algebra.

Run:
python3 -B research/check_ns10_s8_vertical_mean_generation.py

The checker verifies the algebraic coefficients; the integration-by-parts and smoothness arguments are supplied above. It is not a numerical PDE simulation or a continuum blow-up certificate.
