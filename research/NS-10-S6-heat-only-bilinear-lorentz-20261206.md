# NS-10-S6 — Global-time Lorentz heat response and drift commutator

**Date:** 2026-12-06  
**Parent:** NS-10 — Q4 localized vortex-compression feedback  
**Branch:** `research/NS-10-S6-heat-only-bilinear-lorentz-20261206`  
**Base:** `7b77c19d472188dca38f654af437dbdaba33b313`  
**Evidence level:** R1 — rigorous conditional/model estimate with explicit hypotheses  
**Status:** analytic result; not a full Navier–Stokes closure

## 1. Purpose and scope

The axisymmetric 5D lift uses
[
X=(X',z)\in\mathbb R^4\times\mathbb R,\qquad r=|X'|,
\quad \xi=\frac{u^\theta}{r},\quad
\eta=\frac{\omega^\theta}{r},\quad
V=(aX',u^z),\quad a=\frac{u^r}{r}.
]
For smooth axisymmetric solutions the lifted equations are
[
(\partial_t+V\cdot\nabla_5)\xi+2a\xi=\nu\Delta_5\xi,
\qquad
(\partial_t+V\cdot\nabla_5)\eta
=\nu\Delta_5\eta+\partial_z(\xi^2),
\qquad \nabla_5\cdot V=2a.
]

This subtask isolates the zero-drift heat response of the quadratic swirl source and then derives the exact obstruction to transferring the estimate to a nonzero drift. It does **not** assume that (V=0) is preserved by the full Navier–Stokes evolution: centrifugal pressure/meridional coupling generally generates drift even from initially pure-swirl data.

## 2. Heat-only model theorem

Let \(\Phi\in C_c^\infty(\mathbb R^5)\) be real-valued and radial in (X'\). Put
[
F(s)=e^{s\Delta_5}\Phi,\qquad
H(\tau)=\int_0^\tau e^{(\tau-s)\Delta_5}
\partial_z(F(s)^2)\,ds.
]

**Theorem.** There is a dimension-only constant (C\) such that
[
\|H(\tau)\|_{L^{5,1}}\le
\begin{cases}
2\tau\,\|\Phi\|_\infty\,
\|\partial_z\Phi\|_{L^{5,1}},&0<\tau\le1,\\[2mm]
C\tau^{-3/2}\|\Phi\|_2^2,&\tau\ge1.
\end{cases}
]
Consequently,
[
\int_0^\infty\|H(\tau)\|_{L^{5,1}}\,d\tau
\le C\big(\|\Phi\|_\infty\|\partial_z\Phi\|_{L^{5,1}}
+\|\Phi\|_2^2\big)<\infty.
]

Here (L^{p,q}\) denotes the usual Lorentz space. The estimate is global in model time, not merely a short-time asymptotic.

## 3. Heat-kernel estimates used

Gaussian scaling and Lorentz Young inequalities in dimension five give
[
\|e^{s\Delta}f\|_{L^{5,2}}\le Cs^{-3/4}\|f\|_2,
\qquad
\|\nabla e^{s\Delta}f\|_{L^{5,2}}
\le Cs^{-5/4}\|f\|_2,
]
[
\|\nabla e^{s\Delta}h\|_{L^{5,1}}
\le Cs^{-5/2}\|h\|_1,
\qquad
\|e^{s\Delta}h\|_{L^{5,1}}
\le Cs^{-1/2}\|h\|_{L^{5/2,1}}.
]
The Lorentz product inequality used below is
[
\|fg\|_{L^{5/2,1}}
\le C\|f\|_{L^{5,2}}\|g\|_{L^{5,2}}.
]

## 4. Proof

For (0<\tau\le1\), positivity and contraction of the heat semigroup on (L^\infty\) and (L^{5,1}\) imply
[
\begin{aligned}
\|H(\tau)\|_{5,1}
&\le\int_0^\tau\|\partial_z(F(s)^2)\|_{5,1}\,ds\\
&\le2\tau\|\Phi\|_\infty
\|\partial_z\Phi\|_{5,1}.
\end{aligned}
]

For (\tau\ge1\), split the Duhamel integral at (s=\tau/2\).

**Early source, (0\le s\le\tau/2\).** Commute the derivative onto the heat kernel:
[
\begin{aligned}
\int_0^{\tau/2}
\|e^{(\tau-s)\Delta}\partial_z(F(s)^2)\|_{5,1}\,ds
&\le C\int_0^{\tau/2}
(\tau-s)^{-5/2}\|F(s)^2\|_1\,ds\\
&\le C\tau^{-3/2}\|\Phi\|_2^2,
\end{aligned}
]
since (\|F(s)\|_2\le\|\Phi\|_2\).

**Late source, (\tau/2\le s\le\tau\).** Keep the derivative on the already-smoothed product:
[
\|\partial_z(F(s)^2)\|_{5/2,1}
\le C\|F(s)\|_{5,2}\|\partial_zF(s)\|_{5,2}
\le Cs^{-2}\|\Phi\|_2^2.
]
Therefore
[
\begin{aligned}
\int_{\tau/2}^{\tau}
\|e^{(\tau-s)\Delta}\partial_z(F(s)^2)\|_{5,1}\,ds
&\le C\|\Phi\|_2^2
\int_{\tau/2}^{\tau}(\tau-s)^{-1/2}s^{-2}\,ds\\
&\le C\tau^{-3/2}\|\Phi\|_2^2.
\end{aligned}
]
Both tail contributions are integrable because (3/2>1\). This proves the theorem.

## 5. Exact concentration scaling

For (0<\varepsilon\ll1\), define the smooth lifted swirl seed and its heat-only response by
[
\xi_\varepsilon(x,t)
=\varepsilon^{-3/2}
F\!\left(\frac{\nu t}{\varepsilon^2},
\frac{x}{\varepsilon}\right),
\qquad
\eta_\varepsilon^{\rm heat}(x,t)
=\nu^{-1}\varepsilon^{-2}
H\!\left(\frac{\nu t}{\varepsilon^2},
\frac{x}{\varepsilon}\right).
]
Direct substitution verifies
[
\partial_t\xi_\varepsilon=\nu\Delta_5\xi_\varepsilon,
\qquad
\partial_t\eta_\varepsilon^{\rm heat}
=\nu\Delta_5\eta_\varepsilon^{\rm heat}
+\partial_z(\xi_\varepsilon^2),
\qquad \eta_\varepsilon^{\rm heat}(0)=0.
]
Lorentz scaling gives
[
\int_0^\infty
\|\eta_\varepsilon^{\rm heat}(t)\|_{L^{5,1}_x}\,dt
=\varepsilon\nu^{-2}
\int_0^\infty\|H(\tau)\|_{L^{5,1}}\,d\tau
\le C_\Phi\varepsilon\nu^{-2}.
]
Thus the accumulated critical response tends to zero linearly in the concentration parameter in this decoupled heat model.

At the same time,
[
\|\partial_z(\xi_\varepsilon(0)^2)\|_2
=\varepsilon^{-3/2}
\|\partial_z(\Phi^2)\|_2,
\qquad
\|\nabla_5\xi_\varepsilon(0)\|_2
=\|\nabla_5\Phi\|_2.
]
For the corresponding physical pure-swirl velocity (u^\theta=r\xi_\varepsilon\), the kinetic energy is
[
E_\varepsilon=\frac{1}{2\pi}
\|\xi_\varepsilon(0)\|_{L^2(\mathbb R^5)}^2
=\frac{\varepsilon^2}{2\pi}\|\Phi\|_2^2.
]
This is the precise contrast: the initial source (L^2) norm diverges like (\varepsilon^{-3/2}\), while the heat-only time-integrated (L^{5,1}\) response is (O(\varepsilon\nu^{-2})\). The construction is a source-concentration diagnostic, not an unforced NS solution: the full evolution does not keep its meridional drift zero.

## 6. Exact derivative-transfer commutator for nonzero drift

Let (V(x,t)) be a smooth drift and let (U_V(t,s)) denote the evolution operator for
[
(\partial_t+V\cdot\nabla-\nu\Delta)w=0.
]
For (w(\tau)=U_V(\tau,s)g\), differentiating the equation gives
[
(\partial_t+V\cdot\nabla-\nu\Delta)
\partial_z w
=-(\partial_zV)\cdot\nabla w.
]
Duhamel's formula therefore yields the exact identity
[
\boxed{
U_V(t,s)\partial_z g
=\partial_z U_V(t,s)g
+\int_s^t U_V(t,\tau)
\big[(\partial_zV(\tau))\cdot
\nabla U_V(\tau,s)g\big],d\tau.}
]
The second term is the derivative-transfer commutator. It vanishes for the heat model (V=0\), but it is not controlled by the divergence of (V\) alone.

A simple shear diagnostic is
[
V_B(x)=B\sin(z)e_1.
]
It satisfies (\nabla\cdot V_B=0\) for every (B\), while
[
\partial_zV_B=B\cos(z)e_1.
]
For smooth (g\), the right derivative at (t=s\) of
(U_{V_B}(t,s)\partial_zg-\partial_zU_{V_B}(t,s)g\)
is
[
B\cos(z)\,\partial_{x_1}g.
]
Hence a bound on the derivative-transfer defect cannot be inferred from a bound on (\int\|\nabla\cdot V\|_\infty dt\) alone. This is an algebraic obstruction to a naive extension, not a counterexample to the axisymmetric NS equations.

## 7. Consequence for the full axisymmetric problem

For the NS lift, (V=(aX',u^z)\) and
[
\partial_zV=(X'\partial_za,\partial_zu^z).
]
The divergence-only Nash estimate for (U_V\) controls scalar (L^p\) growth and (L^2\to L^{5,1}\) smoothing through
(D(T)=\int_0^T\|\nabla_5\cdot V\|_\infty dt\).
It does **not** provide the spatial-gradient estimate or the (\partial_zV\)-commutator bound required to move the derivative off (\xi^2\). The heat-only theorem therefore cannot be inserted into the full drift-coupled Duhamel formula without an additional argument.

There are now two distinct closure routes:
1. Keep (\partial_z(\xi^2)=2\xi\partial_z\xi\) in (L^2\), and close the existing (\|\xi\|_\infty\)-based bootstrap uniformly on the same trajectory.
2. Prove a scale-critical estimate for the derivative-transfer commutator and the associated gradient evolution using the special axisymmetric structure, not merely (\nabla\cdot V\).

## 8. Next proof obligation and status

The next target is a same-trajectory estimate for the commutator generated by (g(s)=\xi(s)^2\), with constants controlled by admissible NS quantities and with no unproved cutoff or pressure debt. Any proposed estimate must be checked against the divergence-free shear diagnostic above.

**What is proved here:** the global-time Lorentz Duhamel bound for the zero-drift 5D heat model; its exact (\varepsilon,\nu\) scaling; and the derivative-transfer commutator identity.

**What is not proved:** a corresponding bound for the full drift-coupled axisymmetric NS trajectory, global regularity, or finite-time blowup. No numerical observation or heat-model estimate is promoted to an NS theorem.
## 9. Explicit Gaussian profile (worked exact model)

As a Schwartz-profile benchmark (the proof above uses only the displayed finite norms and therefore extends to Schwartz data), take
[
\Phi_G(x)=e^{-|x|^2/2}.
]
Its 5D heat flow is
[
F_G(s,x)=(1+2s)^{-5/2}
\exp\!\left(-\frac{|x|^2}{2(1+2s)}\right).
]
Writing (A(s)=1+2s\) and (B(s,\tau)=1+4\tau-2s\), use the exact 5D Gaussian heat identity
[
e^{t\Delta_5}e^{-|x|^2/A}
=\left(\frac{A}{A+4t}\right)^{5/2}
e^{-|x|^2/(A+4t)},\qquad A>0,\ t\ge0.
]
Since (F_G(s,x)^2=A(s)^{-5}e^{-|x|^2/A(s)}), applying this identity with
(t=\tau-s\) and commuting (\partial_z\)) through the heat semigroup gives the exact representation
[
H_G(\tau,x)=\int_0^\tau
A(s)^{-5/2}B(s,\tau)^{-5/2}
\partial_z\exp\!\left(-\frac{|x|^2}{B(s,\tau)}\right)ds.
]
For every (\tau>0) and (x_5>0), the integrand is strictly negative, so
(H_G(\tau,x)<0) there; the model response is nonzero and there is no
sign cancellation in the displayed representation.
For (0\le s\le\tau\),
[
B(s,\tau)=1+2\tau+2(\tau-s)\ge1+2\tau.
]
Use the Lorentz norm convention
[
\|g\|_{L^{5,1}}=\int_0^\infty t^{1/5}g^*(t)\,\frac{dt}{t},
]
where (g^*) is the decreasing rearrangement. The Lorentz norm of
(\partial_z e^{-|x|^2/B}\) is invariant under the dilation (x=\sqrt B\,y\). Let
[
C_G=\|\partial_{y_5}e^{-|y|^2}\|_{L^{5,1}}<\infty.
]
Then
[
\begin{aligned}
\|H_G(\tau)\|_{5,1}
&\le C_G(1+2\tau)^{-5/2}
\int_0^\tau(1+2s)^{-5/2}ds\\
&\le\frac{C_G}{3}(1+2\tau)^{-5/2}.
\end{aligned}
]
Consequently,
[
\int_0^\infty\|H_G(\tau)\|_{5,1}d\tau
\le\frac{C_G}{9}.
]
This gives an explicit smooth profile with a global upper-decay bound of order ((1+\tau)^{-5/2}), sharper than the general ((1+\tau)^{-3/2}) upper bound. The displayed sign also shows that the response is nontrivial. This is a reproducible heat-model benchmark, not a full NS trajectory.

For a concrete finite upper bound on (C_G\), first note that for (A=\|g\|_1\) and (M=\|g\|_\infty\),
(g^*(t)\le\min(M,A/t)). Splitting the defining Lorentz integral at (t_0=A/M\) gives
[
\begin{aligned}
\|g\|_{L^{5,1}}
&\le M\int_0^{t_0}t^{-4/5}\,dt
+A\int_{t_0}^\infty t^{-9/5}\,dt\\
&=\left(5+\frac54\right)A^{1/5}M^{4/5}
=\frac{25}{4}\|g\|_1^{1/5}\|g\|_\infty^{4/5}.
\end{aligned}
]
For (g(y)=\partial_{y_5}e^{-|y|^2}=-2y_5e^{-|y|^2}\), Fubini and the one-dimensional Gaussian integral give
[
\|g\|_1
=2\left(\int_{\mathbb R}|s|e^{-s^2}\,ds\right)
\left(\int_{\mathbb R^4}e^{-|y'|^2}\,dy'\right)
=2\pi^2.
]
Maximizing (2|y_5|e^{-|y_5|^2}) gives
[
\|g\|_\infty=\max_{r\ge0}2re^{-r^2}=\sqrt{2/e}.
]
Consequently,
[
C_G\le\frac{25}{4}(2\pi^2)^{1/5}(2/e)^{2/5}.
]
