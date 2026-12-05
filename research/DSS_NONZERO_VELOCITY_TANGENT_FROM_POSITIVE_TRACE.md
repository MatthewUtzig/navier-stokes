# Nonzero velocity tangent from an independently positive radial trace

This is a **conditional** tangent and endpoint-obstruction theorem. It starts from a smooth discretely self-similar backward profile and an independently certified positive radial trace limit. The corrected finite-part energy identity proves only nonnegativity of that limit; it does not prove strict positivity for every nonzero profile. Accordingly, no unconditional positive-trace claim is made here.

## 1. Corrected radial energy identity and positive-trace hypothesis

Let \(W\) be a smooth divergence-free solution of the backward profile equation
\[
\partial_s W+\tfrac12W+\tfrac12(y\cdot\nabla)W+(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
with period \(P\) up to an orthogonal map \(Q\):
\(W(s+P,y)=QW(s,Q^{-1}y)\). Assume the uniform first-order tails
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2}.
\]
Take the canonical Leray pressure, normalized up to \(c(s)\).
[The C1 pressure-value estimate](DSS_PRESSURE_VALUE_DECAY_FROM_C1_PROFILE.md)
gives a finite uniform constant \(C_{q,*}\) with
\[
|q(s,y)-c(s)|\le C_{q,*}(1+|y|)^{-2}.
\]
The quantitative bounds below use an independently certified value of that
constant.

For \(R\ge1\), set
\[
E(R)=\int_0^P\int_{B_R}|W|^2,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2,\quad
S(R)=E'(R),\quad G_\infty=\lim_{R\to\infty}G(R).
\]
The first-derivative tail gives
\[
0\le G_\infty-G(R)\le C_G/R,\qquad C_G=4\pi P C_\nabla^2.
\]
The pressure, convective, and viscous boundary fluxes give the exact period-integrated identity
\[
E(R)=R S(R)+4\nu G(R)+\mathcal R(R),\qquad
|\mathcal R(R)|\le C_R/R,
\]
where the boundary terms have coefficients \(2,4,-4\nu\) for convection, pressure, and diffusion. The sphere area \(4\pi R^2\) gives
\[
C_R=8\pi P C_W^3+16\pi P C_WC_{q,*}+16\pi\nu P C_WC_\nabla.
\]
In particular, with \(L=\lim_{R\to\infty}E(R)/R\), the corrected finite-part estimate is
\[
L\ge0,\qquad
|E(R)-LR-4\nu G_\infty|\le C_{\rm FP}/R,
\quad C_{\rm FP}=2\nu C_G+C_R/2.
\]
Indeed, \((E(R)/R)'=-(4\nu G(R)+\mathcal R(R))/R^2\).
Integrate from \(R\) to infinity and bound the tail terms by
\(\int_R^\infty r^{-3}\,dr=1/(2R^2)\).
The spherical trace satisfies
\[
S(R)-L=\frac{E(R)-LR-4\nu(G(R)-G_\infty)-\mathcal R(R)}{R},
\]
so
\[
|S(R)-L|\le C_S/R^2,
\qquad C_S=6\nu C_G+\tfrac32 C_R.
\]

The [corrected finite-part law](CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md)
allows \(E(R)\to 4\nu G_\infty\) when \(L=0\). It yields \(L\ge0\).
For the tangent theorem assume an independent bound \(L\ge L_0>0\).
The [zero-trace exclusion theorem](DSS_ZERO_TRACE_EXCLUSION_FROM_SHELL_AVERAGE_AND_TIME_REGULARITY.md)
gives qualitative strict positivity when its shell-average, annular time
regularity, canonical pressure, and physical \(L^3\) continuation hypotheses
hold. A quantitative application needs a certified \(L_0\).

Define
\[
R_*=\max\left\{1,\left\lceil\sqrt{2C_S/L_0}\right\rceil\right\}.
\]
The trace estimate gives \(S(R)\ge L_0/2\) for every \(R\ge R_*\).

## 2. Uniform compactness of logarithmic blow-downs

Set
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta).
\]
The first-order tail implies the uniform annular spatial bounds
\[
|Z|+|\partial_\rho Z|+|\nabla_{\mathbb S^2}Z|\le M
\]
on every sufficiently far-out log-radial slab of fixed length.

The canonical pressure belongs to the Riesz representation. Since the first-order tail and smoothness on compact sets imply \(\sup_{s\in[0,P]}\|W(s)\|_4<\infty\), the canonical-pressure \(H^{-1}\) estimate gives, on \(D_a=(a-1,a+1)\times\mathbb S^2\),
\[
\|e^\rho\nabla q(s,e^\rho\theta)\|_{H^{-1}(D_a)}
\le C e^{-3a/2}\sup_s\|W(s)\|_4^2.
\]
The log-radial profile equation is
\[
\partial_s Z+\frac12\partial_\rho Z
-\nu e^{-2\rho}(\partial_\rho^2Z-\partial_\rho Z+\Delta_{\mathbb S^2}Z)
+e^{-2\rho}\mathcal N(Z,DZ)
+e^\rho\nabla q=0,
\]
where
\[
\mathcal N(Z,DZ)
=(Z\cdot\theta)(\partial_\rho Z-Z)
 +Z\cdot\nabla_{\mathbb S^2}Z.
\]
The diffusion term is uniformly \(H^{-1}\)-bounded by the spatial bounds, the quadratic term is uniformly \(L^2\)-bounded, and the displayed pressure estimate controls the pressure. Hence
\[
\sup_{a\ge a_0,\ s\in[0,P]}
\|\partial_s Z(s)\|_{H^{-1}(D_a)}\le C.
\]
Integrating in \(s\), interpolating \(H^{-1}\) with the uniform spatial \(H^1\) bound, and using the three-dimensional Lipschitz-to-sup interpolation yields
\[
\|Z(s)-Z(s')\|_{L^\infty((a-\frac12,a+\frac12)\times\mathbb S^2)}
\le C|s-s'|^{1/5},
\]
uniformly in the log-annulus location \(a\). [The annular time-regularity lemma](DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md)
justifies this interpolation on nested slabs. One may cover each compact
cylinder by finitely many such interior slabs.

For any \(\tau_n\to\infty\), the functions
\[
A_n(s,\sigma,\theta)=Z(s,\tau_n+\sigma,\theta)
\]
are therefore uniformly bounded and equicontinuous on each compact cylinder
\([0,P]\times J\times\mathbb S^2\). The spatial Lipschitz bound controls
\((\sigma,\theta)\) and the time modulus controls \(s\). Arzelà–Ascoli and a
diagonal extraction over compact intervals \(J\) give a locally uniform
subsequential limit \(A_\infty\).

## 3. The trace lower bound passes to the tangent

For \(R=e^{\tau_n+\sigma}\),
\[
\int_0^P\int_{\mathbb S^2}|A_n(s,\sigma,\theta)|^2
\,d\theta\,ds
=S(e^{\tau_n+\sigma}).
\]
For every compact \(J\) and all sufficiently large \(n\), the every-sphere trace lower bound gives
\[
\int_0^P\int_J\int_{\mathbb S^2}|A_n|^2
\ge \frac{L_0}{2}|J|.
\]
Local uniform convergence gives the same lower bound for \(A_\infty\). Hölder on the finite cylinder, whose measure is \(4\pi P|J|\), gives
\[
\int |A_\infty|^3
\ge (4\pi P|J|)^{-1/2}
      \left(\frac{L_0|J|}{2}\right)^{3/2}
=|J|\frac{L_0^{3/2}}{4\sqrt{2\pi P}},
\]
In particular, \(A_\infty\not\equiv0\).

## 4. Transport, twisted periodicity and Lorentz obstruction

Translate the log-radial equation by \(\tau_n\) in \(\rho\). On any fixed
compact cylinder the diffusion term tends to zero in \(H^{-1}\), using
the spatial first-derivative bound and the factor \(e^{-2(\tau_n+\sigma)}\).
The nonlinearity tends to zero in \(L^2\) with the same factor. The pressure
bound on each translated slab decays as \(e^{-3\tau_n/2}\). Local uniform
convergence therefore gives
\[
\partial_s A_\infty+\tfrac12\partial_\sigma A_\infty=0
\]
in distributions. The period relation extends convergence to bounded
similarity-time intervals. By the characteristic equation,
\[
A_\infty(s,\sigma,\theta)=B(\sigma-s/2,\theta),
\qquad
B(\xi+P/2,\theta)=Q^{-1}B(\xi,Q\theta).
\]
The second identity follows from
\(A_\infty(s+P,\sigma,\theta)=Q A_\infty(s,\sigma,Q^{-1}\theta)\).

Apply the [profile finite-Lorentz obstruction](DSS_FINITE_LORENTZ_OBSTRUCTION_FROM_VELOCITY_TANGENT.md)
to this tangent with \(I=[0,P]\) and a log-band \(J\) of length \(0<\ell<P/2\).
Its phase set is common to every \(0<q<\infty\). With \(C_W\) the uniform
tail envelope, the cubic mass estimate gives
\[
|I_*|\ge
\frac{1}{32\pi C_W^3\ell}
\int_0^P\int_J\int_{\mathbb S^2}|A_\infty|^3
\ge \frac{L_0^{3/2}}{128\pi C_W^3\sqrt{2\pi P}}.
\]

For a physical solution whose similarity velocity \(U\) additionally satisfies
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}\le C_e e^{-\kappa s}
\quad(s\ge s_0,\ C_e,\kappa>0),
\]
the [physical transfer theorem](DSS_PROFILE_TO_PHYSICAL_FINITE_LORENTZ_GROWTH.md)
gives an unbounded physical \(L^{3,q}\) norm along recurrent sequences on
a common phase set for \(1\le q<\infty\). Its lower bound on the phase
measure is half the displayed profile bound.

## 5. Exact-rational certificate propagation

The accompanying checker accepts independently established rational upper/lower bounds:
- \(L_0>0\), a lower bound for \(L\);
- \(P_+\), an upper bound for \(P\);
- \(\nu_+\), \(C_G^+\), \(C_{\mathcal R}^+\), and \(C_W^+\).

It computes
\[
C_S^+=6\nu_+C_G^++\frac32C_{\mathcal R}^+,
\qquad
R_*=\max\left(1,\left\lceil\sqrt{2C_S^+/L_0}\right\rceil\right),
\]
and a conservative lower bound
\[
K_- \le \frac{L_0^{3/2}}{4\sqrt{2\pi P}}
\]
using \(\pi<22/7\) and outward dyadic square-root bounds. It then propagates \(K_-\) to profile and physical bad-phase measure lower bounds.

The checker validates exact-rational constant propagation. The caller supplies
the certified inputs and independently justifies the analytic hypotheses.

## 6. Scope

The tangent theorem assumes a smooth DSS profile with uniform first-order
critical tails, canonical pressure and an independently established positive
radial trace. The physical consequence additionally assumes the \(L^6\)
tracking estimate. A concrete application to the Alpöge–Buckmaster profile
still requires the profile and certificate, the quantitative trace and tail
bounds, and the separate tracking estimate.
