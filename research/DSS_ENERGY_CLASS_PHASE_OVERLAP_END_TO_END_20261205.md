# End-to-end DSS critical-L3 blow-up gate from energy-class phase overlap

**Date:** 2026-12-05
**Status:** conditional composite theorem; no profile or physical solution is constructed.
**Parents:** `DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md`, `DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md`, `DSS_L3_PARAMETERIZED_PHASE_TRADEOFF.md`, and `DSS_L3_ENERGY_CLASS_MEASURE_OVERLAP.md`.

## 1. Purpose

This note combines four existing steps into one theorem:
1. a nonzero strong relative-DSS profile has positive critical kinetic-tail coefficient \(L>0\);
2. the radial trace estimate gives a period-averaged logarithmic \(L^3\) tail;
3. a pointwise \(r^{-1}\) upper envelope turns that average into a high-\(L^3\) phase set of uniformly positive measure;
4. local energy-class tracking makes the physical perturbation small in \(L^3\) in measure on each late similarity period.

The result closes the profile-tail-to-physical-essential-supremum implication under explicit hypotheses. It does not supply the profile, its certificate, or the stable perturbation.

## 2. Profile assumptions and positive logarithmic tail

Let \(P>0\), \(R_*\ge1\), and let \(W(s,y)\) be smooth and relative-periodic:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\tag{1}
\]
Assume the strong profile/pressure/radial-energy hypotheses in `DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md`. In particular, assume the corrected finite-part identity and the pointwise tails needed for the zero-trace global-energy argument.

If \(W\not\equiv0\), Section 8 of that note proves \(L>0\): the \(L=0\) branch gives a bounded \(L^3\) exact reconstruction and hence regular continuation, while a nonzero relative-DSS profile has pointwise amplitude growing like \(e^{(s_0+nP)/2}\) along a sequence approaching its terminal point.

The quantitative spherical-trace theorem then supplies constants \(K>0\) and \(R_*\ge1\) such that, for every \(R\ge R_*\),
\[
\boxed{
\int_0^P\int_{A_R}|W(s,y)|^3\,dy\,ds
\ge K\log(R/R_*),
}
\tag{2}
\]
where \(A_R=\{y:R_*<|y|<R\}\). For the trace normalization in the companion note, \(K=K_{P,L}\) with \(K_{P,L}^2=L^3/(32\pi P)\).

Also assume the uniform pointwise upper envelope
\[
|W(s,y)|\le C_W(1+|y|)^{-1}
\qquad\text{for all }s,y,
\tag{3}
\]
with \(C_W>0\). This gives, for every \(R\ge R_*\),
\[
\begin{aligned}
m_R(s)&:=\int_{A_R}|W(s,y)|^3\,dy\\
&\le4\pi C_W^3\int_{R_*}^{R}\frac{r^2}{(1+r)^3}\,dr\\
&\le C_U\log(R/R_*),\qquad C_U:=4\pi C_W^3.
\end{aligned}
\tag{4}
\]
The last inequality uses \(r^2/(1+r)^3\le1/r\). The same bound holds in every shifted period by orthogonal relative periodicity.

## 3. Uniform positive-measure high-profile phases

For \(R>R_*\), define
\[
E_R=\left\{s\in[0,P):
m_R(s)>\frac{K}{2P}\log(R/R_*)\right\}.
\tag{5}
\]
Splitting the period integral over \(E_R\) and its complement, and using (2) and (4), gives
\[
K\log(R/R_*)
\le \frac K2\log(R/R_*)+C_U|E_R|\log(R/R_*).
\]
Therefore
\[
\boxed{
|E_R|\ge\delta_*:=\frac{K}{2C_U}
=\frac{K}{8\pi C_W^3}>0,
}
\tag{6}
\]
independently of \(R\). On this phase set,
\[
\boxed{
\|W(s)\|_{L^3(A_R)}
>\left(\frac{K}{2P}\log(R/R_*)\right)^{1/3}.
}
\tag{7}
\]
The threshold fraction \(1/2\) is the balanced choice in the parameterized phase-set estimate. It gives a phase-measure bound independent of the target amplitude.

For a target \(M>0\), choose
\[
\boxed{
R_M=R_*\exp\left(1+\frac{16P}{K}M^3\right).
}
\tag{8}
\]
Then (7) gives \(\|W(s)\|_{L^3(A_{R_M})}>2M\) for every \(s\in E_{R_M}\). By (1), the same high-profile set recurs as \(E_{R_M}+nP\), with measure at least \(\delta_*\) in every period.

## 4. Local energy-class tracking and phase overlap

Let \(U\) be the rescaled physical velocity and \(v=U-W\). For each fixed \(R\ge R_*\), set \(I_n=[nP,(n+1)P]\) and assume
\[
A_n(R):=\int_{I_n}\|v(s)\|_{L^2(B_{2R})}^2\,ds\longrightarrow0,
\tag{9}
\]
\[
B_n(R):=\int_{I_n}\|v(s)\|_{H^1(B_{2R})}^2\,ds
\le B_R<\infty.
\tag{10}
\]
No cubic uniform-integrability or \(L^3_sL^3_x\) error convergence is assumed.

For \(R\ge1\), rescale the standard extension operator on \(B_2\) to \(B_{2R}\). Its gradient estimate is
\[
\|\nabla \widetilde f\|_{L^2(\mathbb R^3)}
\le C\left(\|\nabla f\|_{L^2(B_{2R})}
+R^{-1}\|f\|_{L^2(B_{2R})}\right).
\]
The whole-space Sobolev inequality and \(R^{-1}\le1\) therefore give the scale-uniform local estimate
\[
\|f\|_{L^6(B_R)}
\le C_{\rm loc}\|f\|_{H^1(B_{2R})},
\tag{11}
\]
with \(C_{\rm loc}\) independent of \(R\ge1\). Interpolation yields
\[
\|v(s)\|_{L^3(B_R)}^2
\le C_{\rm loc}
\|v(s)\|_{L^2(B_{2R})}
\|v(s)\|_{H^1(B_{2R})}.
\tag{12}
\]
Consequently, for every \(\eta>0\),
\[
\boxed{
\left|\left\{s\in I_n:
\|v(s)\|_{L^3(B_R)}\ge\eta\right\}\right|
\le C_{\rm loc}\eta^{-2}\sqrt{A_n(R)B_n(R)}
\longrightarrow0.
}
\tag{13}
\]
This is convergence in measure on each fixed ball and each late period.

## 5. Main conditional theorem

**Theorem.** Assume (1)–(3), the logarithmic trace estimate (2), local energy-class tracking (9)–(10) for every fixed radius, and the exact similarity relation
\[
u(t,x)=(T-t)^{-1/2}
U\left(-\log(T-t),\frac{x-x_0}{\sqrt{T-t}}\right).
\tag{14}
\]
Assume also that \(u\) is a suitable weak solution with finite-energy initial data and is smooth for every \(t<T\).

Then
\[
\boxed{
\operatorname*{ess\,sup}_{t\in(T-\varepsilon,T)}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty
\quad\text{for every }\varepsilon>0.
}
\tag{15}
\]
In particular, \(u\) has no regular continuation through \(T\).

**Proof.** Fix \(M>0\), and choose the already-fixed radius \(R_M\) from (8). The high-profile set \(E_{R_M}+nP\) has measure at least \(\delta_*\) in each period. Apply (13) with \(R=R_M\) and \(\eta=M/2\). By (9)–(10), for all sufficiently large \(n\), the bad-time set has measure at most \(\delta_*/2\). Hence the good overlap has measure at least \(\delta_*/2\):
\[
\left|\left\{s\in E_{R_M}+nP:
\|U(s)-W(s)\|_{L^3(B_{R_M})}<M/2\right\}\right|
\ge\delta_*/2.
\tag{16}
\]
On this set, (7)–(8) and the triangle inequality give
\[
\|U(s)\|_{L^3(A_{R_M})}
\ge\|W(s)\|_{L^3(A_{R_M})}
-\|U(s)-W(s)\|_{L^3(B_{R_M})}
>\frac{3M}{2}.
\tag{17}
\]
On each finite interval \(I_n\), the map \(t(s)=T-e^{-s}\) is bi-Lipschitz because \(dt/ds=e^{-s}\) is bounded above and below by positive constants. Thus a positive-measure overlap in similarity time maps to a positive-measure physical-time set. Critical \(L^3\) scaling gives
\[
\|u(t)\|_{L^3(B_{R_M\sqrt{T-t}}(x_0))}
=\|U(-\log(T-t))\|_{L^3(B_{R_M})}.
\tag{18}
\]
Thus the physical \(L^3\) norm exceeds \(M\) on a positive-measure time set in every sufficiently late similarity period. Those periods accumulate at \(T\), so (15) follows. The Escauriaza–Seregin–Šverák endpoint criterion for suitable weak solutions then rules out regular continuation. \(\square\)

## 6. A direct corollary from global \(\dot H^1\) tracking

The local assumptions (9)–(10) follow from the stronger estimate
\[
\|\nabla(U(s)-W(s))\|_2\le C e^{-\lambda s},
\qquad \lambda>0.
\tag{19}
\]
Indeed, Sobolev gives \(\|v(s)\|_6\le C_SC e^{-\lambda s}\). On each fixed \(B_{2R}\), Hölder gives
\[
\|v(s)\|_{L^2(B_{2R})}
\le |B_{2R}|^{1/3}C_SC e^{-\lambda s},
\]
while the local gradient is bounded by the global gradient. Hence both local \(L^2\) and \(H^1\) period moments decay like \(O_R(e^{-2\lambda nP})\). The main theorem therefore applies to the claimed global homogeneous-\(H^1\) stable-manifold tracking estimate, if that estimate is proved for the actual solution.

## 7. Explicit rational evidence gate

If certified one-sided bounds \(K\ge K_{\rm lo}>0\), \(C_W\le C_{W,\rm hi}\), and \(\pi<\pi_{\rm hi}=22/7\) are available, then
\[
\delta_*\ge
\delta_{\rm lo}:=
\frac{K_{\rm lo}}{8\pi_{\rm hi}C_{W,\rm hi}^3}.
\tag{20}
\]
The logarithmic radius exponent can be chosen as
\[
\log(R_M/R_*)=
1+\frac{16PM^3}{K_{\rm lo}}.
\tag{21}
\]
For the local-energy overlap, a sufficient exact-rational check for the bad set to be at most \(\delta_{\rm lo}/2\) is
\[
\boxed{
64 C_{\rm loc}^2 A_n(R_M)B_n(R_M)
\le\delta_{\rm lo}^2M^4.
}
\tag{22}
\]
The companion checker validates (20)–(22) with exact fractions. It does not certify the profile tail, \(C_W\), \(K\), local Sobolev hypotheses, or the PDE tracking moments.

Run:
```sh
python3 research/check_dss_energy_class_phase_overlap.py
```

## 8. What this closes and what remains

This composite theorem removes two avoidable proof burdens:
- it needs a period-averaged logarithmic profile tail, not a uniform-in-phase lower bound;
- it needs local \(L^2_sH^1_x\) tracking and convergence in measure, not convergence of the cubic \(L^3_sL^3_x\) error or a cubic uniform-integrability assumption.

Under the strong profile hypotheses, strict positivity \(L>0\) for a nonzero profile follows from the zero-trace global-energy theorem. The actual remaining obligations are:
1. construct and independently certify a nonzero profile satisfying the strong velocity, derivative, pressure, and radial-energy hypotheses;
2. verify the numerical certificate and its paper/Lean correspondence;
3. prove the actual stable-manifold solution has the local tracking moments (9)–(10), or the stronger global \(\dot H^1\) estimate (19);
4. establish smooth finite-energy initial data and suitable-weak-solution membership for the reconstructed physical solution.

This is a complete conditional blow-up implication, not an unconditional blow-up proof and not a Clay-problem solution.


## 9. Quantitative limsup blow-up rate from the period-averaged tail

The global homogeneous-\(H^1\) tracking estimate (19) gives more than the qualitative conclusion in Section 5. It also yields a parameter-optimized limsup lower bound using only the period-averaged tail (2), not a uniform-in-phase profile lower bound.

Fix parameters \(\theta,\alpha\in(0,1)\). Define
\[
E_R^\theta=
\left\{s\in[0,P):
m_R(s)>\frac{\theta K}{P}\log(R/R_*)\right\}.
\tag{23}
\]
The same splitting argument as in Section 3 gives
\[
|E_R^\theta|\ge
\delta_\theta:=\frac{(1-\theta)K}{C_U}>0,
\tag{24}
\]
independently of \(R\). On this set,
\[
\|W(s)\|_{L^3(A_R)}^3>
\frac{\theta K}{P}\log(R/R_*).
\tag{25}
\]

For target amplitude \(M>0\), choose
\[
\ell_M=1+\frac{P M^3}{\theta K(1-\alpha)^3},
\qquad R_M=R_*e^{\ell_M}.
\tag{26}
\]
Then on \(E_{R_M}^\theta\),
\[
\|W(s)\|_{L^3(A_{R_M})}>
\frac{M}{1-\alpha}.
\tag{27}
\]
By the global \(\dot H^1\) tracking estimate and finite-ball Hölder,
\[
\|U(s)-W(s)\|_{L^3(B_R)}
\le A_{\rm ball}R^{1/2}e^{-\lambda s},
\qquad
A_{\rm ball}=C_SC_1(4\pi/3)^{1/6}.
\tag{28}
\]
Consequently the error is at most \(\alpha M\) whenever
\[
s\ge S_M:=
\frac1\lambda
\max\left\{0,\frac12\log R_M+
\log\left(\frac{A_{\rm ball}}{\alpha M}\right)\right\}.
\tag{29}
\]

Let \(n_M=\lceil S_M/P\rceil\). The phase set \(E_{R_M}^\theta+n_MP\) has measure at least \(\delta_\theta\) in \(I_{n_M}\), and every point in that period satisfies \(s\ge S_M\). On this positive-measure set, (27)–(29) imply
\[
\|U(s)\|_{L^3(A_{R_M})}>
\frac{M}{1-\alpha}-\alpha M>M.
\tag{30}
\]
Every such \(s\) also satisfies
\[
S_M\le s\le S_M+2P.
\tag{31}
\]
For fixed \(\theta,\alpha\),
\[
S_M=
\frac{P}{2\lambda\theta K(1-\alpha)^3}M^3
+O(\log M).
\tag{32}
\]
On the positive-measure high set, critical \(L^3\) scaling therefore gives
\[
\frac{\|u(t)\|_{L^3(\mathbb R^3)}^3}
{\log(1/(T-t))}
>
\frac{M^3}{S_M+2P},
\qquad t=T-e^{-s}.
\tag{33}
\]
The similarity-to-physical-time map is bi-Lipschitz on each finite period, so this lower bound holds on a positive-measure physical-time set in every sufficiently late terminal interval. Consequently,
\[
\operatorname*{ess\,limsup}_{t\uparrow T}
\frac{\|u(t)\|_{L^3(\mathbb R^3)}^3}
{\log(1/(T-t))}
\ge
\frac{2\lambda\theta K(1-\alpha)^3}{P}.
\tag{34}
\]
This holds for every fixed \(\theta,\alpha\in(0,1)\). Taking the supremum over these fixed parameters yields
\[
\boxed{
\operatorname*{ess\,limsup}_{t\uparrow T}
\frac{\|u(t)\|_{L^3(\mathbb R^3)}^3}
{\log(1/(T-t))}
\ge \frac{2\lambda K}{P}.
}
\tag{35}
\]
If \(K=K_{P,L}\) and \(K_{P,L}^2=L^3/(32\pi P)\), the right-hand side is
\[
\frac{\lambda L^{3/2}}{\sqrt{8\pi}\,P^{3/2}}.
\tag{35}
\]

The phase measure \(\delta_\theta\) tends to zero as \(\theta\uparrow1\), but it is strictly positive for every fixed \(\theta<1\). The order of limits is essential: first take \(M\to\infty\) with \(\theta,\alpha\) fixed, then take \(\theta\uparrow1\), \(\alpha\downarrow0\). No uniform-in-phase lower tail is used.

Here essential limsup means \(\lim_{\varepsilon\downarrow0}\operatorname*{ess\,sup}_{t\in(T-\varepsilon,T)}\). This is an essential limsup lower bound, not a pointwise-in-time lower bound for all times. It requires the stronger global exponential \(\dot H^1\) tracking (19); the weaker local energy-class assumptions (9)–(10) still give the qualitative essential-supremum blow-up in Section 5.

Exact-rational algebra regression:
```sh
python3 research/check_dss_period_averaged_l3_limsup_rate.py
```
The checker validates the radius exponent, phase-measure coefficient, and asymptotic constant. It does not validate the PDE, the profile, or the tracking theorem.
