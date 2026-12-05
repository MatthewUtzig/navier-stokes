# Quadratic peak-dissipation cap for a periodic DSS profile

**Date:** 2026-12-05
**Status:** conditional a priori estimate; not a profile-existence or blow-up theorem.
**Target:** sharpen the temporal dissipation bound used in the strain second-moment route.

## 1. Input estimate

Assume the smooth whole-space unforced profile hypotheses and the notation of
[the periodic-profile H1 vorticity estimate](PERIODIC_PROFILE_H1_VORTICITY_DISSIPATION_BOUND.md).
Set
\[
B_s=\|\Omega(s)\|_2^2,\qquad
D_s=\|\nabla\Omega(s)\|_2^2,\qquad
E_s=\|\Delta\Omega(s)\|_2^2,
\]
and assume the scalar quantities are \(T\)-periodic. Let
\[
B_* = \sup_s B_s < \infty,\qquad
M_S=\sup_{s,y}\|S(s,y)\|_{\rm op}<\infty,
\qquad \nu>0.
\]
The H1 vorticity calculation gives the stronger differential inequality
\[
D_s' + \nu E_s
+\left(\frac32-2M_S\right)D_s
\le \frac{M_S^2 B_*}{\nu}.
\tag{1}
\]
The earlier periodic one-sided-derivative estimate discarded the nonnegative
term \(\nu E_s\) before bounding \(D_*:=\max_sD_s\). Retaining it gives
an independent peak cap.

## 2. Keep the positive dissipation term

By integration by parts and Cauchy--Schwarz,
\[
D_s
= -\int_{\mathbb R^3}\Omega\cdot\Delta\Omega\,dy
\le B_s^{1/2}E_s^{1/2}.
\]
Therefore, whenever \(B_*>0\),
\[
E_s\ge \frac{D_s^2}{B_s}\ge\frac{D_s^2}{B_*}.
\tag{2}
\]
If \(B_*=0\), then \(\Omega\equiv0\) and \(D_*=0\), so assume below
that \(B_*>0\).

Since \(D_s\) is differentiable and periodic, it attains its maximum at
some phase \(s_*\), where \(D_{s_*}'=0\). Substituting (2) into (1) at
that phase yields
\[
\frac{\nu}{B_*}D_*^2
+\left(\frac32-2M_S\right)D_*
-\frac{M_S^2B_*}{\nu}\le0.
\tag{3}
\]
This is a quadratic constraint on the peak dissipation, not merely an
integrated-in-time estimate.

## 3. Explicit quadratic cap

Put \(x=\nu D_*/B_*\). Equation (3) becomes
\[
x^2+\left(\frac32-2M_S\right)x-M_S^2\le0,
\qquad x\ge0.
\]
The negative root is nonpositive, so \(x\) cannot exceed the positive root.
Consequently,
\[
\boxed{
D_*\le D_{\rm quad}:=
\frac{B_*}{2\nu}
\left(
2M_S-\frac32+
\sqrt{\left(2M_S-\frac32\right)^2+4M_S^2}
\right).
}
\tag{4}
\]
The right-hand side is nonnegative for every \(M_S\ge0\), and vanishes
when \(M_S=0\).

Unlike the earlier one-sided periodic lemma, (4) does not use the period
\(T\) or the mean dissipation \(\overline D\). It uses the same
certified strain and enstrophy envelopes already required by (1).

## 4. Combine both peak bounds

The previous note also gives
\[
D_*\le D_{\rm per}:=
\begin{cases}
\overline D+\frac12\beta T,&\alpha=0,\\[1mm]
\displaystyle
\frac{\alpha T\overline D+\beta T}{1-e^{-\alpha T}}
-\frac{\beta}{\alpha},&\alpha>0,
\end{cases}
\]
where
\[
\alpha=\max\{2M_S-\tfrac32,0\},\qquad
\beta=\frac{M_S^2B_*}{\nu},\qquad
\overline D=\frac1T\int_0^T D_s\,ds.
\]
Both estimates hold under the same smoothness and decay assumptions, hence
the correct combined cap is
\[
\boxed{D_*\le\min\{D_{\rm per},D_{\rm quad}\}.}
\tag{5}
\]
Neither cap dominates in every parameter regime; taking the minimum is the
safe improvement.

In particular,
\[
\int_0^T D_s^{3/2}\,ds
\le T\overline D\,
\sqrt{\min\{D_{\rm per},D_{\rm quad}\}}.
\tag{6}
\]
The right-hand side can be substituted into the conditional
enstrophy-weighted strain second-moment estimate. This may tighten the
upper bound used in the superlevel-moment contradiction, provided the
certificate supplies useful values of \(M_S\), \(B_*\), and
\(\overline D\).

## 5. Scope and remaining verification

- The proof uses the whole-space vorticity H1 identity (1), including its
  transport and stretching estimates. It is conditional on the regularity
  needed for \(\Delta\Omega\in L^2\), differentiation of \(D_s\), and
  the integrations by parts.
- The recurrence must make \(B_s\) and \(D_s\) periodic; orthogonal
  relative-periodicity has this property.
- The bound is only as useful as the available numerical or analytic
  envelopes \(M_S\) and \(B_*\). The public paper repository does not
  contain the claimed interval certificate, so no numerical contradiction
  is asserted here.
- The exact-rational checker verifies the quadratic algebra and selected
  rational parameter cases. It does not prove the PDE identity or certify
  the profile bounds.

**Conclusion:** retaining the positive \(\nu\|\Delta\Omega\|_2^2\)
term yields a second, period-independent cap on peak enstrophy dissipation.
Combining it with the period-mean cap gives the sharper of two independent
bounds and a correspondingly improved conditional control of the temporal
\(L^{3/2}\) dissipation moment.


## 6. Reproduction

From the repository root, run:

    python3 -B research/check_dss_vorticity_quadratic_peak_cap.py

The checker uses only Python's standard library and exact rational arithmetic.
Its square-root enclosure is a rational upper bound; it is a regression check,
not an interval certificate for the Navier--Stokes profile.
