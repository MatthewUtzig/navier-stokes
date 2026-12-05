# Global Riesz-pressure matching for log-periodic dipole tails

**Date:** 2026-12-05

**Status:** exact conditional global pressure identity; closes the local degree-one pressure-kernel ambiguity under the stated smoothness and decay assumptions. It is not a blow-up proof.

## 1. Objective

The local log-periodic pressure calculation gives, for the degree-one spherical component,
\[
p_k''(\xi)-3p_k'(\xi)=-a_k(\xi).
\tag{1}
\]
It determines the nonzero Floquet modes but leaves an arbitrary constant \(p_{k,0}\), because constants lie in the kernel of \(\partial_\xi^2-3\partial_\xi\).

For an actual unforced incompressible profile, pressure is not an arbitrary local solution: it is the global Riesz pressure. This note computes the missing constant from a renormalized radial stress moment.

Let \(V\) be smooth, divergence-free, and in \(L^6(\mathbb R^3)\). Put
\[
N=V\cdot\nabla V,\qquad
\Delta q=-\nabla\cdot N
=-\partial_i\partial_j(V_iV_j),
\]
and take the global pressure
\[
q=R_iR_j(V_iV_j)\in L^3(\mathbb R^3).
\]
The \(L^3\) assertion follows from \(V_iV_j\in L^3\) and the \(L^3\)-boundedness of the Riesz transforms.

For \(r\ge r_0\), suppose the degree-one projection of the pressure source has the form
\[
(\Delta q)_1(r,\theta)
=-r^{-4}\,a(\log r)\cdot\theta,
\tag{2}
\]
where \(a:\mathbb R\to\mathbb R^3\) is bounded. In the log-periodic flux setting of the companion pressure identity,
\[
a(\xi)=c\,H'(\xi),\qquad c=\frac{3}{4\pi},
\tag{3}
\]
with bounded periodic \(H\), or with an integrable asymptotic error as specified below.
## 2. The global degree-one Green formula

Write the degree-one pressure component as
\[
q_1(r,\theta)=r^{-2}p(\log r)\cdot\theta.
\]
For each Cartesian component, the radial Poisson equation is
\[
q_{1,k}''(r)+\frac2r q_{1,k}'(r)-\frac2{r^2}q_{1,k}(r)
=(\Delta q)_{1,k}(r).
\tag{4}
\]
The two homogeneous radial solutions are \(r\) and \(r^{-2}\). Smoothness at the origin excludes the \(r^{-2}\) solution there; global \(L^3\) pressure excludes the \(r\) solution at infinity. Hence the global pressure has the unique Green representation
\[
q_{1,k}(r)
=-\frac13\left[
r^{-2}\int_0^r s^3(\Delta q)_{1,k}(s)\,ds
+r\int_r^\infty(\Delta q)_{1,k}(s)\,ds
\right].
\tag{5}
\]
Direct differentiation verifies (5): if (A(r)=\int_0^r s^3S_1(s)\,ds) and (B(r)=\int_r^\infty S_1(s)\,ds), then (q_1'=(2/3)r^{-3}A-(1/3)B) and (q_1''=-2r^{-4}A+S_1(r)), which gives the radial operator in (4) exactly.

Define
\[
A_k(r)=\int_0^r s^3(\Delta q)_{1,k}(s)\,ds,
\qquad
K_k(\xi)=\int_0^\infty e^{-3t}a_k(\xi+t)\,dt.
\tag{6}
\]
Using (2),
\[
r^3\int_r^\infty(\Delta q)_{1,k}(s)\,ds=-K_k(\log r).
\]
Multiplying (5) by \(r^2\) therefore gives the exact global identity
\[
\boxed{\quad
p_k(\xi)=-\frac13 A_k(e^\xi)+\frac13K_k(\xi).
\quad}
\tag{7}
\]
This is the global condition missing from the local ODE alone.
## 3. Renormalized dipole moment and exact pressure formula

Assume first that (3) holds exactly for \(r\ge r_0\). Since
\[
\frac{d}{d\xi}A_k(e^\xi)
=e^{4\xi}(\Delta q)_{1,k}(e^\xi)=-a_k(\xi),
\]
equation (3) implies
\[
\frac{d}{d\xi}\left[A_k(e^\xi)+cH_k(\xi)\right]=0.
\]
Thus the renormalized dipole moment
\[
\mathfrak m_k
=A_k(r)+cH_k(\log r),\qquad r\ge r_0,
\tag{8}
\]
is independent of the chosen radius in the tail region. It incorporates the entire smooth core through the integral from \(0\) to \(r\).

Integration by parts gives
\[
K_k(\xi)
=c\int_0^\infty e^{-3t}H_k'(\xi+t)\,dt
=c\left[-H_k(\xi)+3\int_0^\infty e^{-3t}H_k(\xi+t)\,dt\right].
\]
Substituting into (7) yields
\[
\boxed{\quad
p_k(\xi)
=-\frac13\mathfrak m_k
+c\int_0^\infty e^{-3t}H_k(\xi+t)\,dt.
\quad}
\tag{9}
\]
Equivalently, the global pressure selects the local kernel constant by the core-dependent renormalized moment \(\mathfrak m_k\). The constant is not a free pressure gauge.

The filter
\[
(\mathcal R_3H)(\xi)=\int_0^\infty e^{-3t}H(\xi+t)\,dt
\]
has Fourier multiplier \((3-ik)^{-1}\) on \(e^{ik\xi}\). Thus every nonzero periodic/Floquet mode satisfies
\[
p_k^{\rm mode}=\frac{c}{3-ik}H_k^{\rm mode},
\tag{10}
\]
while the zero-frequency component additionally contains \(-\mathfrak m_k/3\).
## 4. Asymptotically log-periodic tails

The same argument survives an integrable tail error. Suppose
\[
a_k(\xi)=cH_k'(\xi)+\varepsilon_k(\xi),
\qquad
\varepsilon_k\in L^1([\xi_0,\infty)).
\tag{11}
\]
Then
\[
\frac{d}{d\xi}\left[A_k(e^\xi)+cH_k(\xi)\right]
=-\varepsilon_k(\xi),
\]
so the finite renormalized limit
\[
\mathfrak m_{k,\infty}
=\lim_{\xi\to\infty}\left[A_k(e^\xi)+cH_k(\xi)\right]
\tag{12}
\]
exists. Let
\[
E_k(\xi)=\int_\xi^\infty\varepsilon_k(\eta)\,d\eta,
\qquad
(\mathcal R_3\varepsilon_k)(\xi)
=\int_0^\infty e^{-3t}\varepsilon_k(\xi+t)\,dt.
\]
Equation (7) becomes
\[
\boxed{\quad
p_k(\xi)
=-\frac13\mathfrak m_{k,\infty}
+c(\mathcal R_3H_k)(\xi)
+\frac13\left[(\mathcal R_3\varepsilon_k)(\xi)-E_k(\xi)\right].
\quad}
\tag{13}
\]
The final bracket tends to zero as \(\xi\to\infty\). In particular, an exponentially decaying subleading profile error produces an exponentially decaying pressure-matching error.

For exactly periodic \(H_k\), averaging (9) over one period gives
\[
\overline{p_k}
=-\frac13\mathfrak m_k+\frac{c}{3}\overline{H_k}
=-\frac13\mathfrak m_k+\frac{1}{4\pi}\overline{H_k}.
\tag{14}
\]
## 5. Rotational Floquet tails: an important caveat

The filter \(\mathcal R_3\) is scalar in the vector components, so it commutes with an orthogonal rotation and preserves a twisted Floquet relation for \(H\).

The core moment \(\mathfrak m\), however, is a global contribution from the full profile, not merely from its asymptotic tail. For a tangent obtained from a time-DSS profile, the full core at fixed similarity phase need not be spatially DSS. Therefore one must **not** impose \(Q\mathfrak m=\mathfrak m\) solely from the twisted periodicity of the leading tail.

If the entire field and its global pressure are additionally assumed to obey the same spatial Floquet symmetry, then (9) does force the constant moment into \(\operatorname{Fix}(Q)\). Without that extra global symmetry, \(\mathfrak m\) is the core-determined harmonic dipole coefficient and may have components outside the rotation axis.

This distinction matters when using a local pressure ansatz to test a candidate DSS profile: the periodic pressure modes are fixed by the tail flux, but the degree-one harmonic kernel is fixed by the global core matching.

## 6. Proof status and implications

The derivation uses only:
1. the degree-one radial Poisson equation;
2. regularity of the global pressure at the origin;
3. the global \(L^3\) pressure condition;
4. the log-periodic flux identity (3), or its integrable-error form (11).

It supplies a computable global compatibility condition for the pressure coefficient in the resonant \(r^{-2}\), degree-one channel. A candidate profile or validated numerical certificate can now be checked against the renormalized moment (8) or (12), rather than treating the local pressure constant as an arbitrary parameter.

**Scope:** this closes the global pressure-normalization step for the stated channel and hypotheses. It does not prove existence of a profile, establish a nonzero velocity tangent, or prove finite-time Navier–Stokes blow-up.
