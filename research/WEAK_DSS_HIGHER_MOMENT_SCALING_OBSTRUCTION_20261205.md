# Weak DSS strain hierarchy: endpoint scope and a scaling obstruction

**Date:** 2026-12-05  
**Status:** analytic scaling audit; not a counterexample to the weak profile equation and not a blow-up theorem.  
**Target:** strain-excess hierarchy derived from `WeakPeriodicSimilarityProfileExists` in `lean/Challenge.lean`.

## 1. The unconditional conclusion currently supported

Let (G=\nabla W), (\Omega=\nabla\times W), (S=\operatorname{sym}G), and (\lambda=\lambda_{\max}(S)). Under the weak-profile norm bounds and the period-averaged enstrophy identity, set
\[
A=P^{-1}\int_0^P\|\nabla\Omega\|_2^2\,ds,\qquad B=P^{-1}\int_0^P\|\Omega\|_2^2\,ds.
\]
For a nonzero profile, (A,B>0), and the identity gives
\[
P^{-1}\int_0^P\int \lambda|\Omega|^2\ge A+\tfrac14B.
\]
Thus the first strain-excess moment satisfies
\[
M_1(c):=P^{-1}\int_0^P\int(\lambda-c)_+|\Omega|^2
\ge A+(\tfrac14-c)B.
\]
This is finite because (|\lambda|\le |G|), (G,\Omega\in L^4_sL^3_y), and hence (|G||\Omega|^2\in L^1_{s,y}).

Jensen gives the extended-valued statement
\[
M_p(c)\ge \frac{[A+(1/4-c)B]^p}{B^{p-1}},\qquad p\ge1,
\]
when the bracket is positive. For (p>1), the weak predicate as written does not supply a finite upper bound for (M_p). If (M_p=+\infty), the lower bound is true but gives no finite quantitative control. Do not silently treat it as a finite moment estimate.

## 2. Scaling obstruction to deriving a finite second moment from the norm bounds alone

The predicate supplies schematically
\[
\sup_s\|W(s)\|_6<\infty,\quad
\sup_s\|G(s)\|_2<\infty,\quad
\int_0^P\|H(s)\|_2^2\,ds<\infty,
\]
where (H=\nabla G). The same structure controls (\Omega) in (L^\infty_sL^2_y) and (L^2_sH^1_y).

For spatial concentration scale (L\to\infty), take the diagnostic scaling
\[
W_L(s,y)=L^{1/2}W_0(Ly)a_L(s),
\quad G_L,\Omega_L\sim L^{3/2},
\quad H_L\sim L^{5/2},
\]
with a smooth time pulse of width (\delta_L=L^{-2}) and amplitude bounded by one. This is a norm-scaling diagnostic, not a solution of the profile PDE.

At active times, the spatial scalings are:
- (\|W_L\|_6^6\sim L^3L^{-3}=1);
- (\|G_L\|_2^2\sim L^3L^{-3}=1);
- (\|\Omega_L\|_2^2\sim1);
- (\|H_L\|_2^2\sim L^5L^{-3}=L^2).

After integrating over the pulse, (\int\|H_L\|_2^2ds\sim L^2\delta_L\sim1). But
\[
\int_{\mathrm{pulse}}\int |G_L|^2|\Omega_L|^2\,dy\,ds
\sim (L^6L^{-3})\delta_L=L.
\]
For the actual strain moment, choose a fixed smooth compactly supported divergence-free seed W_0 for which lambda_max(sym grad W_0)>0 and curl W_0 is nonzero on a common set of positive measure. On that set, for every fixed c and sufficiently large L, (lambda_max(S_L)-c)_+^2 |Omega_L|^2 has the same L^6 pointwise scaling as |G_L|^2|Omega_L|^2. Thus the time-integrated M_2 scales like L. Such seeds exist generically: the symmetric and antisymmetric parts of a trace-free gradient can both be nonzero at a point, and a compactly supported divergence-free field can realize this locally. The time-pulsed family is still not asserted to satisfy the weak similarity equation or exact DSS recurrence; it only tests what follows from the norm bounds without those PDE constraints.

## 3. Research consequence

1. Keep the (p=1) lower bound as the robust weak-class strain-excess conclusion.
2. Keep (p>1) Jensen inequalities explicitly extended-valued unless a separate finite-moment hypothesis or PDE estimate is proved.
3. Do not feed (M_2) into a finite-dimensional certificate using only the current (L^\infty L^6), (L^\infty L^2), and (L^2H^1) bounds.
4. To recover a useful (p=2) constraint, prove an additional concentration-excluding estimate from the profile equation: for example, uniform-in-phase higher integrability, a time-localized product estimate with a summable concentration budget, or a certified direct upper bound.
5. Any proposed extra estimate must use the weak PDE and recurrence; the scaling family above does not rule out a PDE-improved estimate.

## 4. Exact exponent regression

The exponents are (W_L:L^{1/2}), (G_L,\Omega_L:L^{3/2}), (H_L:L^{5/2}); spatial volume contributes (L^{-3}), and pulse duration contributes (L^{-2}). Therefore the listed norm quantities are (L^0), while the second product is (L^1).

## 5. Scope

This note does not invalidate the weak enstrophy identity, does not refute DSS profile existence, and does not prove or disprove Navier–Stokes blow-up. It identifies a precise gap between an extended-valued Jensen hierarchy and the finite higher-moment bounds needed by a quantitative certificate.
