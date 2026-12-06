# Global L3 is not controlled by similarity-variable homogeneous H1 tracking

**Date:** 2026-12-06  
**Status:** exact scaling obstruction; not a Navier–Stokes solution and not a blow-up theorem.

## 1. Similarity scaling

Let \(\tau=T-t\), \(y=x/\sqrt\tau\), and \(u(t,x)=\tau^{-1/2}W(s,y)\). Then
\[
\|u(t)\|_2=\tau^{1/4}\|W(s)\|_2,\quad
\|u(t)\|_3=\|W(s)\|_3,\quad
\|\nabla_xu(t)\|_2=\tau^{-1/4}\|\nabla_yW(s)\|_2.
\]
A uniform physical energy bound permits \(\|W(s)\|_2\) to grow like \(\tau^{-1/4}\).

## 2. Exact solenoidal scaling family

Fix nonzero \(V\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), divergence-free (for example, the curl of a compactly supported smooth vector potential). For \(R\ge1\), \(\varepsilon>0\), set
\[
E_{\varepsilon,R}(y)=\varepsilon R^{-1/2}V(y/R).
\]
It remains smooth, compactly supported and divergence-free. Change of variables gives
\[
\|\nabla E\|_2=\varepsilon\|\nabla V\|_2,\quad
\|E\|_6=\varepsilon\|V\|_6,
\]
\[
\|E\|_2=\varepsilon R\|V\|_2,\quad
\|E\|_3=\varepsilon R^{1/2}\|V\|_3.
\]
Thus homogeneous \(\dot H^1\) control (and its Sobolev \(L^6\) consequence) does not control global \(L^3\): take \(R\to\infty\) at fixed \(\varepsilon\).

## 3. Time-dependent obstruction compatible with bounded physical energy

Choose \(\varepsilon(\tau)=\tau^{1/16}\) and \(R(\tau)=\tau^{-1/4}\). Then
\[
\|\nabla_yE(s)\|_2=O(\tau^{1/16})\to0,\quad
\|E(s)\|_6=O(\tau^{1/16})\to0,
\]
\[
\|E(s)\|_3\asymp\tau^{-1/16}\to\infty,\quad
\|E(s)\|_2\asymp\tau^{-3/16}.
\]
The corresponding physical-scale error
\[
e(t,x)=\tau^{-1/2}E(s,x/\sqrt\tau)
\]
satisfies \(\|e(t)\|_2=O(\tau^{1/16})\to0\), while \(\|e(t)\|_3\asymp\tau^{-1/16}\to\infty\). Its physical support radius scales like \(\tau^{1/4}\).

This is a kinematic counterexample to the proposed norm implication. It is **not** asserted to solve Navier–Stokes; the family has not been made to satisfy the evolution equation, pressure relation, or DSS recurrence.

## 4. Consequence for the ESS route

The Escauriaza–Seregin–Šverák endpoint criterion requires a global \(L^\infty_tL^3_x\) hypothesis. A lower bound on \(L^3\) over one fixed similarity ball, or homogeneous-H1 smallness of a profile error, is not a substitute for a global upper bound on \(\|u(t)\|_{L^3(\mathbb R^3)}\).

In particular, scaling and Sobolev interpolation do not imply
\[
\|\nabla_yE(s)\|_2\to0,\quad
\sup_{t<T}\|u(t)\|_2<\infty
\quad\Longrightarrow\quad
\sup_{t<T}\|u(t)\|_3<\infty.
\]

## 5. Quantitative interpolation threshold

If the error is genuinely in global \(L^2_y\cap L^6_y\), then
\[
\|E\|_3\le\|E\|_2^{1/2}\|E\|_6^{1/2}
\le C\|E\|_2^{1/2}\|\nabla E\|_2^{1/2}.
\]
A uniform physical energy bound gives at best \(\|E(s)\|_2\le C\tau^{-1/4}\). A sufficient rate for uniform global \(L^3\) control of this error is therefore
\[
\|\nabla E(s)\|_2=O(\tau^{1/4}).
\]
Mere convergence to zero is insufficient. This sufficient rate is not necessary and presupposes that the error itself is globally in \(L^2\); if the reference profile is not in \(L^2\), the physical energy bound on \(u\) does not automatically put \(u-W_{\rm profile}\) in \(L^2\).

## 6. Repair options and claim boundary

An ESS-based route needs an additional genuinely global hypothesis, proved for the actual physical solution: a sufficiently strong global rescaled \(L^2\) error bound, a global \(L^3\) error bound, or a uniform quantitative tail estimate controlling the exterior \(L^3\) mass. Alternatively, avoid ESS if the direct profile-to-\(H^1\) blow-up theorem already supplies the desired conclusion.

The companion exact-rational checker verifies exponents only. Classification: exact scaling lemma / norm-implication obstruction. It establishes no Navier–Stokes trajectory, profile equation, pressure compatibility, DSS recurrence or blow-up theorem.
