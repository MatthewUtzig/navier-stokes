# L6 tracking to local vorticity concentration via Kato smoothing

**Date:** 2026-12-05
**Status:** Conditional analytic bridge; Kato constants and the local interpolation step require independent formal/source verification. This is not a new unconditional Navier–Stokes blowup theorem.

## Objective

The weak-profile transfer route already gives a smooth-data solution whose similarity rescaling tracks a nontrivial discretely self-similar profile in \(L^6\). Existing BKM routes often add a separate same-solution \(\dot H^1\)-tracking hypothesis or strong phasewise local-\(L^3\) concentration assumptions.

This note isolates a possible bridge from the existing \(L^6\) tracking to local vorticity concentration. The key idea is to use the subcritical \(L^6\) mild theory on a short, fixed similarity-time window. Parabolic smoothing then supplies the second-derivative bound needed to interpolate the \(L^6\) tracking into local \(L^2_s H^1_y\) tracking.

If all lemmas below are verified, this removes the separate global \(\dot H^1\)-tracking assumption and the symmetry-based local-\(L^3\) lower bound from the vorticity/BKM transfer.

## 1. Similarity variables and available input

Let \(u\) be the smooth solution on \([0,T_*)\), with viscosity \(\nu>0\), and suppose the profile-transfer theorem gives, for \(s\) sufficiently large,
\[
U(s,y)=\sqrt{\tau}\,u(T_*-\tau,\sqrt{\tau}\,y),\qquad
\tau=T_*e^{-s},
\]
and
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\le C e^{-\kappa s},\qquad \kappa>0.
\]

Assume the weak DSS profile has the bounds
\[
\sup_s\|W(s)\|_6\le M_W,\quad
\sup_s\|\nabla W(s)\|_2\le M_G,\quad
\int_0^P\|D^2W(s)\|_2^2\,ds<\infty,
\]
and is nontrivial in space-time. Its period may be twisted by a fixed rotation. Since centered balls are rotation invariant, the local curl energy on \(B_R\) is still periodic.

For all sufficiently large \(s\), the tracking estimate gives
\[
\|U(s)\|_6\le M:=M_W+1.
\]
The pointwise-in-\(s\) form of this estimate is essential. A time-averaged \(L^6\) estimate alone is not enough for the local-lifespan step below.

## 2. Kato \(L^6\) smoothing input

Use the standard three-dimensional mild-solution theory in \(L^6\): there are constants \(c_0,C_2>0\) such that data \(v_0\in L^6\) generate a unique mild solution for
\[
0<t<c_0\nu^3\|v_0\|_6^{-4},
\]
and, within this interval, the interior smoothing estimate has the form
\[
\|D^2v(t)\|_6
\le C_2(\nu t)^{-1}\|v_0\|_6.
\]

The precise theorem/version and constants must be checked against the chosen Kato/Giga formulation. Only the scaling and a finite bound on a strictly interior subinterval are used here. The actual solution is classical before \(T_*\), so uniqueness identifies it with the local mild solution started at each \(t_n\).

## 3. Uniform rescaled \(D^2U\) bound on an interior phase window

Fix a phase \(s_0\) and let
\[
s_n=s_0+nP,\qquad \tau_n=T_*e^{-s_n},\qquad
t_n=T_*-\tau_n.
\]
The scaling gives
\[
\|u(t_n)\|_6=\tau_n^{-1/4}\|U(s_n)\|_6
\le M\tau_n^{-1/4}.
\]
Hence the local mild lifespan from \(t_n\) is at least
\[
c_0\nu^3M^{-4}\tau_n.
\]

Choose \(\delta>0\) so that
\[
1-e^{-\delta}<c_0\nu^3M^{-4}.
\]
The physical interval corresponding to \(s\in[s_n,s_n+\delta]\) has length
\[
t(s_n+\delta)-t_n=\tau_n(1-e^{-\delta}),
\]
so it lies inside that mild lifespan.

For \(s-s_n\in[\delta/2,\delta]\),
\[
t-t_n=\tau_n(1-e^{-(s-s_n)})
\ge\tau_n(1-e^{-\delta/2}).
\]
The second-derivative scaling is
\[
\|D_y^2U(s)\|_6=\tau^{5/4}\|D_x^2u(t)\|_6.
\]
Consequently,
\[
\|D_y^2U(s)\|_6
\le
\frac{C_2M}{\nu}\,
\frac{e^{-5(s-s_n)/4}}{1-e^{-(s-s_n)}}.
\]
Thus \(D_y^2U\) is uniformly bounded in \(L^\infty_sL^6_y\) on the interior phase windows
\[
J_n=[s_n+\delta/2,s_n+\delta],
\]
with a bound independent of \(n\). In particular, it is uniformly bounded in \(L^2(J_n;L^2(B_{2R}))\) for every fixed \(R\).

## 4. Local interpolation converts \(L^6\) tracking to \(L^2_sH^1_{\rm loc}\) tracking

Use the bounded-domain interpolation inequality, for nested balls,
\[
\|\nabla f\|_{L^2(B_R)}^2
\le C_R\|f\|_{L^6(B_{2R})}
\left(\|D^2f\|_{L^2(B_{2R})}
+\|f\|_{L^6(B_{2R})}\right).
\]
A proof can be obtained by a cutoff/extension to \(\mathbb R^3\), the Fourier inequality
\[
\|\nabla g\|_2^2\le\|g\|_2\|D^2g\|_2,
\]
and bounded-domain norm equivalence. The exact cutoff radii and constants should be written out in the formal proof.

Set \(f_n(s)=U(s)-W(s)\) on \(J_n\). The transfer estimate gives
\[
\|f_n\|_{L^\infty(J_n;L^6)}\le C e^{-\kappa s_n}\to0.
\]
The preceding Kato estimate bounds \(D^2U\) in \(L^2(J_n;L^2(B_{2R}))\), while the weak-profile hypothesis bounds \(D^2W\) in \(L^2(J_n;L^2)\) by periodicity. Integrating the interpolation inequality in \(s\) therefore gives
\[
\|\nabla(U-W)\|_{L^2(J_n;L^2(B_R))}\to0.
\]
This is the desired local, time-integrated homogeneous-\(H^1\) tracking. It does not claim pointwise-in-\(s\) \(H^1\) convergence.

## 5. Nontriviality forces positive local curl energy in a phase window

For divergence-free \(W(s)\in\dot H^1(\mathbb R^3)\),
\[
\|\operatorname{curl}W(s)\|_2^2
=\|\nabla W(s)\|_2^2
\]
for almost every \(s\). If the period-integrated gradient energy were zero, then \(W\) would be spatially constant for almost every phase; \(W(s)\in L^6(\mathbb R^3)\) forces that constant to be zero. This contradicts space-time nontriviality. Hence
\[
\int_0^P\int_{\mathbb R^3}|\operatorname{curl}W|^2\,dy\,ds>0.
\]

By monotone convergence, choose a finite \(R\) for which the integral over \(B_R\) is positive. Partition one period into finitely many intervals of length at most \(\delta/2\); at least one such interval has positive local curl energy. Choose the phase origin so this interval lies inside an interior smoothing window \(J=[s_0+\delta/2,s_0+\delta]\). Twisted periodicity preserves its centered-ball curl energy.

The local \(L^2_sH^1_y\) convergence from Section 4 then yields
\[
\int_{J_n}\int_{B_R}|\operatorname{curl}U(s,y)|^2\,dy\,ds
\longrightarrow
\int_J\int_{B_R}|\operatorname{curl}W(s,y)|^2\,dy\,ds
>0.
\]
Thus the rescaled actual vorticity has a fixed positive local space-time \(L^2\) mass on every sufficiently late DSS phase window.

## 6. Consequence: no smooth extension through \(T_*\)

Write \(\Omega(s,y)=\operatorname{curl}_yU(s,y)\). The scaling is
\[
\Omega(s,y)=\tau\,\omega(T_*-\tau,\sqrt{\tau}\,y).
\]
If \(u\) extended smoothly through \(T_*\), then \(\omega\) would be bounded by some \(K\) on a compact cylinder \([T_*-\varepsilon,T_*]\times B_1\). For large \(n\), \(B_{R\sqrt{\tau}}\subset B_1\), and
\[
\int_{J_n}\int_{B_R}|\Omega|^2\,dy\,ds
\le C_RK^2\int_{J_n}\tau^2\,ds
\le C_{R,\delta}K^2\tau_n^2\to0.
\]
This contradicts the positive limit in Section 5.

This is an independent vorticity-concentration consequence of the \(L^6\)-tracking route. The existing formal breakdown theorem already excludes a global smooth bounded-energy continuation conditionally on the weak-profile/certificate hypothesis; this argument identifies a more specific local vorticity mechanism.

## 7. Conditional BKM consequence

The same interior smoothing estimate and the local interpolation inequality give a uniform bound
\[
\sup_{s\in J_n}\|\operatorname{curl}U(s)\|_{L^2(B_R)}
\le C_R
\]
on the selected phase windows. Since their integrated squared curl mass is bounded below, the \(L^\infty_sL^2(B_R)\) bound implies
\[
\int_{J_n}\|\operatorname{curl}U(s)\|_{L^2(B_R)}\,ds\ge c_R>0.
\]
For each phase,
\[
\|\operatorname{curl}U(s)\|_{L^\infty(B_R)}
\ge |B_R|^{-1/2}
\|\operatorname{curl}U(s)\|_{L^2(B_R)}.
\]
Therefore
\[
\int_{J_n}\|\operatorname{curl}U(s)\|_\infty\,ds\ge c'_R>0.
\]
Because \(dt=\tau\,ds\) and
\[
\|\omega(t)\|_\infty=\tau^{-1}\|\Omega(s)\|_\infty,
\]
the BKM integral is invariant under this change of variables on each phase window:
\[
\int_{\text{physical window}_n}\|\omega(t)\|_\infty\,dt
=
\int_{J_n}\|\Omega(s)\|_\infty\,ds
\ge c'_R.
\]
The windows are disjoint for sufficiently separated periods. Summing over \(n\) gives
\[
\int^{T_*}\|\omega(t)\|_\infty\,dt=\infty.
\]

This BKM conclusion is conditional on the uniform local \(L^2\) curl bound obtained from the Kato smoothing estimate. It does not follow from \(L^2_sH^1_{\rm loc}\) convergence alone; the uniform interior smoothing bound is what prevents the phasewise \(L^2\) mass from concentrating on sets of vanishing phase measure.

## 8. What this removes, and what it does not

If verified, this route does not need:

- 19-fold axial symmetry or a half-turn symmetry solely to force a local mean-zero condition;
- a separate Barker–Prange all-phase local-\(L^3\) lower bound;
- a separately assumed same-solution global \(\dot H^1\)-tracking rate;
- pointwise decay of the profile at spatial infinity for this local vorticity argument.

It still needs:

1. The exact pointwise-in-phase \(L^6\) tracking estimate from the formal transfer theorem.
2. The weak-profile nontriviality clause to imply positive period-integrated \(\dot H^1\) energy.
3. A precise \(L^6\) mild lifespan and second-derivative smoothing theorem with viscosity scaling.
4. Uniqueness to identify the classical solution with the local mild solution on each window.
5. The bounded-domain interpolation inequality with its cutoff/extension details.
6. The twisted-periodicity convention to preserve centered-ball curl energy.
7. The missing numerical certificate and its independent interval verification.

The route does not supply the missing unforced profile or numerical certificate. It is a conditional bridge from an already assumed profile-transfer theorem to vorticity concentration/BKM divergence.

## 9. Verification tasks

- Check the exact Kato/Giga theorem and the \(c_0\nu^3\|v_0\|_6^{-4}\) lifespan.
- Check the \(D^2v\) smoothing estimate on a strictly interior interval, including its dependence on \(\nu\), \(M\), and \(\delta\).
- Verify the exact physical-to-similarity scaling for \(L^6\), \(D^2L^6\), and vorticity \(L^2\).
- Formalize the local interpolation inequality and the positive-measure phase-window selection.
- Confirm that the transfer theorem is pointwise in similarity time, not merely sequence-wise.
- Add the result as a conditional corollary to the weak-profile proof chain only after the preceding obligations are closed.

**Classification:** conditional analytic lemma / research proof sketch. Not yet a formal theorem and not evidence that the missing certificate exists.

## References and source correspondence

- Kato, T. (1984), “Strong \(L^p\)-solutions of the Navier–Stokes equation in \(\mathbb R^m\), with applications to weak solutions,” *Mathematische Zeitschrift* 187, 471–480.
- Giga, Y. (1986), “Solutions for semilinear parabolic equations in \(L^p\) and regularity of weak solutions of the Navier–Stokes system,” *Journal of Differential Equations* 62, 186–212.
- Repository formal transfer: lean/Breakdown/Uniqueness/LocalBlowup.lean (false_of_orbit_rate).
- Weak-profile bounds and orbit transfer: lean/Breakdown/Weak/ and lean/Breakdown/Profile/.
- Existing BKM comparison target: the local-vorticity/BKM conditional branch; this note proposes replacing its extra \(H^1\)-tracking assumption by the interior \(L^6\)-smoothing bridge above.

## Immediate next step

Independently verify the Kato \(L^6\) interior smoothing estimate and the local interpolation inequality. Do not merge this as an unconditional blowup result. If both lemmas check out, formalize the conditional local-vorticity/BKM corollary and compare its assumptions line-by-line with the existing BKM branch.
