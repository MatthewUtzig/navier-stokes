# ESS rigidity and uniform-phase logarithmic DSS \(L^3\) growth

**Date:** 2026-12-05
**Status:** conditional analytical lemma and transfer corollary. This is not a DSS profile construction, numerical-certificate verification, or independent blow-up theorem.

## 1. Result

Let \(W,q\) be a nonzero smooth backward-DSS profile for unforced 3D Navier–Stokes, with period \(P>0\) up to an orthogonal map \(Q\):
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the following uniform far-field bounds for \(r=|y|\ge r_0\):
\[
|W|\le C_0r^{-1},\quad
|\nabla W|\le C_1r^{-2},\quad
|\nabla^2W|\le C_2r^{-3},\quad
|\nabla q|\le C_3r^{-3},
\]
and normalize the pressure so \(q=O(r^{-2})\).

These differentiated bounds are the strong-profile bounds used in the Alpöge–Buckmaster argument: the paper's profile definition supplies the \(O(r^{-1})\) velocity envelope, Remark 1.2 obtains the first and second spatial derivative bounds by interior estimates, and the canonical pressure equation gives the pressure-gradient bound. The certificate-to-profile step must still include the paper's Proposition 7.11 smoothness upgrade; the weak profile alone is not enough for this note.

Then the characteristic leading coefficient defined below is nonzero. Its angular \(L^3\) mass has a positive logarithmic-period mean. Consequently there are constants \(c_*>0\), \(C_*<\infty\), independent of the DSS phase, such that
\[
\boxed{\quad
\|W(s)\|_{L^3(B_R)}^3\ge c_*\log R-C_*
\quad}
\]
for every \(s\) and all sufficiently large \(R\).

If, in addition, a physical solution tracks the profile with
\[
\|D_{e^{-s}}u(T-e^{-s})-W(s)\|_{L^6(\mathbb R^3)}
\le C_e e^{-\kappa s},\qquad \kappa>0,
\]
then
\[
\boxed{\quad
\lim_{t\uparrow T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\quad}
\]
Here \(D_\mu f(y)=\sqrt{\mu}\,f(\sqrt{\mu}\,y)\). The conclusion closes the \(p=3,q=\infty\) Serrin endpoint under the stated profile and tracking hypotheses.

## 2. Characteristic far-field coefficient

Set \(r=e^\rho\), \(\theta=y/r\), and
\[
F(s,\rho,\theta)=e^\rho W(s,e^\rho\theta).
\]
The profile equation gives the exact transport identity
\[
(\partial_s+\tfrac12\partial_\rho)F
=e^\rho\{\nu\Delta W-(W\cdot\nabla)W-\nabla q\}
=:R.
\]
The stated tails imply
\[
|R(s,\rho,\theta)|\le C_R e^{-2\rho}
\]
uniformly for large \(\rho\). Along characteristics
\(\rho(\sigma)=\rho+(\sigma-s)/2\), the residual is integrable:
\[
\int_s^\infty C_Re^{-2\rho-(\sigma-s)}\,d\sigma
=C_Re^{-2\rho}.
\]
Thus the limit
\[
G(\xi,\theta)=\lim_{\sigma\to\infty}
F(\sigma,\xi+\sigma/2,\theta)
\]
exists, is continuous, and satisfies
\[
\boxed{\quad
|F(s,\rho,\theta)-G(\rho-s/2,\theta)|
\le C_Re^{-2\rho}.
\quad}\tag{1}
\]
Since \(|F|\le C_0\), also \(|G|\le C_0\).

The DSS relation passes to the limit:
\[
G(\xi,\theta)=QG(\xi+P/2,Q^{-1}\theta).
\]
Hence
\[
g(\xi):=\int_{\mathbb S^2}|G(\xi,\theta)|^3\,d\theta
\]
is continuous, nonnegative, and periodic with period \(P/2\).

## 3. The characteristic coefficient is nonzero

There is a short proof using the repository's existing critical-tail energy-flux identity. That identity and its quantitative spherical-trace refinement give
\[
S(R):=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds
=L+O(R^{-2}),\qquad L>0
\]
for every nonzero smooth profile in the stated \(W,\nabla W,\nabla q\) class. If \(G\equiv0\), (1) implies \(W=O(r^{-3})\) uniformly in \(s\), and hence
\[
S(R)\le 4\pi P C_R^2R^{-4}\longrightarrow0,
\]
contradicting \(S(R)\to L>0\). Therefore \(G\not\equiv0\).

The following independent ESS argument reaches the same conclusion and makes the endpoint obstruction explicit.

## 3.1. ESS cross-check

Suppose \(G\equiv0\). Equation (1) then gives
\[
|W(s,y)|\le C_R|y|^{-3}
\]
for large \(|y|\), uniformly in \(s\). Smoothness on compact sets and relative periodicity imply uniform bounds
\[
\sup_s\big(\|W(s)\|_2+\|W(s)\|_3+\|\nabla W(s)\|_2\big)<\infty.
\]

Normalize \(T=1\), put \(\tau=1-t\), \(s=-\log\tau\), and define
\[
u(t,x)=\tau^{-1/2}W(s,x/\sqrt\tau),\qquad
p(t,x)=\tau^{-1}q(s,x/\sqrt\tau).
\]
This is an exact smooth unforced Navier–Stokes solution for every \(t<1\). The scaling identities are
\[
\|u(t)\|_2^2=\tau^{1/2}\|W(s)\|_2^2,\qquad
\|u(t)\|_3=\|W(s)\|_3,
\]
\[
\|\nabla u(t)\|_2^2=\tau^{-1/2}\|\nabla W(s)\|_2^2.
\]
Therefore, for every \(t_0<1\),
\[
\int_{t_0}^1\|\nabla u(t)\|_2^2\,dt
=\int_{-\log(1-t_0)}^\infty
e^{-s/2}\|\nabla W(s)\|_2^2\,ds<\infty.
\]
The \(O(r^{-3})\) velocity tail, \(O(r^{-2})\) pressure tail and \(O(r^{-2})\) gradient bound make the spatial cutoff fluxes vanish. Thus the smooth solution satisfies the energy equality and is a finite-energy Leray–Hopf solution on \([t_0,1)\). Relative periodicity and the uniform \(L^3\) bound give
\[
u\in L^\infty((t_0,1);L^3(\mathbb R^3)).
\]

Because \(W\) is nonzero and decays at infinity, there are a phase \(s_*\), a radius \(R_1<\infty\), and \(c_1>0\) such that
\[
\|\nabla W(s_*)\|_{L^2(B_{R_1})}\ge c_1.
\]
Orthogonal DSS recurrence preserves this norm at \(s_*+nP\). At the corresponding physical times,
\[
\|\nabla u(t_n)\|_{L^2(B_{R_1\sqrt{1-t_n}})}
=(1-t_n)^{-1/4}
\|\nabla W(s_*+nP)\|_{L^2(B_{R_1})}
\longrightarrow\infty.
\]
This is a singularity at \((1,0)\), contradicting the Escauriaza–Seregin–Šverák endpoint theorem for finite-energy Leray–Hopf solutions in \(L^\infty_tL^3_x\). Hence
\[
\boxed{G\not\equiv0.}
\]
## 4. Uniform-in-phase logarithmic \(L^3\) lower bound

The energy-trace law gives a quantitative lower bound for the mean of \(g\), not just its positivity. Define
\[
g_2(\xi)=\int_{\mathbb S^2}|G(\xi,\theta)|^2\,d\theta,\qquad
\bar g_2=\frac{2}{P}\int_0^{P/2}g_2(\xi)\,d\xi.
\]
Using (1) in the spherical trace,
\[
S(e^\rho)=\int_0^P\int_{\mathbb S^2}|F(s,\rho,\theta)|^2\,d\theta\,ds
=P\bar g_2+O(e^{-2\rho}).
\]
The existing trace theorem gives \(S(R)=L+O(R^{-2})\), so
\[
\boxed{\bar g_2=L/P>0.}
\]
For each \(\xi\), Hölder on the sphere gives
\[
g(\xi)\ge (4\pi)^{-1/2}g_2(\xi)^{3/2}.
\]
Jensen over one period then yields
\[
\boxed{
\bar g:=\frac{2}{P}\int_0^{P/2}g(\xi)\,d\xi
\ge \frac{1}{\sqrt{4\pi}}\bar g_2^{3/2}
=\frac{L^{3/2}}{2\sqrt{\pi}P^{3/2}}
=:c_{P,L}>0.
}
\]
This also independently confirms \(G\not\equiv0\).

Let \(M=C_0\). Since \(|F|,|G|\le M\),
\[
\big||F|^3-|G|^3\big|
\le 3M^2|F-G|.
\]
Integrating (1) over the sphere gives
\[
\left|
\int_{\mathbb S^2}|F|^3\,d\theta-g(\rho-s/2)
\right|
\le 12\pi M^2C_Re^{-2\rho}.
\]
After integration over \(\rho\in[\rho_0,L]\), where \(\rho_0\) is chosen in the valid tail region, the total error is at most
\[
C_{\rm tail}=6\pi M^2C_Re^{-2\rho_0}.
\]

For any nonnegative function of period \(P/2\) and mean \(\bar g\), every interval of length \(\ell\ge P/2\) contains at least \(\lfloor 2\ell/P\rfloor\) complete periods. Therefore, uniformly in the phase shift \(s/2\),
\[
\int_{\rho_0}^{L}g(\rho-s/2)\,d\rho
\ge \bar g(L-\rho_0-P/2).
\]
Using \(W=r^{-1}F\) and \(r^2dr/r^3=d\rho\),
\[
\begin{aligned}
\|W(s)\|_{L^3(B_{e^L})}^3
&\ge\int_{\rho_0}^{L}\int_{\mathbb S^2}|F(s,\rho,\theta)|^3\,d\theta\,d\rho\\
&\ge \bar g(L-\rho_0-P/2)-C_{\rm tail}.
\end{aligned}
\]
Thus, with \(R=e^L\),
\[
\boxed{\quad
\|W(s)\|_{L^3(B_R)}^3
\ge \bar g\big(\log R-\rho_0-P/2\big)-C_{\rm tail},
\quad}\tag{2}
\]
uniformly for every similarity phase \(s\). Since \(\bar g\ge c_{P,L}\), the certificate-facing explicit version is
\[
\boxed{\quad
\|W(s)\|_{L^3(B_R)}^3
\ge c_{P,L}\big(\log R-\rho_0-P/2\big)-C_{\rm tail},
\qquad
c_{P,L}=\frac{L^{3/2}}{2\sqrt{\pi}P^{3/2}}.
\quad}
\]
In particular, for all sufficiently large \(R\),
\[
\|W(s)\|_{L^3(B_R)}
\ge \left(\frac{\bar g}{2}
(\log R-\rho_0-P/2)\right)^{1/3}.
\]

This strengthens a period-averaged logarithmic tail lower bound: it supplies a lower bound at every phase, not merely on a positive-measure set of phases.

## 5. Transfer to the localized physical solution

Assume the similarity-variable tracking estimate in the theorem. On a fixed finite ball, Hölder gives
\[
\begin{aligned}
\|D_{e^{-s}}u(T-e^{-s})-W(s)\|_{L^3(B_R)}
&\le |B_R|^{1/6}C_ee^{-\kappa s}\\
&=|B_1|^{1/6}C_eR^{1/2}e^{-\kappa s}.
\end{aligned}
\]
Fix any target \(A>0\). By (2), choose a finite \(R\) so large that
\[
\inf_s\|W(s)\|_{L^3(B_R)}\ge 2A.
\]
For this fixed \(R\), choose \(S_A\) so large that
\[
|B_1|^{1/6}C_eR^{1/2}e^{-\kappa s}\le A
\qquad(s\ge S_A).
\]
The triangle inequality gives
\[
\|D_{e^{-s}}u(T-e^{-s})\|_{L^3(B_R)}\ge A
\qquad(s\ge S_A).
\]
Critical \(L^3\) scaling is exact:
\[
\|D_\mu f\|_{L^3(B_R)}
=\|f\|_{L^3(B_{R\sqrt\mu})}.
\]
Consequently
\[
\|u(T-e^{-s})\|_{L^3(\mathbb R^3)}\ge A
\qquad(s\ge S_A).
\]
Since \(A\) was arbitrary,
\[
\boxed{\lim_{t\uparrow T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.}
\]

Unlike the earlier growing-annulus argument, this uses a fixed radius for each target threshold and the uniform-in-phase profile lower bound. No time-continuity modulus or positive-measure phase selection is needed for this final transfer.

## 6. Logical dependencies and scope

The result uses the following inputs:

1. A smooth nonzero DSS profile with the stated uniform \(W,\nabla W,\nabla^2W,\nabla q\) tails.
2. The exact profile equation and relative orthogonal periodicity.
3. The existing finite-part/spherical-trace result \(S(R)=L+O(R^{-2})\), \(L>0\), for the same strong-profile class. Alternatively, the independent ESS contradiction in Section 3.1 proves nonvanishing of \(G\) directly from the endpoint regularity theorem.
4. The profile-to-physical \(L^6\) tracking estimate with a positive exponential rate.

The first three (using either nonvanishing route) yield the uniform-phase logarithmic profile \(L^3\) growth. The fourth transfers this growth to the physical solution.

This does **not** establish the missing profile, reproduce the Alpöge–Buckmaster certificate, verify the weak-to-smooth profile upgrade, or independently prove the stability estimate. The conclusion is a conditional consequence of those inputs, not a new unconditional Navier–Stokes blow-up theorem.

The exact-profile argument under \(G\equiv0\) uses finite-energy data at any \(t_0<T\); compact support of that auxiliary datum is not required for the ESS contradiction.

## 7. Relation to existing repository results

- CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md and QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md give the positive finite-part limit \(L>0\) and every-sphere trace \(S(R)=L+O(R^{-2})\). These imply \(G\not\equiv0\) once the characteristic expansion is available: \(G=0\) would force \(S(R)=O(R^{-4})\).
- DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md obtains a period-averaged \(L^3\) lower bound from the spherical energy-trace law, without a pointwise characteristic expansion.
- DSS_PROFILE_TO_PHYSICAL_L3_GROWTH_RATE.md transfers that averaged bound using growing annuli and obtains \(n^{1/3}\) growth on positive-measure subsets of successive periods.
- LOCAL_DSS_FULL_SERRIN_RAY.md handles all finite \(p>3\) Serrin exponents, leaving \(p=3,q=\infty\) open.
- The present lemma uses stronger differentiated far-field hypotheses to prove a nonzero characteristic coefficient, upgrades the profile \(L^3\) lower bound to every phase, and closes that endpoint under the same exponential \(L^6\) tracking estimate.

## References

- Escauriaza, Seregin and Šverák, *\(L_{3,\infty}\)-solutions of the Navier–Stokes equations and backward uniqueness*, Russian Mathematical Surveys 58 (2003). Preprint: https://arxiv.org/abs/math/0302010.
- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (2026), for the candidate DSS profile and profile-to-physical stability theorem.

**Classification:** conditional analytic rigidity plus a uniform-in-phase critical-\(L^3\) transfer theorem. It closes a regularity-criterion endpoint for the candidate construction if every listed hypothesis is verified.
