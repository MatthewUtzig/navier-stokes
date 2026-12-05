# Log-periodic far-field transport for backward DSS profiles

**Date:** 2026-12-05  
**Status:** conditional asymptotic lemma under uniform strong far-field derivative and pressure-gradient bounds.

## 1. Main observation

A backward discretely self-similar profile need not have a radius-independent angular coefficient in its \(r^{-1}\) tail. The profile equation instead gives a transport law in logarithmic radius. This permits a log-periodic far-field coefficient and explains why the period-integrated spherical trace can converge even when \(rW(s,r\omega)\) has no pointwise limit as \(r\to\infty\).

Assume
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla Q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
with uniform far-field bounds
\[
W=O(r^{-1}),\qquad
\nabla W=O(r^{-2}),\qquad
\Delta W=O(r^{-3}),\qquad
\nabla Q=O(r^{-3}).
\]
Assume also DSS monodromy
\[
W(s+\mathcal P,y)=U W(s,U^{-1}y),
\qquad U\in O(3).
\]

## 2. Logarithmic-radius variables

Write \(y=r\omega\), \(z=\log r\), and define
\[
F(s,z,\omega)=e^zW(s,e^z\omega)=rW(s,r\omega).
\]
Then
\[
\partial_sW=e^{-z}F_s,
\qquad
y\cdot\nabla W=e^{-z}(F_z-F),
\]
so the two linear similarity-drift terms combine exactly:
\[
\frac12W+\frac12(y\cdot\nabla)W
=\frac12e^{-z}F_z.
\]

Put \(q(s,z,\omega)=e^{2z}(Q(s,e^z\omega)-c(s))\). Componentwise,
\[
\Delta W=e^{-3z}\mathcal L(F),\qquad
\mathcal L(F)=F_{zz}-F_z+\Delta_{\mathbb S^2}F,
\]
and
\[
\nabla Q=e^{-3z}\mathcal P(q),\qquad
\mathcal P(q)=\omega(q_z-2q)+\nabla_{\mathbb S^2}q.
\]
Define \(\mathcal N(F)=e^{3z}(W\cdot\nabla)W\). The assumptions
\(W=O(e^{-z})\), \(\nabla W=O(e^{-2z})\),
\(\Delta W=O(e^{-3z})\) and \(\nabla Q=O(e^{-3z})\)
make \(\mathcal N,\mathcal L,\mathcal P\) uniformly bounded.

Multiplying the profile equation by \(e^z\) gives
\[
\boxed{
\left(\partial_s+\frac12\partial_z\right)F
=e^{-2z}\mathcal H(s,z,\omega),
\qquad |\mathcal H|\le C.
}
\]

This is the leading far-field transport equation. Its homogeneous characteristics keep
\[
\xi=z-\frac{s}{2}
\]
constant.

## 3. Existence of a log-periodic tail profile

Along a characteristic \(s_t=s+t\), \(z_t=z+t/2\),
\[
\frac{d}{dt}F(s+t,z+t/2,\omega)
=e^{-2z-t}\mathcal H(s+t,z+t/2,\omega).
\]
The right-hand side is integrable on \(t\in[0,\infty)\). Therefore the limit
\[
G(\xi,\omega)
=\lim_{t\to\infty}F(s+t,z+t/2,\omega),
\qquad \xi=z-\frac{s}{2},
\]
exists, is independent of the chosen point on the same characteristic, and satisfies
\[
\boxed{
F(s,z,\omega)=G\left(z-\frac{s}{2},\omega\right)+O(e^{-2z}).
}
\]
The error is uniform in \(s,\omega\) when the far-field constants are uniform.

Thus the natural leading tail is generally a function on a logarithmic-radius cylinder, not merely a function of angle.

## 4. DSS monodromy becomes log-periodicity

In logarithmic variables the DSS relation is
\[
F(s+\mathcal P,z,\omega)
=U F(s,z,U^{-1}\omega).
\]
Passing to the characteristic limit gives
\[
\boxed{
G\left(\xi-\frac{\mathcal P}{2},\omega\right)
=U G(\xi,U^{-1}\omega).
}
\]

Define the angular energy
\[
g(\xi)=\int_{\mathbb S^2}|G(\xi,\omega)|^2\,d\omega.
\]
Orthogonality of \(U\) and invariance of spherical measure imply
\[
g\left(\xi-\frac{\mathcal P}{2}\right)=g(\xi).
\]
Therefore \(g\) is periodic in logarithmic radius with period \(\mathcal P/2\).

The divergence-free constraint also has a useful far-field form. In the same variables,
\[
\nabla\cdot W=e^{-2z}\left[
\omega\cdot(F_z-F)+\operatorname{div}_{\mathbb S^2}F
\right]=0.
\]
If the characteristic convergence holds with one angular derivative, then the limiting tail satisfies
\[
\omega\cdot(G_\xi-G)+\operatorname{div}_{\mathbb S^2}G=0.
\]
This is an additional constraint for a numerical representation of \(G\).

## 5. The tail coefficient is a compact-cylinder integral

The period-integrated spherical trace is
\[
\Sigma(R)=\int_0^{\mathcal P}\int_{\mathbb S^2}
|F(s,\log R,\omega)|^2\,d\omega\,ds.
\]
Using \(F=G(\log R-s/2,\omega)+O(R^{-2})\), boundedness of \(F,G\), and the log-periodicity of \(g\),
\[
\begin{aligned}
\Sigma(R)
&=\int_0^{\mathcal P}g\left(\log R-\frac{s}{2}\right)\,ds
  +O(R^{-2})\\
&=2\int_{\log R-\mathcal P/2}^{\log R}g(\xi)\,d\xi
  +O(R^{-2})\\
&=2\int_0^{\mathcal P/2}g(\xi)\,d\xi+O(R^{-2}).
\end{aligned}
\]

Consequently,
\[
\boxed{
L=2\int_0^{\mathcal P/2}\int_{\mathbb S^2}
|G(\xi,\omega)|^2\,d\omega\,d\xi.
}
\]

The tail coefficient is the squared \(L^2\) norm of a log-periodic profile on the compact cylinder
\([0,\mathcal P/2]\times\mathbb S^2\).

The special case \(G(\xi,\omega)=A(\omega)\) recovers
\(L=\mathcal P\int_{\mathbb S^2}|A|^2\), but a constant angular coefficient is not required.

## 6. Consequences for certificate design

The numerical certificate can target the compact-cylinder function \(G\) rather than attempt to infer a radius-independent angular limit.

Required ingredients:

1. Certified bounds on the rescaled profile equation's remainder \(\mathcal H\).
2. A rigorous characteristic integration bound for \(F-G\).
3. The DSS rotation/monodromy relation for \(G\).
4. A certified lower or upper interval enclosure of
   \(2\int_0^{\mathcal P/2}\int_{\mathbb S^2}|G|^2\).
5. A rigorous comparison between the finite-radius numerical profile and \(G\).

The strong-profile \(L>0\) exclusion lemma implies that \(G\) cannot vanish identically for a nonzero profile satisfying all its hypotheses. The finite-cylinder representation makes this positivity test explicit and suitable for interval arithmetic.

## 7. Scope

This argument is conditional on the stated uniform far-field bounds, including the Laplacian and pressure-gradient decay. Those bounds must be matched to the exact profile class in the blow-up theorem and certificate-to-profile theorem.

The lemma does not construct \(G\) numerically, verify the missing certificate, or establish existence of the DSS profile. It supplies a structured asymptotic representation and a compact-domain target for rigorous computation.
