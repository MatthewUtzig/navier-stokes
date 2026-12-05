# Cylinder Hodge gap and the vorticity trace of a DSS far-field tangent

**Date:** 2026-12-05  
**Status:** Sharp spectral lemma; profile-tail corollary conditional on \(C^1\) tangent convergence.

## 1. The logarithmic-cylinder operators

Let
\[
U(r,\theta)=r^{-1}F(\eta,\theta),\qquad \eta=\log r,
\]
where \(F=f\theta+F_T\), with \(F_T\) tangent to \(\mathbb S^2\). Let \(J\) denote rotation by \(90^\circ\) in the oriented tangent plane of \(\mathbb S^2\), and let \(\operatorname{curl}_{\mathbb S^2}\) denote the scalar surface curl of a tangential field.

Direct spherical-coordinate calculation gives
\[
r^2\nabla\cdot U
=\partial_\eta f+f+\operatorname{div}_{\mathbb S^2}F_T
\]
and
\[
r^2\nabla\times U
=\mathcal C F
:=\left(
 \operatorname{curl}_{\mathbb S^2}F_T,\;
 J\big(\partial_\eta F_T-\nabla_{\mathbb S^2}f\big)
\right).
\]
Thus the divergence-free constraint on the cylinder is
\[
\mathcal D F:=\partial_\eta f+f+
\operatorname{div}_{\mathbb S^2}F_T=0.
\]

Consider smooth fields with period \(L>0\), allowing an orthogonal rotational twist at \(\eta=L\). The twist acts unitarily on each spherical-harmonic eigenspace.

## 2. Sharp cylinder Hodge inequality

**Theorem.** Every smooth divergence-free twisted-periodic cylinder field satisfies
\[
\boxed{\displaystyle
\int_0^L\int_{\mathbb S^2}|\mathcal C F|^2\,d\theta\,d\eta
\ge \frac43
\int_0^L\int_{\mathbb S^2}|F|^2\,d\theta\,d\eta.}
\]
The constant \(4/3\) is sharp whenever the monodromy admits the axisymmetric \(l=1\), zero-frequency poloidal mode.

### Proof by vector spherical harmonics

Expand each spherical-harmonic mode as
\[
F_{lm}
=f_{lm}(\eta)Y_{lm}\theta
+g_{lm}(\eta)\nabla_{\mathbb S^2}Y_{lm}
+h_{lm}(\eta)J\nabla_{\mathbb S^2}Y_{lm},
\]
and write \(A_l=l(l+1)\). The divergence-free constraint is
\[
f_{lm}'+f_{lm}-A_lg_{lm}=0.
\]
The \(l=0\) mode has \(f'+f=0\); periodicity forces it to vanish.

For \(l\ge1\), diagonalize the unitary monodromy. Each resulting Fourier/quasi-periodic mode has a real frequency \(k\), with
\[
f=\frac{A_l}{1+ik}g.
\]
Using \(\|\nabla_{\mathbb S^2}Y_{lm}\|_2^2=A_l\|Y_{lm}\|_2^2\), the poloidal mode has squared curl-to-velocity ratio
\[
R_{l,k}
=\frac{(A_l+k^2)^2+k^2}{A_l+1+k^2}.
\]
Since \(A_l\ge2\),
\[
R_{l,k}-\frac43
=
\frac{(A_l-2)(3A_l+2)+(6A_l-1)k^2+3k^4}
{3(A_l+1+k^2)}
\ge0.
\]
For the toroidal mode \(h_{lm}J\nabla_{\mathbb S^2}Y_{lm}\), the squared ratio is
\[
T_{l,k}=A_l+k^2\ge2>\frac43.
\]
Orthogonality of the vector spherical harmonics proves the inequality after summing all modes. Equality in the universal constant is attained by \(l=1\), \(k=0\), \(h=0\). \(\square\)

## 3. Consequence for a DSS far-field tangent

Let \(W(s,y)\) be a smooth relative-periodic profile of period \(P\), and define
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta).
\]
Assume a far-field tangent \(F\) exists in \(C^1\) on compact cylinder sets:
\[
Z(s,\rho,\theta)
=F(\rho-s/2,\theta)+o_{C^1}(1)
\qquad(\rho\to\infty),
\]
uniformly for \(s\) in one period. The tangent has cylinder period \(L=P/2\), with the rotational twist inherited from the profile.

Passing incompressibility to the limit gives \(\mathcal D F=0\). The cylinder curl formula gives
\[
r^2\omega(s,r\theta)
=\mathcal C F(\rho-s/2,\theta)+o(1),
\qquad \omega=\nabla\times W.
\]
Define the velocity and vorticity trace limits
\[
\Lambda:=\lim_{r\to\infty}
\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds,
\]
\[
\Gamma:=\lim_{r\to\infty}
\int_0^P\int_{\mathbb S^2}|r^2\omega(s,r\theta)|^2\,d\theta\,ds.
\]
The characteristic change of variables \(\xi=\rho-s/2\), together with the \(P/2\) twisted periodicity, gives
\[
\Lambda=2\int_0^{P/2}\int_{\mathbb S^2}|F|^2,
\qquad
\Gamma=2\int_0^{P/2}\int_{\mathbb S^2}|\mathcal C F|^2.
\]
The sharp cylinder inequality therefore implies
\[
\boxed{\Gamma\ge\frac43\Lambda.}
\]

Finally, set
\[
\mathcal E_\omega(R)
:=\frac1P\int_0^P\int_{|y|>R}|\omega(s,y)|^2\,dy\,ds.
\]
Spherical coordinates give
\[
\mathcal E_\omega(R)
=\frac1P\int_R^\infty
\frac{T(r)}{r^2}\,dr,\qquad
T(r):=\int_0^P\int_{\mathbb S^2}|r^2\omega(s,r\theta)|^2.
\]
If \(T(r)\to\Gamma\), then
\[
\boxed{\displaystyle
\lim_{R\to\infty}P R\,\mathcal E_\omega(R)
=\Gamma\ge\frac43\Lambda.}
\]

## 4. Research value and limitations

- The constant \(4/3\) is a sharp spectral gap for divergence-free \(r^{-1}\) fields on the logarithmic cylinder.
- It strengthens the asymptotic vorticity-tail test beyond the elementary radial boundary lower bound.
- A proposed DSS profile with a \(C^1\) far-field tangent must satisfy the velocity/vorticity trace ratio \(\Gamma/\Lambda\ge4/3\).
- The result is conditional on the existence and \(C^1\) convergence of the far-field tangent. Weak convergence alone requires a separate lower-semicontinuity argument.
- It does not prove existence of a DSS profile, finite-energy matching, or finite-time blowup for the original unforced Navier–Stokes equations.
