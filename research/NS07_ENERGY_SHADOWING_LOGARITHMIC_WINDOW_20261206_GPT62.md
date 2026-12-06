# NS-07-S14: finite similarity-time energy-shadowing window for exact Leray--Hopf solutions

**Date:** 2026-12-06  
**Status:** conditional relative-energy estimate; not a blow-up theorem.  
**Parent:** finite-energy localized-DSS-core to non-DSS-tail gluing.

## 1. Relative-energy setup

Fix \(L>0\), \(R_p\to\infty\), and \(T_p=(L/R_p)^2\). Let \(u_p\) be the smooth compactly supported approximate field from NS-07-S12, with the projected physical residual decomposition from NS-07-S13. Let \(u\) be any Leray--Hopf solution of the unforced three-dimensional Navier--Stokes equations with the same initial data \(u(0)=u_p(0)\). Define the similarity perturbation
\[
v(s,y)=\sqrt{\tau}\,[u(t,x)-u_p(t,x)],
\quad \tau=T_p-t,\quad s=-\log(\tau/T_p),\quad y=x/\sqrt\tau.
\]
Then \(v(0)=0\) and \(\nabla\cdot v=0\).

Assume the standard relative-energy inequality is valid for the smooth comparison field \(u_p\). The cutoff-uniform gradient bound in (1) follows from the static homotopy estimates: on \(r\le R_p(s)\), \(\nabla W_p=\nabla W\); on \(R_p(s)\le r\le2R_p(s)\),
\[
|\nabla W_p|
\le |\nabla W|+|\nabla\chi_R||W|
+|\nabla^2\chi_R||A|+|\nabla\chi_R||\nabla A|
\le \frac{C_1+c_1C_0+c_2C_0+c_1(C_0+C_1)}{R_p(s)^2}.
\]
Outside \(2R_p(s)\), \(W_p=0\). Smoothness and periodicity/relative periodicity of \(W\) bound its global gradient, so
\[
K:=\sup_{p,s\ge0}\|\nabla_yW_p(s)\|_{L^\infty_y}<\infty.
\tag{1}
\]
This is a conditional use of the smooth comparison-field relative-energy inequality; no uniqueness of arbitrary 3D weak solutions is assumed.

## 2. Similarity energy inequality

The perturbation equation contains the similarity drift
\(\frac12(v+y\cdot\nabla v)\). For divergence-free \(v\),
\[
\int_{\mathbb R^3}v\cdot(y\cdot\nabla v)\,dy
=-\frac32\|v\|_2^2.
\]
Thus the drift contributes \(-\frac14\|v\|_2^2\) on the left side of the energy identity, or \(+\frac14\|v\|_2^2\) on the right. The transport term \(W_p\cdot\nabla v\) and the self-transport term \(v\cdot\nabla v\) cancel in the energy pairing. The stretching term is bounded by \(K\|v\|_2^2\).

Write the similarity forcing as \(F_{2,p}+F_{-1,p}\), with
\[
\|F_{2,p}(s)\|_2
\le B R_p^{-1/2}e^{-s/4}
+D R_p^{-3/2}e^{-3s/4}(a_p+s/2),
\]
\[
\|F_{-1,p}(s)\|_{\dot H^{-1}}
\le C_-R_p^{-1/2}e^{-s/4},
\qquad a_p=1+\log(R_p/r_0).
\]
For any \(\varepsilon>0\), Young's inequality gives
\[
\frac12\frac{d}{ds}\|v\|_2^2
+\frac\nu2\|\nabla v\|_2^2
\le\left(\frac14+K+\varepsilon\right)\|v\|_2^2
+\frac{1}{4\varepsilon}\|F_{2,p}\|_2^2
+\frac{1}{2\nu}\|F_{-1,p}\|_{\dot H^{-1}}^2.
\]
Equivalently, with
\[
\lambda=\frac12+2K+2\varepsilon,
\]
\[
\frac{d}{ds}\|v\|_2^2+\nu\|\nabla v\|_2^2
\le\lambda\|v\|_2^2+g_p(s),
\tag{2}
\]
where
\[
g_p(s)=\frac{1}{2\varepsilon}\|F_{2,p}(s)\|_2^2
+\frac1\nu\|F_{-1,p}(s)\|_{\dot H^{-1}}^2.
\]

## 3. Explicit forcing budget

Using \((a+b)^2\le2a^2+2b^2\) and the Laplace moments,
\[
\int_0^\infty g_p(s)\,ds
\le G_p,
\]
with
\[
\boxed{
G_p=
\left(\frac{2B^2}{\varepsilon}+\frac{2C_-^2}{\nu}\right)R_p^{-1}
+\frac{D^2}{\varepsilon}R_p^{-3}
\left(\frac{2a_p^2}{3}+\frac{4a_p}{9}+\frac4{27}\right).
}
\tag{3}
\]
In particular \(G_p=O(R_p^{-1})\) as \(R_p\to\infty\).

Since \(v(0)=0\), Gronwall applied to (2) yields
\[
\boxed{
\|v(s)\|_2^2\le G_pe^{\lambda s}.
}
\tag{4}
\]
Integrating (2) also gives
\[
\boxed{
\nu\int_0^S\|\nabla v(s)\|_2^2ds
\le G_pe^{\lambda S}.
}
\tag{5}
\]

## 4. Expanding shadowing window

Fix any \(0<\delta<1/\lambda\) and set
\[
S_p=\left(\frac1\lambda-\delta\right)\log(R_p/r_0).
\]
For \(0\le s\le S_p\), (3)--(5) imply
\[
\sup_{0\le s\le S_p}\|v(s)\|_2^2
+\nu\int_0^{S_p}\|\nabla v(s)\|_2^2ds
\le C_\varepsilon (R_p/r_0)^{-\lambda\delta},
\tag{6}
\]
for all sufficiently large \(R_p\), with \(C_\varepsilon\) independent of p. Thus every Leray--Hopf solution with the same smooth initial data remains close to the approximate DSS core in the similarity energy norm on a window whose length grows like \(\log R_p\).

The remaining physical time at the end of this window is
\[
\tau_p(S_p)=T_pe^{-S_p}
=L^2R_p^{-2}(R_p/r_0)^{-1/\lambda+\delta}.
\]
The window therefore reaches a fraction \(1-(R_p/r_0)^{-(1/\lambda-\delta)}\) of the candidate lifetime, but does not reach the terminal time.

## 5. Why this is not yet blow-up

The elementary energy estimate has a positive growth exponent
\(\lambda=\frac12+2K+2\varepsilon\). It permits the perturbation bound to grow like \(e^{\lambda s}\), so for each finite cutoff p it does not control \(s\to\infty\). The vanishing forcing budget \(G_p=O(R_p^{-1})\) buys a logarithmically expanding shadowing window, not infinite-time shadowing.

To reach the singular time one needs a stronger result:
- a spectral/coercive estimate for the linearized DSS operator that removes or controls the positive energy-growth modes;
- a finite-codimension stable-manifold condition with the unstable amplitudes tuned;
- or a nonlinear estimate exploiting structure beyond \(\|\nabla W_p\|_\infty\).

No singularity is inferred from (6). This result quantifies precisely how far ordinary energy stability alone can take the construction.
