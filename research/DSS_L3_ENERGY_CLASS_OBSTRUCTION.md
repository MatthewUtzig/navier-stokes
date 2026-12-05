# Energy-class obstruction to the Cesàro L3 tracking criterion

**Date:** 2026-12-05  
**Parent:** \`DSS_L3_MOMENT_TRACKING_TRANSFER.md\`  
**Branch:** \`research/dss-moment-energy-obstruction-20261205\`  
**Status:** interpolation obstruction proved; no PDE counterexample claimed.

## 1. Question

Does the standard Leray–Hopf energy control automatically imply the Cesàro \(L^3\) tracking-error condition used by the preceding transfer theorem? No. The similarity-time weight is critical and is not controlled by the unweighted energy-dissipation integral.

## 2. Scaling and interpolation

Write \(\tau=T-t\), \(s=-\log\tau\), and use the Navier–Stokes similarity scaling
\[
U(y,s)=\sqrt{\tau}\,u(\sqrt{\tau}\,y,t).
\]
The \(L^3\) norm is invariant:
\[
\|U(\cdot,s)\|_3=\|u(\cdot,t)\|_3.
\]
For a physical-space tracking difference \(v(t)\), define \(g(t)=\|\nabla v(t)\|_2\). In three dimensions, interpolation and Sobolev give
\[
\|v(t)\|_3^3
\le \|v(t)\|_2^{3/2}\|v(t)\|_6^{3/2}
\le C_S^{3/2}\|v(t)\|_2^{3/2}g(t)^{3/2}.
\]
If \(\sup_{t<T}\|v(t)\|_2\le E\), then
\[
\frac1S\int_{s_0}^{S} e(s)^3\,ds
\le
\frac{C_S^{3/2}E^{3/2}}{S}
\int_{t_0}^{T-e^{-S}}\frac{g(t)^{3/2}}{T-t}\,dt,
\]
where \(e(s)\) denotes the corresponding scale-invariant \(L^3\) tracking error (for a global difference; local norms are bounded by it).

The energy inequality supplies an unweighted bound on \(\int g(t)^2\,dt\), not the singularly weighted integral on the right.

## 3. Scalar obstruction

The gap is genuine at the level of these function-space bounds. Take the scalar envelope \(g(t)\equiv1\) on \([t_0,T)\). Then
\[
\int_{t_0}^{T}g(t)^2\,dt=T-t_0<\infty,
\]
but
\[
\int_{t_0}^{T}\frac{g(t)^{3/2}}{T-t}\,dt=\infty.
\]
Thus an \(L^2_t\) dissipation bound plus a uniform \(L^2_x\) bound does not, by this interpolation route, imply finite similarity-time Cesàro \(L^3\) moment. This scalar example is **not** a Navier–Stokes solution and is not a PDE counterexample; it only disproves the proposed implication from the energy bounds alone.

## 4. A sufficient stronger weighted estimate

For any \(\alpha>1\), Hölder yields
\[
\int_{t_0}^{T}\frac{g(t)^{3/2}}{T-t}\,dt
=
\int_{t_0}^{T}
\big((T-t)^{-\alpha}g(t)^2\big)^{3/4}
(T-t)^{-1+3\alpha/4}\,dt
\]
\[
\le
\left(\int_{t_0}^{T}(T-t)^{-\alpha}g(t)^2\,dt\right)^{3/4}
\left(\int_{t_0}^{T}(T-t)^{-4+3\alpha}\,dt\right)^{1/4}.
\]
The second integral is finite precisely when \(\alpha>1\). Therefore a weighted dissipation estimate
\[
\int_{t_0}^{T}(T-t)^{-\alpha}g(t)^2\,dt<\infty,\qquad \alpha>1,
\]
is sufficient to make the similarity-time \(L^3\) tracking moment finite, hence its Cesàro average tends to zero. This is a strong additional hypothesis, not a consequence of the standard energy inequality.

## 5. Research implication

The moment-transfer theorem is useful only if its hypothesis can be obtained from a genuine PDE estimate or a validated construction. The standard energy inequality does not provide that bridge. A productive next step is to search for a structural cancellation or a localized vorticity/pressure estimate that controls the critical similarity-time error without assuming the above supercritical weighted dissipation.

## 6. Non-claims

- No Navier–Stokes solution with this scalar envelope has been constructed.
- No blow-up or regularity theorem is proved here.
- The estimate is an obstruction to one route from energy bounds to the Cesàro hypothesis, not a proof that the Cesàro hypothesis is false for actual solutions.
