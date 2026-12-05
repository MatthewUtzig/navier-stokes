# Global DSS \dot H^1 tracking transfers to BKM divergence

**Status:** Conditional lemma; exact arithmetic checker supplied.
**Scope:** A consequence of a nontrivial discretely self-similar profile and the global \dot H^1 tracking estimate. This does not verify the missing profile certificate or establish profile existence.

## 1. Setup

Let \(W(s,y)\) be a smooth, nonzero, divergence-free profile on \(\mathbb R^3\), discretely self-similar with period \(S>0\) and a fixed rotation \(Q\in SO(3)\):
\[
W(s+S,y)=QW(s,Q^{-1}y).
\]
Write \(\Omega=\nabla_y\times W\). The rotation covariance gives
\[
\Omega(s+S,y)=Q\Omega(s,Q^{-1}y),
\]
so for every radius \(R>0\),
\[
F_R(s):=\|\Omega(s)\|_{L^2(B_R)}
\]
is \(S\)-periodic.

Nontriviality and smooth decay imply \(\Omega\not\equiv0\): if \(\nabla\times W=0\), then \(\nabla\cdot W=0\) gives \(\Delta W=0\); a smooth entire harmonic vector field decaying at infinity is zero. Thus some finite \(R\) has
\[
A_R:=\int_{s_0}^{s_0+S}F_R(s)\,ds>0.
\]
The value is independent of \(s_0\) by periodicity. No uniform-in-phase lower bound for \(F_R(s)\) is assumed.

Set \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt\tau\), and
\[
u_*(t,x)=\tau^{-1/2}W(s,y).
\]
Assume a smooth divergence-free solution has the global tracking decomposition
\[
u(t,x)=\tau^{-1/2}(W+E)(s,y),\qquad
\|\nabla_y E(s)\|_2\le C_E e^{-\kappa s}
\]
for all sufficiently large \(s\), with \(C_E<\infty\) and \(\kappa>0\). This is the similarity-variable form of a physical estimate
\(\|\nabla_x(u-u_*)\|_2\le C_E\tau^{\kappa-1/4}\).

## 2. Period-by-period BKM lower bound

**Proposition.** Under the assumptions above, there is \(s_1\) such that every complete similarity period \([s_0+nS,s_0+(n+1)S]\) lying after \(s_1\) satisfies
\[
\int_{t(s_0+nS)}^{t(s_0+(n+1)S)}
\|\omega_u(t)\|_{L^\infty}\,dt
\ge \frac{A_R}{2|B_R|^{1/2}}>0,
\qquad \omega_u=\nabla_x\times u.
\]
Consequently,
\[
\int_{t_1}^{T}\|\omega_u(t)\|_{L^\infty}\,dt=\infty.
\]
More quantitatively, the tail integral grows at least linearly in the number of completed profile periods, hence at least logarithmically in \(1/(T-t)\).

**Proof.** Put \(\Xi=\nabla_y\times E\). Since the rescaled solution and the profile are both divergence-free, \(E\) is divergence-free. The homogeneous Hodge identity on \(\mathbb R^3\),
\[
\|\nabla E(s)\|_2^2
=\|\nabla\times E(s)\|_2^2+\|\nabla\cdot E(s)\|_2^2,
\]
follows from Plancherel and
\(|\xi|^2|a|^2=|\xi\times a|^2+|\xi\cdot a|^2\). Hence
\[
\|\Xi(s)\|_2=\|\nabla E(s)\|_2\le C_Ee^{-\kappa s}.
\]
This replaces the previous coarse \(\sqrt2\) (then \(3/2\)) estimate by the exact divergence-free constant \(1\).
For the rescaled vorticity,
\[
\omega_u(t,x)=\tau^{-1}(\Omega+\Xi)(s,y).
\]
On the physical core ball \(B_{R\sqrt\tau}\), change variables \(x=\sqrt\tau y\):
\[
\|\omega_u(t)\|_{L^2(B_{R\sqrt\tau})}
=\tau^{-1/4}\|\Omega(s)+\Xi(s)\|_{L^2(B_R)}.
\]
Hölder on that ball therefore gives
\[
\|\omega_u(t)\|_\infty
\ge |B_R|^{-1/2}\tau^{-1}
\|\Omega(s)+\Xi(s)\|_{L^2(B_R)}.
\]
Since \(dt=\tau\,ds\), integration over one similarity period yields
\[
\int_{I_n}\|\omega_u(t)\|_\infty dt
\ge |B_R|^{-1/2}
\int_{s_n}^{s_n+S}
\big(F_R(s)-\|\Xi(s)\|_2\big)\,ds
\]
\[
\ge |B_R|^{-1/2}
\left(A_R-C_E S e^{-\kappa s_n}\right),
\qquad s_n=s_0+nS.
\]
For all sufficiently large \(n\), the error term is at most \(A_R/2\). More explicitly, once the tracking estimate is active, it is sufficient that
\[
s_n\ge \kappa^{-1}\log_+\!\left(\frac{2C_E S}{A_R}\right),
\qquad \log_+(z):=\max\{0,\log z\}.
\]
Each such period contributes at least \(A_R/(2|B_R|^{1/2})\). Summing infinitely many disjoint periods proves BKM divergence. \(\square\)

### What this adds

The existing local-\(C^1\) tracking route obtains pointwise vorticity growth from local derivative convergence. This proposition instead uses only:

- global \(\dot H^1\) tracking of the solution to the DSS profile;
- profile recurrence up to a rotation;
- nonzero local vorticity mass on one finite ball.

It does **not** assert \(\|\omega(t)\|_\infty\gtrsim\tau^{-1}\) at every time. It proves a positive BKM contribution on every sufficiently late complete similarity period, which is enough for divergence.

## 3. Conditional \(\dot H^{8/3}\) consequence

Choose a rational window ratio \(\lambda>1\) and define
\[
J_{\lambda,\delta}=[T-\lambda\delta,T-\delta].
\]
Its physical duration is \((\lambda-1)\delta\), while its similarity-time length is \(\log\lambda\). Let \(\underline L_\lambda\) be a certified rational lower bound for \(\log\lambda\), and let \(S_{\max}>0\) be a certified rational upper bound for the DSS period \(S\).

A phase-independent period count is
\[
N_\lambda:=
\max\left\{0,\left\lfloor
\frac{\underline L_\lambda}{S_{\max}}
\right\rfloor-1\right\}.
\]
Indeed, an interval of length \(L\) contains at least
\(\max\{0,\lfloor L/S\rfloor-1\}\) complete cells of any period-\(S\)
lattice, regardless of its phase offset. Since \(L\ge\underline L_\lambda\)
and \(S\le S_{\max}\), \(N_\lambda\) is a rigorous lower bound. No phase
alignment is assumed. Choose \(\lambda\) and the number of series terms so
that \(\underline L_\lambda\ge2S_{\max}\); this guarantees
\(N_\lambda\ge1\).

Let
\[
c_R=\frac{A_R}{2|B_R|^{1/2}},\qquad
B(J_{\lambda,\delta}):=
\int_{J_{\lambda,\delta}}\|\omega_u(t)\|_\infty\,dt.
\]
Every complete similarity period contributes at least \(c_R\), so
\[
B(J_{\lambda,\delta})\ge N_\lambda c_R.
\]

For the Fourier interpolation inequality
\[
\|\omega\|_\infty
\le K_{8/3}\|\omega\|_2^{1/10}
\|u\|_{\dot H^{8/3}}^{9/10},
\]
write \(D_0\) for an upper bound on
\(\int_{J_{\lambda,\delta}}\|\nabla u\|_2^2dt\), and
\(M_{8/3}=\sup_{J_{\lambda,\delta}}\|u(t)\|_{\dot H^{8/3}}\).
Hölder in time gives
\[
B(J_{\lambda,\delta})^{20}
\le K_{8/3}^{20}D_0
\big((\lambda-1)\delta\big)^{19}M_{8/3}^{18}.
\]
Thus, for any certified upper bound \(K_{\rm upper}\ge K_{8/3}\),
\[
M_{8/3}^{18}
\ge
\frac{(N_\lambda c_R)^{20}}
{K_{\rm upper}^{20}D_0((\lambda-1)\delta)^{19}}.
\]
For fixed positive \(N_\lambda,c_R,D_0\) and fixed \(\lambda\), this forces
\[
\sup_{J_{\lambda,\delta}}\|u(t)\|_{\dot H^{8/3}}
\gtrsim_\lambda \delta^{-19/18}.
\]
The energy inequality supplies a global candidate for \(D_0\), namely
\(\|u_0\|_2^2/(2\nu)\).

A rational lower bound for \(\log\lambda\) is obtained from the positive
atanh series
\[
\underline L_\lambda^{(m)}
=
2\sum_{j=0}^{m-1}
\frac{z^{2j+1}}{2j+1},
\qquad z=\frac{\lambda-1}{\lambda+1}.
\]
Every finite partial sum is rational and lies below \(\log\lambda\).
For example, the eight-term lower bound for \(\log4\) exceeds \(1.38\);
together with \(S_{\max}=1/2\), it certifies one complete period for every
phase. These example values are illustrative, not certificate data.

## 4. Exact-arithmetic checker and limitations

`check_dss_h1_tracking_to_bkm.py` checks only rational consequences:
- a rational lower bound for the volume factor \(|B_R|^{1/2}\), using \(\pi<22/7\);
- the per-period BKM lower bound after a supplied tracking-error budget;
- a rational atanh-series lower bound for log lambda and a phase-independent lower bound on complete periods;
- the resulting exact \(M_{8/3}^{18}\) lower bound and its \(\delta^{-19}\) scaling.

The checker does **not** certify \(A_R\), \(S_{\max}\), the profile, or the tracking theorem. Those must come from independently verified analytic or computer-assisted inputs. In particular, the currently unavailable Alpöge–Buckmaster profile certificate remains the main blocker to numerical instantiation.

This is a conditional consequence of the proposed DSS construction, not an independent proof of Navier–Stokes blowup.
