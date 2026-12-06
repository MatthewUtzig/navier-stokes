# Sharp exterior L2 bound for the pressure quadrupole from an energy-bounded stress moment

**Date:** 2026-12-06

**Status:** exact kernel identity and sharp energy-controlled bound for the leading quadrupole term; application to the full pressure is conditional on a separately justified multipole remainder. This is not a profile-existence result or a Navier–Stokes blow-up proof.

## 1. Setup

Let \(M=M^T\in\mathbb R^{3\times3}\) be a symmetric stress moment and let
\[
G(x)=\frac{1}{4\pi |x|},\qquad x\ne0.
\]
Write
\[
M^\circ=M-\frac{\operatorname{tr}M}{3}I,
\qquad
P_M(x)=M_{ij}\partial_i\partial_jG(x).
\]
For \(r=|x|\) and \(\omega=x/r\),
\[
\partial_i\partial_jG(x)
=\frac{3\omega_i\omega_j-\delta_{ij}}{4\pi r^3}.
\]
Consequently, away from the origin,
\[
P_M(x)
=\frac{3}{4\pi r^3}\,\omega^TM^\circ\omega.
\]
The isotropic trace of \(M\) cancels exactly because \(\Delta G=0\) for \(x\ne0\).

Set \(a(\omega)=\omega^TM^\circ\omega\). The sphere gradient is
\[
\nabla_{\mathbb S^2}a
=2(M^\circ\omega-a\omega),
\]
and therefore
\[
\nabla P_M
=\frac{3}{4\pi r^4}
\left(-3a\omega+\nabla_{\mathbb S^2}a\right).
\]
The radial and tangential terms are orthogonal, so
\[
|\nabla P_M|^2
=\frac{9}{16\pi^2r^8}
\left(5a^2+4|M^\circ\omega|^2\right).
\]

## 2. Exact angular identity

For a symmetric traceless matrix \(A\), the standard spherical moment identities are
\[
\int_{\mathbb S^2}(\omega^TA\omega)^2\,d\omega
=\frac{8\pi}{15}\|A\|_F^2,
\]
and
\[
\int_{\mathbb S^2}|A\omega|^2\,d\omega
=\frac{4\pi}{3}\|A\|_F^2.
\]
Applying these with \(A=M^\circ\) gives
\[
\boxed{
\int_{\mathbb S^2}|\nabla P_M(r\omega)|^2\,d\omega
=\frac{9}{2\pi}\|M^\circ\|_F^2r^{-8}.
}
\]
This is an exact identity for every symmetric \(M\), not only an axisymmetric tensor.

## 3. Exact exterior L2 tail

Integrating the angular identity radially,
\[
\boxed{
\int_{|x|>R}|\nabla P_M(x)|^2\,dx
=\frac{9}{10\pi}\|M^\circ\|_F^2R^{-5}.
}
\]
Hence
\[
\boxed{
\|\nabla P_M\|_{L^2(|x|>R)}
=\frac{3}{\sqrt{10\pi}}\|M^\circ\|_F R^{-5/2}.
}
\]
The power \(R^{-5/2}\) and the constant are exact for the quadrupole field.

## 4. Energy-only coefficient bound

If \(M\) is positive semidefinite, its eigenvalues \(\lambda_1,\lambda_2,\lambda_3\) are nonnegative. Thus
\[
\begin{aligned}
\|M^\circ\|_F^2
&=\operatorname{tr}(M^2)-\frac{(\operatorname{tr}M)^2}{3}\\
&\le \frac23(\operatorname{tr}M)^2,
\end{aligned}
\]
because \(\operatorname{tr}(M^2)=\sum_i\lambda_i^2
\le(\sum_i\lambda_i)^2\).
The constant is sharp for a rank-one positive semidefinite matrix. Therefore
\[
\boxed{
\|\nabla P_M\|_{L^2(|x|>R)}
\le
\sqrt{\frac{3}{5\pi}}\,
\operatorname{tr}(M)\,R^{-5/2}.
}
\]

For the Navier–Stokes stress moment
\[
M(t)=\int_{\mathbb R^3}u(t,x)\otimes u(t,x)\,dx,
\]
one has \(M(t)\succeq0\) and
\[
\operatorname{tr}M(t)=\|u(t)\|_2^2.
\]
For an unforced finite-energy solution, the energy inequality therefore gives the uniform coefficient bound
\[
\|\nabla P_{M(t)}\|_{L^2(|x|>R)}
\le
\sqrt{\frac{3}{5\pi}}\,
\|u_0\|_2^2 R^{-5/2}.
\]
This controls the leading quadrupole component using only the energy budget.

## 5. C19 specialization

For a symmetric C19-invariant stress moment,
\[
M=\operatorname{diag}(A,A,C),\qquad
\Delta=C-A.
\]
Then
\[
\|M^\circ\|_F^2=\frac23\Delta^2,
\]
so the general formula reduces to
\[
\boxed{
\|\nabla P_M\|_{L^2(|x|>R)}
=|\Delta|\sqrt{\frac{3}{5\pi}}R^{-5/2}.
}
\]
Since \(A,C\ge0\),
\[
|\Delta|=|C-A|\le 2A+C=\operatorname{tr}M.
\]
The energy-only C19 bound is consequently sharp within the positive-semidefinite class.

## 6. How this enters the pressure estimate — and the limitation

For a smooth incompressible Navier–Stokes field,
\[
-\Delta p=\partial_i\partial_j(u_i u_j).
\]
If the source has sufficient spatial moments and a justified differentiated-kernel Taylor expansion, its far-field pressure gradient can be decomposed as
\[
\nabla p(x)=\nabla P_{M(t)}(x)+\nabla\mathcal R_t(x),
\]
where \(\mathcal R_t\) is the multipole remainder. In that setting,
\[
\|\nabla p\|_{L^2(|x|>R)}
\le
\sqrt{\frac{3}{5\pi}}\|u_0\|_2^2R^{-5/2}
+
\|\nabla\mathcal R_t\|_{L^2(|x|>R)}.
\]
The first term is explicit and energy-controlled.

**The remainder is essential.** Finite energy makes \(M(t)\) well-defined, but does not by itself justify the spatial multipole expansion or bound \(\mathcal R_t\). Those require separate weighted-tail or moment estimates. This note makes no claim that the full pressure gradient has the displayed \(R^{-5/2}\) bound without that additional work.

There is also an important profile distinction: a DSS profile with a \(1/r\) velocity tail has infinite kinetic energy, so the finite-energy moment estimate above applies to the physical localized solution, not automatically to the whole-space profile.

## 7. Research value

This result supplies a sharp far-field norm for the leading pressure quadrupole and an energy-only bound on its coefficient. It can be used as a fixed contribution in a pressure-tail or exterior-error budget. The remaining task is to derive a compatible remainder estimate on the same actual Navier–Stokes time slab and for the same solution.

**Classification:** exact multipole-kernel identity; sharp energy-controlled leading-term estimate; conditional full-pressure application. No profile existence, certificate verification, or finite-time blow-up is established.

## 8. Reproducibility

Run the companion standard-library checker:

    python3 -B check_dss_pressure_quadrupole_exterior_l2_energy_bound_20261206.py

The checker verifies the exact rational angular and radial coefficients, the positive-semidefinite anisotropy inequality, and the C19 specialization. The displayed spherical-moment derivation is the proof; finite rational cases are regression checks only.
