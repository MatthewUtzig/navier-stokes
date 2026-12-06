# NS-07-S13: vanishing physical-time energy-forcing norm for the fixed-support cutoff sequence

**Date:** 2026-12-06  
**Status:** conditional scaling theorem combining the NS-07-S9 projected residual with the fixed-support rescaling of NS-07-S12.  
**Parent:** finite-energy localized-DSS-core to non-DSS-tail gluing.

## 1. Similarity-to-physical residual scaling

Let \(T_p=(L/R_p)^2\), \(\tau=T_p-t\), \(s=-\log(\tau/T_p)\), and \(y=x/\sqrt\tau\). Let the projected profile residual have the NS-07-S9 decomposition
\[
\mathcal R_p(s)=F_{2,p}(s)+F_{-1,p}(s),
\]
with
\[
\|F_{2,p}(s)\|_{L^2_y}
\le B R_p^{-1/2}e^{-s/4}
+D R_p^{-3/2}e^{-3s/4}(a_p+s/2),
\tag{1}
\]
and
\[
\|F_{-1,p}(s)\|_{\dot H^{-1}_y}
\le C_-R_p^{-1/2}e^{-s/4},
\tag{2}
\]
where
\[
a_p=1+\log(R_p/r_0),\qquad
C_-=\nu C_H+2\sqrt\pi C_F.
\]
The \(F_2\) term is the moving similarity-generator residual. The \(F_{-1}\) term combines viscous truncation and projected nonlinear stress.

The physical projected forcing components are
\[
f_{2,p}(t,x)=\tau^{-3/2}F_{2,p}(s,x/\sqrt\tau),\qquad
f_{-1,p}(t,x)=\tau^{-3/2}F_{-1,p}(s,x/\sqrt\tau).
\]
Since \(dt=\tau\,ds\), scaling gives
\[
\|f_{2,p}(t)\|_{L^2_x}
=\tau^{-3/4}\|F_{2,p}(s)\|_{L^2_y},
\tag{3}
\]
and, in three dimensions,
\[
\|f_{-1,p}(t)\|_{\dot H^{-1}_x}
=\tau^{-1/4}\|F_{-1,p}(s)\|_{\dot H^{-1}_y}.
\tag{4}
\]
The exponent in (4) follows from the homogeneous scaling
\(\|aF(\cdot/\lambda)\|_{\dot H^{-1}}
=|a|\lambda^{5/2}\|F\|_{\dot H^{-1}}\), with
\(a=\tau^{-3/2}\), \(\lambda=\sqrt\tau\).

## 2. Physical \(L^1_tL^2_x\) bound for the generator part

Using (1) and (3),
\[
\begin{aligned}
\|f_{2,p}\|_{L^1(0,T_p;L^2_x)}
&=\int_0^\infty \tau^{1/4}\|F_{2,p}(s)\|_2\,ds\\
&\le T_p^{1/4}\int_0^\infty e^{-s/4}
\left[
B R_p^{-1/2}e^{-s/4}
+D R_p^{-3/2}e^{-3s/4}(a_p+s/2)
\right]ds\\
&=T_p^{1/4}\left[
2B R_p^{-1/2}
+D R_p^{-3/2}(a_p+1/2)
\right].
\end{aligned}
\]
Since \(T_p^{1/4}=\sqrt{L/R_p}\),
\[
\boxed{
\|f_{2,p}\|_{L^1_tL^2_x}
\le\sqrt L\left[
2B R_p^{-1}
+D R_p^{-2}(a_p+1/2)
\right].
}
\tag{5}
\]

## 3. Physical \(L^2_t\dot H^{-1}_x\) bound for stress and viscosity

Using (2) and (4),
\[
\begin{aligned}
\|f_{-1,p}\|_{L^2_t\dot H^{-1}_x}^2
&=\int_0^\infty
\tau^{1/2}\|F_{-1,p}(s)\|_{\dot H^{-1}_y}^2\,ds\\
&\le T_p^{1/2}C_-^2R_p^{-1}
\int_0^\infty e^{-s/2}e^{-s/2}\,ds\\
&=T_p^{1/2}C_-^2R_p^{-1}.
\end{aligned}
\]
Therefore
\[
\boxed{
\|f_{-1,p}\|_{L^2_t\dot H^{-1}_x}
\le C_-\sqrt L\,R_p^{-1}.
}
\tag{6}
\]

## 4. Vanishing physical energy-forcing norm

Combining (5) and (6), the complete Leray-projected physical residual satisfies
\[
\boxed{
\|f_p\|_{L^1_tL^2_x+\;L^2_t\dot H^{-1}_x}
\le\sqrt L\left[
(2B+C_-)R_p^{-1}
+D R_p^{-2}\left(a_p+\frac12\right)
\right].
}
\tag{7}
\]
Since \(a_p=1+\log(R_p/r_0)\), the right-hand side tends to zero as \(R_p\to\infty\).

This is the natural energy-forcing duality for a velocity perturbation in
\(L^\infty_tL^2_x\cap L^2_t\dot H^1_x\):
- the \(L^1_tL^2_x\) component pairs with the \(L^\infty_tL^2_x\) energy bound;
- the \(L^2_t\dot H^{-1}_x\) component pairs with the \(L^2_t\dot H^1_x\) dissipation bound.

Thus the NS-07-S12 approximate sequence has not only vanishing similarity-time residual, but also a vanishing **physical-time energy-forcing norm**, while retaining fixed physical support and a uniform kinetic-energy bound.

## 5. Scope and decisive remaining gap

The estimate is conditional on the NS-07-S6/S7/S9 profile, pressure and homotopy-cutoff hypotheses. It does not imply that a true unforced solution remains close to the approximate field. In particular, the linearized operator about the candidate core may have unstable modes, and the energy-forcing norm alone does not control them.

The next theorem must establish nonlinear shadowing or a stable-manifold/gluing result in the energy class, with the fixed physical core and shrinking horizons \(T_p\downarrow0\). No exact solution or blow-up theorem is claimed here.
