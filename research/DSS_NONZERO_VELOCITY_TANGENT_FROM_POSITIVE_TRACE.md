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
Take the canonical Leray pressure, normalized up to \(c(s)\). The C1 pressure-value estimate gives
\[
|q(s,y)-c(s)|\le C_{q,*}(1+|y|)^{-2},\qquad
C_{q,*}=C_W^2+\tfrac{41}{2}C_WC_\nabla.
\]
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
where one admissible constant is
\[
C_R=8\pi P C_W^3+16\pi P C_WC_{q,*}+16\pi\nu P C_WC_\nabla.
\]
In particular, with \(L=\lim_{R\to\infty}E(R)/R\), the corrected finite-part estimate is
\[
L\ge0,\qquad
|E(R)-LR-4\nu G_\infty|\le C_{\rm FP}/R,
\quad C_{\rm FP}=2\nu C_G+C_R/2.
\]
The spherical trace satisfies
\[
S(R)-L=\frac{E(R)-LR-4\nu(G(R)-G_\infty)-\mathcal R(R)}{R},
\]
so
\[
|S(R)-L|\le C_S/R^2,
\qquad C_S=6\nu C_G+\tfrac32 C_R.
\]

**Crucial correction.** The sign is \(E(R)=LR+4\nu G_\infty+O(R^{-1})\), not \(LR-4\nu G_\infty+O(R^{-1})\). Therefore \(L=0\) does not force \(G_\infty=0\), and nonzero \(W\) does not imply \(L>0\) by this energy identity. The former strict-positivity argument is withdrawn.

The companion note
DSS_ZERO_TRACE_ESS_STRICT_POSITIVITY.md proves qualitatively that
\(L>0\) for every nontrivial smooth profile satisfying the first-order
tail, canonical-pressure, and log-annular time-modulus assumptions stated
above. This is a PDE regularity argument, not a consequence of the
finite-part identity. It does not provide a numerical lower bound \(L_0\). For any independently certified
\(0<L_0\le L\),
\[
R_* = \max\left\{1,\left\lceil\sqrt{2C_S/L_0}\right\rceil\right\}
\]
ensures \(S(R)\ge L_0/2\) for every \(R\ge R_*\). All subsequent
quantitative tangent and finite-Lorentz bounds remain conditional on
such a certified \(L_0\). The numerical certificate and the paper's
weak-to-smooth upgrade remain separate proof obligations.

## 2. Strict positivity via local endpoint regularity

The finite-part identity is
\[
E(R)=LR+4\nu G_\infty+O(R^{-1}),
\]
and by itself gives only \(L\ge0\). If \(L=0\), it gives
\(E(R)=4\nu G_\infty+O(R^{-1})\), which is compatible with
\(G_\infty>0\). Nonnegativity of \(E(R)\) therefore does **not** force
\(G_\infty=0\); the former finite-part strict-positivity inference is
withdrawn.

Strict positivity follows instead from the independent local-ESS
argument in DSS_ZERO_TRACE_ESS_STRICT_POSITIVITY.md:

1. If \(L=0\), the trace law gives
   \(\|R W(s,R\theta)\|_{L^2_{s,\theta}}^2=O(R^{-2})\).
2. The first-order tail gives angular Lipschitz control, while the
   existing log-annular \(H^{-1}\)-to-\(L^\infty\) time-modulus lemma
   gives \(1/5\)-Hölder control in phase. A time window of width
   \(A_R^5\) and an angular disk of area \(A_R^2\) around a maximum
   have combined measure \(O(A_R^7)\); the \(L^2\) trace bound then
   gives \(A_R=O(R^{-2/9})\), hence \(W=O(R^{-11/9})\) and
   \(W\in L^\infty_sL^3_y\).
3. The canonical pressure has the corresponding \(O(R^{-20/9})\)
   tail, which lies in \(L^{3/2}\). The reconstructed physical
   solution has local finite energy,
   \(u\in L^\infty_tL^3_x\), and \(p\in L^{3/2}_{\rm loc}\).
   Extending it by zero across \(T\) gives a distributional local
   finite-energy solution to which the local endpoint theorem of
   Escauriaza--Seregin--Šverák applies.
4. The theorem gives Hölder regularity near \((T,0)\), whereas
   nontriviality and DSS recurrence produce two points \(x_{1,n},x_{2,n}\to0\)
   at the same times \(t_n\) for which
   \[
   |u(t_n,x_{1,n})-u(t_n,x_{2,n})|
   =\delta\,\tau_n^{-1/2}\to\infty,
   \qquad |x_{1,n}-x_{2,n}|=O(\tau_n^{1/2}).
   \]
   This contradicts every positive Hölder exponent.

Thus \(L>0\) for the stated smooth profile class. This argument does
not validate the interval-arithmetic certificate or the weak-to-smooth
upgrade needed to obtain that class from the certificate.

For any independently certified \(0<L_0\le L\), the trace estimate
\[
|S(R)-L|\le C_S R^{-2}
\]
gives
\[
S(R)\ge L_0/2
\quad\text{for}\quad
R\ge R_*:=\max\left(1,\left\lceil\sqrt{2C_S/L_0}\right\rceil\right).
\]
The important point is that this is an every-sphere lower bound, not
merely a lower bound on one radius selected from each dyadic shell.

## 3. Uniform compactness of logarithmic blow-downs

Set
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta).
\]
The first-order tail (1) implies the uniform annular spatial bounds
\[
|Z|+|\partial_\rho Z|+|\nabla_{\mathbb S^2}Z|\le M
\tag{16}
\]
on every sufficiently far-out unit log-radial slab.

The canonical pressure belongs to the Riesz representation. Since (1) and smoothness on compact sets imply \(\sup_{s\in[0,P]}\|W(s)\|_4<\infty\), the canonical-pressure \(H^{-1}\) estimate gives, on \(D_a=(a-1,a+1)\times\mathbb S^2\),
\[
\|e^\rho\nabla q(s,e^\rho\theta)\|_{H^{-1}(D_a)}
\le C e^{-3a/2}\sup_s\|W(s)\|_4^2.
\tag{17}
\]
The log-radial profile equation is
\[
\partial_s Z+\frac12\partial_\rho Z
-\nu e^{-2\rho}(\partial_\rho^2Z-\partial_\rho Z+\Delta_{\mathbb S^2}Z)
+e^{-2\rho}\mathcal N(Z,DZ)
+e^\rho\nabla q=0,
\tag{18}
\]
where
\[
\mathcal N(Z,DZ)
=(Z\cdot\theta)(\partial_\rho Z-Z)
 +Z\cdot\nabla_{\mathbb S^2}Z.
\]
The diffusion term is uniformly \(H^{-1}\)-bounded by (16), the quadratic term is uniformly \(L^2\)-bounded, and (17) controls the pressure. Hence
\[
\sup_{a\ge a_0,\ s\in[0,P]}
\|\partial_s Z(s)\|_{H^{-1}(D_a)}\le C.
\tag{19}
\]
Integrating in \(s\), interpolating \(H^{-1}\) with the uniform \(H^1\) bound from (16), and using the three-dimensional Lipschitz-to-sup interpolation yields
\[
\|Z(s)-Z(s')\|_{L^\infty(D_a)}
\le C|s-s'|^{1/5},
\tag{20}
\]
uniformly in the log-annulus location \(a\). This is the existing log-annular \(H^{-1}\)-to-\(L^\infty\) time-modulus lemma.

For any \(\tau_n\to\infty\), the functions
\[
A_n(s,\sigma,\theta)=Z(s,\tau_n+\sigma,\theta)
\]
are therefore uniformly bounded and equicontinuous in all variables on each compact cylinder \([0,P]\times J\times\mathbb S^2\): (16) controls \((\sigma,\theta)\), and (20) controls \(s\). Arzelà–Ascoli and a diagonal extraction over compact \(J\)'s give a locally uniform subsequential limit \(A_\infty\).

## 4. The trace lower bound passes to the tangent

For \(R=e^{\tau_n+\sigma}\),
\[
\int_0^P\int_{\mathbb S^2}|A_n(s,\sigma,\theta)|^2
\,d\theta\,ds
=S(e^{\tau_n+\sigma}).
\tag{21}
\]
For every compact \(J\) and all sufficiently large \(n\), (15) gives
\[
\int_0^P\int_J\int_{\mathbb S^2}|A_n|^2
\ge \frac{L_0}{2}|J|.
\]
Local uniform convergence passes this lower bound to \(A_\infty\), proving (3) with \(L_0\) in place of \(L\). Hölder on the finite cylinder, whose measure is \(4\pi P|J|\), gives
\[
\int |A_\infty|^3
\ge (4\pi P|J|)^{-1/2}
      \left(\frac{L_0|J|}{2}\right)^{3/2}
=|J|\frac{L_0^{3/2}}{4\sqrt{2\pi P}},
\]
which proves (4). In particular \(A_\infty\not\equiv0\). This is the missing compactness step: a positive spherical trace cannot disappear into a zero weak-* tangent because the profile equation supplies uniform phase equicontinuity.

## 5. Transport, twisted periodicity and Lorentz obstruction

The uniform limit is also a local weak-* velocity blow-down limit. The vorticity blow-down equation and the velocity-tangent Liouville lemma apply under the same first-order tail (1), and give the transport law in (5). Exact relative periodicity passes to the limit:
\[
A_\infty(s+P,\sigma,\theta)
=Q A_\infty(s,\sigma,Q^{-1}\theta).
\]
Solving the transport equation along characteristics gives \(A_\infty=G_*(\sigma-s/2,\theta)\), and combining it with the last identity gives (6).

The tangent is nonzero by (3), so the existing finite-Lorentz obstruction applies to this very subsequence. In particular, if \(C_W\) is a global critical-tail envelope and \(J\) has length \(\ell\), the profile bad-phase set has the lower bound
\[
|I_*|\ge
\frac{1}{32\pi C_W^3\ell}
\int_0^P\int_J\int_{\mathbb S^2}|A_\infty|^3
\ge \frac{L_0^{3/2}}{128\pi C_W^3\sqrt{2\pi P}}.
\tag{22}
\]
The existing physical-transfer argument using (8) yields a common recurrent bad-phase set and unbounded physical \(L^{3,q}\) norms for every finite \(q\). Its conservative phase-measure bound is half the profile bound in (22).

## 6. Exact-rational certificate propagation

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
K_- \le \frac{L^{3/2}}{4\sqrt{2\pi P}}
\]
using \(\pi<22/7\) and outward dyadic square-root bounds. It then propagates \(K_-\) to profile and physical bad-phase measure lower bounds.

The checker validates only exact rational arithmetic and constant propagation. It does **not** validate \(L_0\), profile tails, the canonical-pressure estimate, the PDE, the Arzelà–Ascoli argument, the vorticity Liouville lemma, the certificate, or the profile-to-solution tracking estimate. The numerical inputs must be independently certified.

## 7. Consequence for the unforced blow-up programme

This closes a previously separate logical gap in the conditional chain:
\[
\text{nonzero profile}
\Longrightarrow L>0
\Longrightarrow S(R)\ge L/2
\Longrightarrow \text{locally uniform nonzero tangent}
\Longrightarrow \text{transported DSS tangent}
\Longrightarrow \text{finite-Lorentz obstruction}.
\]
No leading angular asymptotic \(W=r^{-1}A(\theta)+o(r^{-1})\) is assumed. No second-derivative or pointwise pressure-gradient tail is needed for this chain; the canonical C1 pressure-value lemma and log-annular \(H^{-1}\) time regularity suffice.

The result is conditional on the smooth DSS profile and its first-order critical tail bounds. It does not establish those bounds for the Alpöge–Buckmaster profile, recover the missing numerical certificate, or prove finite-time blow-up. The next proof obligations are to verify the first-order tails for the exact profile theorem, validate \(L_0\) and the pressure constant from released numerical data, and independently reproduce the L6 tracking estimate.

