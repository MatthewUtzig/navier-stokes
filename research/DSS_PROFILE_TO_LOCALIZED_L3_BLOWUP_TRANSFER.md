# Transfer of DSS critical-L3 tails to the localized finite-energy solution

**Date:** 2026-12-05

**Status:** conditional corollary of the DSS phase-tail theorem and the finite-codimension stability estimate in Alpöge–Buckmaster, Theorem 1.1. This is not a profile-existence or certificate-verification result.

**Depends on:**
- DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md
- DSS_POSITIVE_TRACE_ESS_CLOSURE_20261206.md
- DSS_RADIAL_FLUX_SIGN_CORRECTION_20261206.md
- QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md
- CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md

## 1. Setup

Let (W,q) be a smooth backward DSS profile with period P>0 and orthogonal period map Q:
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the hypotheses of the positive-measure phase-tail theorem. In particular, for some R_*>0, C_U>0, and b_3>0, define
\[
A_n=\{y:R_*<|y|<R_*e^n\},\qquad
g_n(s)=\frac1n\int_{A_n}|W(s,y)|^3\,dy,\qquad h(s)=\limsup_{n\to\infty}g_n(s).
\]
For any 0<alpha<b_3, the phase set
\[
E_\alpha=\{s\in[0,P):h(s)>\alpha\}
\]
has positive measure, with
\[
\frac{|E_\alpha|}{P}\ge\frac{b_3-\alpha}{C_U-\alpha}.
\tag{1.1}
\]
Fix any s_* in E_alpha. Then infinitely many integers n satisfy
\[
\int_{A_n}|W(s_*,y)|^3\,dy>\alpha n.
\tag{1.2}
\]

The positive-trace hypothesis needed for (1.1) is automatic for every nonzero profile in the stated strong class, but not from nonnegativity of E(R) alone. The corrected radial-flux sign and finite-part expansion, followed by the similarity-time L2 energy inequality and Escauriaza–Seregin–Sverak endpoint criterion, are proved in DSS_POSITIVE_TRACE_ESS_CLOSURE_20261206.md. Under the stated velocity, derivative, and pressure-tail bounds this gives L=lim_{R to infinity} E(R)/R>0 and S(R)=L+O(log(R)/R^2), hence S(R)>=L/2 for all sufficiently large R.

## 2. Stability estimate in similarity variables

Alpöge–Buckmaster Theorem 1.1 constructs a smooth finite-energy solution u on [0,1) x R^3 and gives
\[
\|\nabla_x(u(t)-u_1^*(t))\|_{L^2_x}
\le C_{\rm stab}(1-t)^{\kappa-1/4},
\qquad 0<\kappa<\frac14,
\tag{2.1}
\]
where u_1^* is the physical DSS profile solution.

Use the paper's similarity variables
\[
s=\log\frac1{1-t},\qquad
y=\frac{x}{\sqrt{1-t}},\qquad
u(t,x)=(1-t)^{-1/2}U(s,y).
\]
Then
\[
\|\nabla_y(U(s)-W(s))\|_{L^2_y}
=(1-t)^{1/4}
\|\nabla_x(u(t)-u_1^*(t))\|_{L^2_x}
\le C_{\rm stab}e^{-\kappa s}.
\tag{2.2}
\]
This is the quantitative convergence statement written immediately after (1.7) in the paper.

By the homogeneous Sobolev inequality,
\[
\|U(s)-W(s)\|_{L^6_y}
\le C_{\rm Sob}C_{\rm stab}e^{-\kappa s}.
\tag{2.3}
\]

## 3. Annular transfer estimate

The annulus A_n has volume bounded by
\[
|A_n|\le \frac{4\pi}{3}R_*^3e^{3n}.
\]
Hölder's inequality and (2.3) imply
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^3(A_n)}
&\le |A_n|^{1/6}\|U(s)-W(s)\|_{L^6}\\
&\le C_{\rm ann}e^{n/2-\kappa s},
\end{aligned}
\tag{3.1}
\]
where
\[
C_{\rm ann}
=C_{\rm Sob}C_{\rm stab}
\left(\frac{4\pi}{3}\right)^{1/6}R_*^{1/2}.
\tag{3.2}
\]

This is the key point: dot-H1 convergence alone does not uniformly control L3 on arbitrarily large annuli. The finite-annulus Hölder factor grows like e^{n/2}, and the exponential similarity-time convergence must be chosen to dominate it.

## 4. Transfer theorem

**Theorem.** Under the hypotheses above, for every 0<alpha<b_3, there is a sequence t_j increasing to 1 such that
\[
\boxed{
\|u(t_j)\|_{L^3(\mathbb R^3)}
\ge
(\alpha n_j)^{1/3}
-C_{\rm ann}e^{-n_j/2}
}
\tag{4.1}
\]
for a sequence n_j to infinity. In particular,
\[
\boxed{
\limsup_{t\uparrow1}
\frac{\|u(t)\|_{L^3}^3}{\log(1/(1-t))}
\ge \alpha\kappa>0.
}
\tag{4.2}
\]
Thus the critical L3 norm of the actual smooth finite-energy solution is unbounded, with at least logarithmic-cube-root growth along a sequence.

### Proof

Choose an increasing sequence n_j to infinity from (1.2), so
\[
\int_{A_{n_j}}|W(s_*,y)|^3\,dy>\alpha n_j.
\tag{4.3}
\]
By orthogonal DSS closure, the annular L3 mass is invariant under shifts by integer multiples of P:
\[
\int_{A_{n_j}}|W(s_*+kP,y)|^3\,dy
=
\int_{A_{n_j}}|W(s_*,y)|^3\,dy.
\tag{4.4}
\]

Choose
\[
k_j=\left\lceil\frac{n_j/\kappa-s_*}{P}\right\rceil,
\qquad
s_j=s_*+k_jP.
\]
For all sufficiently large j,
\[
\frac{n_j}{\kappa}\le s_j<
\frac{n_j}{\kappa}+P.
\tag{4.5}
\]
Equations (3.1) and (4.5) give
\[
\|U(s_j)-W(s_j)\|_{L^3(A_{n_j})}
\le C_{\rm ann}e^{-n_j/2}.
\tag{4.6}
\]
Combining (4.3), (4.4), (4.6), and the triangle inequality,
\[
\|U(s_j)\|_{L^3(A_{n_j})}
\ge(\alpha n_j)^{1/3}-C_{\rm ann}e^{-n_j/2}.
\]
Critical scaling gives
\[
\|u(t_j)\|_{L^3_x}=\|U(s_j)\|_{L^3_y},
\qquad
t_j=1-e^{-s_j}.
\]
Finally, (4.5) implies
\[
n_j=\kappa s_j+O(1)
=\kappa\log\frac1{1-t_j}+O(1).
\]
Cubing the lower bound (the exponentially small error contributes o(1)) proves (4.2). \(\square\)

## 5. Interpretation

This transfer closes a specific gap between the infinite-energy DSS profile and the localized finite-energy solution:

- The profile has infinite spatial L3 norm on a positive-measure set of similarity phases.
- The finite-codimension construction approaches the profile in dot-H1 at the explicit rate e^{-kappa s}.
- Sobolev plus finite-annulus Hölder converts that convergence into an L3 error small enough on a radius R_*e^{n_j}, provided similarity time is chosen at least n_j/kappa.
- Periodicity lets the same profile phase recur at those later times.
- The actual finite-energy solution therefore has unbounded L3 norm along a sequence approaching the singular time.

This is consistent with the Escauriaza–Seregin–Šverák endpoint criterion: the constructed singular solution cannot remain bounded in L-infinity-time L3-space.

## 6. Scope and remaining obligations

1. The result is conditional on the exact profile and the stability estimate in Theorem 1.1.
2. It does not verify the numerical certificate or prove that the claimed profile exists.
3. The L>0 step is supplied by DSS_POSITIVE_TRACE_ESS_CLOSURE_20261206.md, conditional on the strong-profile velocity, derivative, and pressure-tail bounds. The final profile regularity upgrade must establish those hypotheses.
4. The logarithmic lower bound holds along a sequence and on positive-measure time intervals selected around good phases. Their lengths may shrink without a uniform lower bound; no pointwise-in-time lower rate is claimed.
5. No conclusion is drawn about Lp-time L3-space integrability for finite p, since the selected radii and times may be sparse.

**Research value:** once the DSS profile and finite-codimension stability theorem are accepted, the profile's critical-tail obstruction transfers quantitatively to the actual smooth finite-energy blow-up solution. This is a new consequence of the claimed construction, not an independent proof of the Clay problem.

## 7. Source

Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Theorem 1.1, equation (1.6), and the similarity-variable estimate immediately following equation (1.7):
https://github.com/tristanbuckmaster/navier-stokes

## Supersession note — 2026-12-05

The coefficient b_3/4 derived here is valid but conservative, not optimal under the same hypotheses. The annular tracking error is C_ann exp(n/2-kappa*s); it only needs to be o(n^(1/3)), so the phase can be synchronized at s=n/(2*kappa)+O(P), where the error is bounded. This improves the conditional coefficient to b_3/2. The stronger positive-measure-in-log-time proof and exact-rational checker are in DSS_LOCALIZED_L3_POSITIVE_MEASURE_LOG_TIME_WINDOWS_20261205_GPT62.md and check_dss_localized_l3_positive_measure_windows.py.
