# Exact periodic Navier–Stokes obstruction to energy-only cubic-H1 uniform integrability

**Date:** 2026-12-05  
**Parent:** \`DSS_L3_ENDPOINT_UNIFORM_INTEGRABILITY.md\`  
**Status:** exact unforced periodic Navier–Stokes example; no blow-up claim.

## 1. Question

Can the standard energy inequality, even together with smooth unforced Navier–Stokes dynamics and vanishing periodwise \(L^2\)-in-time error, force uniform integrability of the cubic \(H^1\) envelope?

No. A high-frequency shear family gives exact global smooth solutions on the three-torus for which the \(L^2\)-in-time norm tends to zero, the energy-dissipation bound stays uniform, but the cubic \(H^1\) moment and its high-value tails diverge.

This is a physical-time periodic-domain obstruction. It does not disprove a stronger similarity-time estimate for a particular DSS perturbation; it shows that the energy inequality alone cannot supply the endpoint UI hypothesis.

## 2. Exact unforced Navier–Stokes shear solution

Let
\[
\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3
\]
with normalized Haar measure \(d\mu=(2\pi)^{-3}dx\). For integer \(k\ge1\) and viscosity \(\nu>0\), define
\[
u_k(x,t)=e^{-\nu k^2t}\sin(kx_2)e_1,\qquad p_k\equiv0.
\]
Then
\[
\nabla\cdot u_k=0,\qquad
(u_k\cdot\nabla)u_k=0,\qquad
\Delta u_k=-k^2u_k,\qquad
\partial_tu_k=\nu\Delta u_k.
\]
Thus \(u_k\) is an exact smooth global solution of the original **unforced** three-dimensional incompressible Navier–Stokes equations on \(\mathbb T^3\).

The normalized Fourier integrals give
\[
\|u_k(t)\|_2^2=\frac12e^{-2\nu k^2t},\qquad
\|\nabla u_k(t)\|_2^2=\frac{k^2}{2}e^{-2\nu k^2t}.
\]
Consequently, with \(b_k(t)=\|u_k(t)\|_{H^1}\),
\[
b_k(t)=\sqrt{\frac{1+k^2}{2}}e^{-\nu k^2t}.
\]

The energy equality is exact:
\[
\frac12\|u_k(t)\|_2^2+
\nu\int_0^t\|\nabla u_k(s)\|_2^2\,ds
=\frac14
=\frac12\|u_k(0)\|_2^2.
\]
## 3. Energy bounds do not control the cubic moment

Fix a physical-time interval \([0,P]\), with \(P>0\), and set
\[
A_k(P)=\int_0^P\|u_k(t)\|_2^2\,dt,\qquad
B_{k,q}(P)=\int_0^P b_k(t)^q\,dt.
\]
Direct integration gives
\[
A_k(P)=\frac{1-e^{-2\nu k^2P}}{4\nu k^2}
\le\frac1{4\nu k^2}\longrightarrow0,
\]
and
\[
B_{k,2}(P)=
\frac{(1+k^2)(1-e^{-2\nu k^2P})}{4\nu k^2}
\le\frac1{2\nu}.
\]
Thus the \(L^2_tL^2_x\) error tends to zero while the standard energy-class \(L^2_tH^1_x\) bound remains uniform.

In contrast,
\[
B_{k,3}(P)=
\frac{((1+k^2)/2)^{3/2}}{3\nu k^2}
(1-e^{-3\nu k^2P})
\sim\frac{k}{3\cdot2^{3/2}\nu}
\longrightarrow\infty.
\]
Hence even exact smooth unforced Navier–Stokes solutions on the torus show that a uniform energy bound does not imply a uniform cubic \(H^1\) time moment.

## 4. The cubic tails are not uniformly integrable

Let \(K>0\) be fixed and write
\[
b_k(0)=\sqrt{\frac{1+k^2}{2}}.
\]
For all sufficiently large \(k\), \(b_k(0)>K\) and the threshold time
\[
t_{k,K}=\frac1{\nu k^2}\log\frac{b_k(0)}K
\]
lies in \((0,P)\). Since \(b_k\) is decreasing,
\[
\begin{aligned}
\int_{\{0\le t\le P:\ b_k(t)>K\}}b_k(t)^3\,dt
&=\frac{b_k(0)^3}{3\nu k^2}
\left(1-\left(\frac K{b_k(0)}\right)^3\right)\\
&\sim\frac{k}{3\cdot2^{3/2}\nu}\longrightarrow\infty.
\end{aligned}
\]
Therefore, for every fixed \(K>0\), the supremum over \(k\) of the cubic tail integral is infinite. The family \(b_k^3\) is not uniformly integrable.

The same conclusion follows from the elementary lower bound \(e^{-x}\le(1+x)^{-1}\): for sufficiently large \(k\), \(b_k(0)\ge2K\) and \(t_{k,K}<P\), so
\[
\int_{\{b_k>K\}}b_k^3\,dt
\ge \frac{7k}{96\nu}.
\]
## 5. Consequence for the DSS tracking program

This exact family rules out the shortcut
\[
\text{standard energy inequality}
\quad\Longrightarrow\quad
\text{uniform integrability of } \|v\|_{H^1}^3.
\]
It also shows that the combination
\[
\int\|v\|_2^2\,dt\to0,\qquad
\sup\int\|v\|_{H^1}^2\,dt<\infty
\]
does not by itself imply vanishing cubic \(H^1\) moments, even when the fields solve the unforced equations.

The example is on \(\mathbb T^3\), and the time variable here is physical time. It is not a counterexample to a similarity-time estimate that uses additional DSS structure, a profile equation, a weighted stability estimate, or a specific perturbation equation. Those extra structures are precisely where a successful proof of (UI) must obtain information unavailable from energy alone.

## 6. Scope

- The shear family is an exact, global, smooth, unforced Navier–Stokes solution on the periodic domain.
- It has uniformly bounded energy and dissipation on every fixed interval.
- Its \(L^2_tL^2_x\) norm tends to zero as frequency grows.
- Its cubic \(H^1\) moment and high-value cubic tails diverge.
- It does not blow up, and it is not an example of a DSS profile-to-solution perturbation.
- It does not rule out deriving (UI) from stronger similarity-variable or stability hypotheses.

**Research implication:** any derivation of endpoint uniform integrability must use more than the Leray–Hopf energy inequality and generic parabolic smoothing. A viable route must exploit quantitative perturbation stability, a higher-order weighted estimate, or a structural cancellation specific to the candidate DSS profile.
