# BKM-unit interval concentration theorem for unforced 3D Navier-Stokes

**Date:** 2026-12-05  
**Status:** exact necessary concentration theorem derived from BKM continuation and the energy inequality. Not a blow-up construction.  
**Related work:** the effective-volume and geometric-cascade analysis in the master research programme.

## 1. Definitions and hypotheses

Let \(u\) be a smooth unforced incompressible Navier-Stokes solution on
\(\mathbb R^3\) or \(\mathbb T^3\), with viscosity \(\nu>0\), finite-energy
initial data \(u_0\), and maximal smooth existence time \(T^*<\infty\).
Write
\[
\omega=\nabla\times u,\qquad
M(t)=\|\omega(t)\|_{L^\infty},\qquad
E(t)=\|\omega(t)\|_{L^2}^2.
\]
For divergence-free fields with the usual decay or periodic boundary
conditions, \(E(t)=\|\nabla u(t)\|_2^2\). Define the effective vorticity
volume
\[
V_{\rm eff}(t)=\frac{E(t)}{M(t)^2}
\]
when \(M(t)>0\), and set \(M(t)^2/E(t)=0\) when \(\omega(t)\equiv0\).
Thus \(1/V_{\rm eff}=M^2/E\) almost everywhere.

The energy inequality gives
\[
D(t):=\int_0^t E(s)\,ds
\leq \frac{\|u_0\|_2^2}{2\nu}.
\tag{1}
\]
The BKM continuation criterion requires
\[
B(t):=\int_0^t M(s)\,ds\longrightarrow\infty
\qquad(t\uparrow T^*).
\tag{2}
\]

## 2. Exact interval inequality

For every measurable interval \(I\subset[0,T^*)\), define
\[
B_I=\int_I M(t)\,dt,\quad
D_I=\int_I E(t)\,dt,\quad
K_I=\int_I\frac{dt}{V_{\rm eff}(t)}.
\]
Since \(M=\sqrt E\,\sqrt{1/V_{\rm eff}}\) almost everywhere, Cauchy-Schwarz gives
\[
\boxed{\quad B_I^2\leq D_I K_I.\quad}
\tag{3}
\]
If \(D_I=0\), then \(M=0\) almost everywhere on \(I\), so \(B_I=0\);
the nontrivial case has \(D_I>0\). In particular,
\[
\boxed{\quad K_I\geq \frac{B_I^2}{D_I}.\quad}
\tag{4}
\]

Taking \(I=[0,t]\) and using (1) yields the quantitative global bound
\[
\boxed{\quad
\int_0^t\frac{ds}{V_{\rm eff}(s)}
\geq
\frac{2\nu}{\|u_0\|_2^2}
\left(\int_0^t\|\omega(s)\|_\infty\,ds\right)^2.
\quad}
\tag{5}
\]
Thus the inverse-effective-volume integral grows at least quadratically
in the accumulated BKM vorticity integral, not merely to infinity.

## 3. Unit-BKM-mass interval theorem

Because \(B(t)\) is continuous and diverges at \(T^*\), choose increasing
times \(t_n\uparrow T^*\) such that
\[
B(t_n)=n,\qquad n=1,2,\ldots.
\]
Let
\[
I_n=[t_n,t_{n+1}],\quad
\tau_n=t_{n+1}-t_n,\quad
D_n=\int_{I_n}E(t)\,dt,\quad
K_n=\int_{I_n}\frac{dt}{V_{\rm eff}(t)}.
\]
Each interval carries exactly one unit of BKM mass:
\[
\int_{I_n}M(t)\,dt=1.
\]
The intervals are disjoint, so (1) implies
\[
\sum_{n=1}^{\infty}D_n
\leq\frac{\|u_0\|_2^2}{2\nu}.
\]
In particular \(D_n\to0\). Applying (4) separately on every interval gives
\[
\boxed{\quad K_n\geq\frac1{D_n}\longrightarrow\infty.\quad}
\tag{6}
\]
This is stronger than global divergence: the inverse-effective-volume
integral on each successive unit-BKM-mass interval itself diverges as
the interval index increases.

Summing and applying Cauchy-Schwarz to the positive sequence \(D_n\),
\[
\begin{aligned}
\sum_{n=1}^N K_n
&\geq\sum_{n=1}^N\frac1{D_n}
\geq\frac{N^2}{\sum_{n=1}^N D_n}\\
&\geq\boxed{\frac{2\nu}{\|u_0\|_2^2}N^2}.
\end{aligned}
\tag{7}
\]
Thus after \(N\) units of accumulated BKM vorticity, the cumulative
inverse-effective-volume budget is at least quadratic in \(N\).

There is also a pointwise-in-time consequence. Since
\(\tau_n\to0\), (6) and the averaging principle imply that for each \(n\)
there is a Lebesgue point \(s_n\in I_n\) such that
\[
\frac1{V_{\rm eff}(s_n)}
\geq\frac{K_n}{\tau_n}
\geq\frac1{\tau_nD_n}.
\]
Therefore
\[
\boxed{\quad
V_{\rm eff}(s_n)\leq\tau_nD_n\longrightarrow0.
\quad}
\tag{8}
\]
Every finite-time BKM blow-up must exhibit a sequence of times, with
one unit of BKM mass between successive times, at which the effective
vorticity volume collapses to zero.

## 4. Connection to geometric cascade models

Suppose a geometric stage model has
\[
B_n\asymp(q\delta)^n,\qquad
D_n\asymp(q^2\mu\delta)^n,
\]
where \(0<\delta<1\) is the duration ratio and \(\mu\) is the
high-vorticity effective-volume ratio. The interval inequality gives
\[
K_n\gtrsim
\left(\frac{(q\delta)^2}{q^2\mu\delta}\right)^n
=\left(\frac{\delta}{\mu}\right)^n.
\tag{9}
\]
The BKM and finite-dissipation requirements \(q\delta\geq1\) and
\(q^2\mu\delta<1\) imply
\[
\mu<\frac1{q^2\delta}\leq\delta.
\]
Hence the lower-bound scale in (9) grows geometrically. This quantifies
the concentration requirement behind the earlier condition \(\mu<\delta\).

For the rational fixture
\[
q=\frac{376}{361},\quad
\delta=\frac{49}{50},\quad
\mu=\frac9{10},
\]
one has
\[
q\delta=\frac{9212}{9025}>1,\qquad
q^2\mu\delta=\frac{15586704}{16290125}<1,
\qquad
\frac{\delta}{\mu}=\frac{49}{45}>1.
\]
The exact-rational checker verifies these ratios and the Cauchy
stage-factor identity.

## 5. Simulation and certificate diagnostics

For any unforced numerical trajectory, record on the same time grid:
\[
M(t)=\|\omega(t)\|_\infty,\quad
E(t)=\|\omega(t)\|_2^2,\quad
V_{\rm eff}(t)=E(t)/M(t)^2.
\]
Partition the time series by unit increments of the accumulated
\(\int M\,dt\). For every resulting interval, measure \(\tau_n,D_n,K_n\).
The necessary checks are
\[
D_nK_n\geq1,\qquad K_n\geq1/D_n,\qquad
\min_{I_n}V_{\rm eff}\leq\tau_nD_n
\]
(with the last relation interpreted at a suitable sampled or validated
Lebesgue point). Check grid and timestep convergence. Finite Galerkin
runs cannot establish a continuum singularity.

## 6. Scope

Equations (3)--(8) are necessary consequences of BKM continuation and
the energy inequality. They do not construct a singular solution and
do not imply that satisfying the concentration conditions is sufficient
for blow-up. The geometric model adds its own stage-comparability
hypotheses; (3)--(8) do not require those hypotheses.