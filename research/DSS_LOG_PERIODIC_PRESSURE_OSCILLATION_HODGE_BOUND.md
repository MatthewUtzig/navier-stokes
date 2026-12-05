# Log-periodic degree-one pressure oscillation controlled by the Floquet–Hodge defect

**Date:** 2026-12-05
**Status:** exact conditional estimate for smooth periodic critical tails; not a profile-existence theorem or blow-up proof.

## 1. Objective and hypotheses

The existing log-periodic pressure-flux identity determines every nonzero
log-frequency degree-one pressure mode, but leaves the zero-frequency
harmonic dipole free. Separately, the Floquet–Hodge estimate controls
log-radius oscillation and distance from the stationary Stokeslet family.

This note combines those two results. It proves that the *oscillatory
part* of the degree-one pressure coefficient is quantitatively controlled
by the Hodge defect. It does not estimate the mean pressure dipole.

Let \(\Lambda>0\), \(r=|y|\), \(\theta=y/r\), and
\[
V(y)=r^{-1}G(\xi,\theta),\qquad \xi=\log r.
\]
Assume \(G\) is smooth, \(\Lambda\)-periodic in \(\xi\), and divergence-free:
writing \(G=a\theta+B\), with \(B\) tangent to \(S^2\),
\[
\partial_\xi a+a+\operatorname{div}_{S^2}B=0.
\]
The restriction to the untwisted case \(Q=I\) is deliberate: it makes the
pressure coefficient and flux genuinely \(\Lambda\)-periodic, so their
ordinary Fourier means are unambiguous.

Define the kinetic mass and Floquet–Hodge defect
\[
L=\int_0^\Lambda\int_{S^2}|G|^2\,d\Omega\,d\xi,
\]
\[
\mathcal D
=\int_0^\Lambda\int_{S^2}|\mathcal C_1G|^2\,d\Omega\,d\xi
-\frac43L,
\]
where
\[
\mathcal C_1G
=(\operatorname{curl}_{S^2}B)\theta
+J(\partial_\xi B-\nabla_{S^2}a),
\qquad J B=\theta\times B.
\]
The Floquet–Hodge theorem for \(Q=I\) gives
\[
\mathcal D\ge\|\partial_\xi G\|_{L^2}^2,
\qquad
\mathcal D\ge c_\Lambda\|G-A_b\|_{L^2}^2,
\tag{1}
\]
where
\[
c_\Lambda=\min\left\{\frac23,\left(\frac{2\pi}{\Lambda}\right)^2\right\},
\]
and \(A_b(\theta)=b+(b\cdot\theta)\theta\) is the orthogonal projection
of \(G\) onto the stationary Stokeslet subspace, constant in \(\xi\).
All cylinder norms below are over \((0,\Lambda)\times S^2\), unless
otherwise stated.
## 2. Renormalized pressure flux and its quadratic decomposition

For the pressure Poisson equation
\[
\Delta q=-\partial_i\partial_j(V_iV_j),
\]
write its degree-one component as
\[
q_{(1)}(r,\theta)=r^{-2}p(\xi)\cdot\theta.
\]
Define
\[
G_r=G\cdot\theta,\qquad G_T=G-G_r\theta,
\]
and the Cartesian stress-divergence coefficient
\[
\mathcal N_i
=\partial_\xi(G_iG_r)+\operatorname{div}_{S^2}(G_iG_T),
\qquad \mathcal N_r=\theta_i\mathcal N_i.
\]
The renormalized degree-one flux is
\[
H_k(\xi)=\int_{S^2}
\left(\theta_k\mathcal N_r-G_kG_r\right)d\Omega.
\tag{2}
\]
The exact log-periodic pressure identity is
\[
p''-3p'=-\frac{3}{4\pi}H'.
\tag{3}
\]
If \(H(\xi)=\sum_{n\in\mathbb Z}H_ne^{i\omega_n\xi}\), with
\(\omega_n=2\pi n/\Lambda\), then for \(n\ne0\),
\[
\boxed{
p_n=\frac{3}{4\pi(3-i\omega_n)}H_n.
}
\tag{4}
\]
The coefficient \(p_0\) is the free local harmonic dipole and is not
determined by (3). We take the periodic pressure solution, excluding the
\(e^{3\xi}\) homogeneous mode; the remaining constant mode is \(\bar p\).

A useful exact simplification of (2) is
\[
\boxed{
H(\xi)=S'(\xi)-T(\xi),
}
\tag{5}
\]
where the vector-valued moments are
\[
S(\xi)=\int_{S^2}\theta\,G_r^2\,d\Omega,
\]
\[
T(\xi)=\int_{S^2}
\left(\theta\,|G|^2+2G_rG_T\right)d\Omega.
\]
To prove (5), first contract \(\mathcal N_i\) with \(\theta_i\):
\[
\mathcal N_r
=\partial_\xi(G_r^2)
+\operatorname{div}_{S^2}(G_rG_T)-|G_T|^2.
\]
Then integrate \(\theta_k\operatorname{div}_{S^2}(G_rG_T)\) by parts,
using \(\nabla_{S^2}\theta_k=e_k-\theta_k\theta\), and use
\(G_k=\theta_kG_r+G_{T,k}\). The two copies of
\(\int G_rG_{T,k}\) give the factor \(2\) in \(T\).

For every stationary Stokeslet \(A_b=b+(b\cdot\theta)\theta\),
\[
S(A_b)=0,\qquad T(A_b)=0.
\tag{6}
\]
Both identities follow from parity under \(\theta\mapsto-\theta\).
Thus the renormalized flux vanishes on the entire zero-defect family.
## 3. Main theorem: pressure oscillation versus Hodge defect

Let \(\bar p=\Lambda^{-1}\int_0^\Lambda p(\xi)\,d\xi\), and set
\[
m_\Lambda=
\frac{3}{4\pi\sqrt{9+(2\pi/\Lambda)^2}}.
\]

**Theorem.** Under the hypotheses above,
\[
\boxed{
\begin{aligned}
\|p-\bar p\|_{L^2(0,\Lambda)}
\le m_\Lambda
\Bigg[
&\left(2+\frac{6}{\sqrt{c_\Lambda}}\right)
\sqrt{\frac{L}{\Lambda}}\\
+&\left(2+\frac{3}{\sqrt{c_\Lambda}}\right)
\sqrt{\Lambda\mathcal D}
\Bigg]\sqrt{\mathcal D}.
\end{aligned}
}
\tag{7}
\]
In particular, if
\[
\mathcal D\le \frac{L}{\Lambda^2},
\]
then
\[
\boxed{
\|p-\bar p\|_{L^2(0,\Lambda)}
\le m_\Lambda
\left(4+\frac{9}{\sqrt{c_\Lambda}}\right)
\sqrt{\frac{L\mathcal D}{\Lambda}}.
}
\tag{8}
\]
Thus the nonzero log-frequency degree-one pressure response vanishes
as the square root of the Hodge defect when the tail approaches the
stationary Stokeslet family. The mean \(\bar p\) is not controlled.

### Proof

Let \(A_b\) be the projection in (1), \(E=G-A_b\), and
\[
g(\xi)=\|G(\xi,\cdot)\|_{L^2(S^2)},\quad
e(\xi)=\|E(\xi,\cdot)\|_{L^2(S^2)},\quad
a_0=\|A_b\|_{L^2(S^2)}.
\]
Since the projection is orthogonal and \(A_b\) is constant in \(\xi\),
\[
a_0\le\sqrt{L/\Lambda},
\qquad
\|E\|_{L^2_{\xi,\theta}}\le\sqrt{\mathcal D/c_\Lambda},
\qquad
\|\partial_\xi G\|_{L^2_{\xi,\theta}}\le\sqrt{\mathcal D}.
\tag{9}
\]

The function \(g\) is \(\Lambda\)-periodic. Choose \(\xi_0\) with
\(g(\xi_0)\le\sqrt{L/\Lambda}\). The fundamental theorem of calculus
and Cauchy–Schwarz give
\[
\sup_\xi g(\xi)
\le\sqrt{\frac{L}{\Lambda}}
+\sqrt{\Lambda}\|\partial_\xi G\|_{L^2_{\xi,\theta}}
\le\sqrt{\frac{L}{\Lambda}}+\sqrt{\Lambda\mathcal D}.
\tag{10}
\]
By (5)–(6), \(H=S'(G)-[T(G)-T(A_b)]\). Pointwise in \(\xi\),
\[
|S'(\xi)|
=2\left|\int_{S^2}\theta\,G_r\,\partial_\xi G_r\,d\Omega\right|
\le2g(\xi)\|\partial_\xi G(\xi,\cdot)\|_2.
\tag{11}
\]
The quadratic map \(T\) obeys
\[
|T(G)-T(A_b)|
\le3\big(g(\xi)+a_0\big)e(\xi).
\tag{12}
\]
Indeed, the difference of the \(\theta|G|^2\) terms is bounded by
\((|G|+|A_b|)|E|\), while
\[
|G_rG_T-(A_b)_r(A_b)_T|
\le(|G|+|A_b|)|E|.
\]
Integrating over the sphere and applying Cauchy–Schwarz gives (12).

Taking \(L^2\) in \(\xi\), then using (9)–(10), yields
\[
\begin{aligned}
\|H\|_{L^2_\xi}
&\le2\sup_\xi g(\xi)\sqrt{\mathcal D}
+3\left(\sup_\xi g(\xi)+a_0\right)
  \sqrt{\mathcal D/c_\Lambda}\\
&\le
\left[
\left(2+\frac{6}{\sqrt{c_\Lambda}}\right)
\sqrt{\frac{L}{\Lambda}}
+
\left(2+\frac{3}{\sqrt{c_\Lambda}}\right)
\sqrt{\Lambda\mathcal D}
\right]\sqrt{\mathcal D}.
\end{aligned}
\tag{13}
\]

For \(n\ne0\), (4) and \(|\omega_n|\ge2\pi/\Lambda\) imply
\[
\left|\frac{3}{4\pi(3-i\omega_n)}\right|
\le m_\Lambda.
\]
Parseval therefore gives
\[
\|p-\bar p\|_{L^2_\xi}
\le m_\Lambda\|H-\bar H\|_{L^2_\xi}
\le m_\Lambda\|H\|_{L^2_\xi}.
\]
Combining this with (13) proves (7). If
\(\mathcal D\le L/\Lambda^2\), then
\(\sqrt{\Lambda\mathcal D}\le\sqrt{L/\Lambda}\); adding the
coefficients in (7) proves (8). \(\square\)
## 4. Exact check on the manufactured log-periodic tail

Use the smooth divergence-free axisymmetric example from
RESONANT_R3_LOG_PERIODIC_PRESSURE_FLUX_IDENTITY.md. Let
\[
t=\omega\xi,\quad \Lambda=\frac{2\pi}{\omega},\quad
C=\cos t,\quad S=\sin t,\quad \omega>0,
\]
\[
\mu=\cos\vartheta,\quad
A(\mu)=\mu+\frac{3\mu^2-1}{2},
\]
\[
G=f e_r+g e_\vartheta,\quad
f=A(\mu)C,\quad
g=-\frac12\sqrt{1-\mu^2}(1+\mu)(C-\omega S).
\]
Exact angular and phase integration gives
\[
L=\frac{4\pi^2(3\omega^2+11)}{15\omega},
\qquad
\mathcal D=
\frac{4\pi^2(9\omega^4+45\omega^2+40)}{45\omega}>0.
\tag{14}
\]
The renormalized flux and local pressure coefficient are
\[
H_z(\xi)=-\frac{4\pi}{15}
\left(\omega^2S^2+3\omega\sin(2t)+5C^2\right),
\]
\[
p_z(\xi)=p_{z,0}
-\frac{3(3\omega^2+5)}{10(4\omega^2+9)}\cos(2t)
-\frac{\omega(\omega^2+4)}{5(4\omega^2+9)}\sin(2t).
\]
Their oscillatory norms are
\[
\|H-\bar H\|_2^2
=\frac{4\pi^3(\omega^2+1)(\omega^2+25)}{225\omega},
\]
\[
\|p-\bar p\|_2^2
=\frac{\pi(\omega^2+1)(\omega^2+25)}
       {100\omega(4\omega^2+9)}.
\tag{15}
\]
The ratio is
\[
\frac{\|p-\bar p\|_2^2}{\|H-\bar H\|_2^2}
=\frac{9}{16\pi^2(9+4\omega^2)}.
\]
The pressure mode here has frequency \(2\omega\), so this is strictly
below the operator-norm bound based on the lowest nonzero frequency
\(\omega=2\pi/\Lambda\).

The exact-rational checker verifies the rational multiplier inequalities
and the cancellation in the manufactured norm ratio after the common
\(\pi\)- and \(\omega\)-factors are removed. The analytic derivation of
(7), not the checker, establishes the theorem.
## 5. Interpretation and limits

1. The degree-one pressure oscillation is quantitatively small when the
   log-periodic tail has small Floquet–Hodge defect.
2. The estimate uses both parts of the Floquet–Hodge theorem:
   control of \(\partial_\xi G\) and control of distance from the
   stationary Stokeslet family.
3. The estimate is for the nonzero log-frequency part \(p-\bar p\).
   The mean \(\bar p\) is the local harmonic dipole and remains a global
   pressure-matching problem.
4. The result is restricted to untwisted periodic tails \(Q=I\).
   A rotational Floquet extension requires matching the vector-valued
   pressure-flux twist to the degree-one Floquet representation.
5. This is a conditional tail estimate. It does not prove that the
   candidate profile has the assumed tail, does not verify a numerical
   certificate, and does not construct a Navier–Stokes solution.

**Next mathematical obligation:** determine whether the global Riesz
pressure normalization fixes \(\bar p\) through a spherical-principal-value
average of \(T(G)\), and whether that mean can be controlled by the same
Hodge defect. The present theorem intentionally does not assume such a
matching identity.
