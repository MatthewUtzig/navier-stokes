# Uniform phasewise enstrophy floor for critical-tail DSS profiles

**Date:** 2026-12-05
**Status:** conditional theorem; exact constants and scalar optimizers checked.
**Objective:** upgrade the Betchov–Talenti peak floor from a maximum over similarity phase to a lower bound at every phase, including profiles whose velocity is not in \(L^2(\mathbb R^3)\).

## 1. Profile class and notation

Consider a smooth unforced backward-similarity profile satisfying
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla P=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Assume recurrence with period \(P>0\), possibly modulo a fixed orthogonal transformation:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
Consequently the scalar norms below are \(P\)-periodic.

Set
\[
G=\nabla W,\quad \Omega=\nabla\times W,\quad
S=\frac{G+G^{\mathsf T}}2,
\]
\[
X(s)=\|\nabla W(s)\|_2,\quad
Y(s)=\|\Delta W(s)\|_2,\quad
Z(s)=X(s)^2,\quad D(s)=Y(s)^2.
\]
Assume \(W\in L^\infty_{\rm loc}(ds;L^6)\),
\(G\in C_{\rm loc}(ds;L^2)\cap L^\infty_{\rm loc}(ds;H^1)\), and that the
pressure and transport cutoff limits needed for the pointwise enstrophy
identity are valid.

These assumptions do **not** require \(W\in L^2\). In particular, the
critical tail \(W=O(|y|^{-1})\), \(\nabla W=O(|y|^{-2})\),
\(\nabla^2W=O(|y|^{-3})\), uniformly in one similarity period, is compatible
with \(W\in L^6\), \(G\in H^1\), and \(W\notin L^2\).

The pointwise profile enstrophy identity under these tails is recorded in
[POINTWISE_ENSTROPHY_AND_SHARP_PEAK_THRESHOLD.md](POINTWISE_ENSTROPHY_AND_SHARP_PEAK_THRESHOLD.md):
\[
\frac12 Z'(s)+\nu D(s)+\frac14Z(s)
=\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy. \tag{1}
\]
## 2. Cubic strain control and a \(\dot H^1\) zero-slice lemma

The Betchov identity gives, on each spatial slice,
\[
\int\Omega\cdot S\Omega
=-\frac43\int\operatorname{tr}(S^3).
\]
Using the sharp trace-free symmetric-matrix inequality and the
double-half-norm Sobolev estimate from
[BETCHOV_DOUBLE_HALF_NORM_TIME_SUPREMUM_REFINEMENT.md](BETCHOV_DOUBLE_HALF_NORM_TIME_SUPREMUM_REFINEMENT.md),
\[
\left|\int\Omega\cdot S\Omega\right|
\le \frac4{3\sqrt6}\int|S|_F^3
\le a\,X^{3/2}Y^{3/2}
=a\,Z^{3/4}D^{3/4}, \tag{2}
\]
where
\[
a=\frac{C_S^{3/2}}{3\sqrt3}
=\frac{2}{3^{9/4}\pi},\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Combining (1) and (2),
\[
\frac12Z'+\nu D+\frac14Z
\le a Z^{3/4}D^{3/4}. \tag{3}
\]

Weighted Young with conjugate exponents \(4/3\) and \(4\) gives
\[
aZ^{3/4}D^{3/4}
\le \nu D+\frac{27a^4}{256\nu^3}Z^3.
\]
Since \(a^4=16/(3^9\pi^4)\), (3) implies the explicit differential inequality
\[
\boxed{\quad
Z'(s)+\frac12Z(s)
\le\frac{Z(s)^3}{5832\,\pi^4\nu^3}.
\quad} \tag{4}
\]

**Zero-slice consequence.** If \(Z(s_0)=0\), local boundedness \(Z\le M\)
on a compact forward interval and (4) give
\[
Z'\le \frac{M^2}{5832\pi^4\nu^3}Z.
\]
Gronwall therefore forces \(Z\equiv0\) on that interval. Iteration gives
\(G=0\) for all later \(s\); \(W\) is spatially constant, and \(W\in L^6\)
forces that constant to be zero. Recurrence then extends the zero profile
to every similarity phase.

This is a \(\dot H^1\)-based zero-slice argument: it does not use
\(\|W\|_2<\infty\), and therefore covers the \(1/|y|\) velocity tail.

## 3. The minimum-phase argument upgrades the peak floor to a uniform floor

For a nonzero recurrent profile, the zero-slice consequence shows
\(Z(s)>0\) at every phase. Continuity and periodicity give a phase \(s_m\)
where \(Z\) attains its minimum, with \(Z'(s_m)=0\). At this phase (1)--(2)
reduce to
\[
\nu Y_m^2+\frac14X_m^2
\le a X_m^{3/2}Y_m^{3/2}, \tag{5}
\]
where \(X_m=X(s_m)\), \(Y_m=Y(s_m)\). Also \(Y_m>0\): otherwise
\(\nabla^2W(s_m)=0\), and the \(L^2\) condition on \(G\) forces \(G=0\).

Put \(q=Y_m/X_m>0\). Dividing (5) by \(X_m^2\) and rearranging yields
\[
X_m\ge a^{-1}\left(\nu q^{1/2}+\frac14q^{-3/2}\right). \tag{6}
\]
The scalar minimum is
\[
\inf_{q>0}\left(\nu q^{1/2}+\frac14q^{-3/2}\right)
=\left(\frac{4\nu}{3}\right)^{3/4},
\quad q^2=\frac{3}{4\nu}.
\]
Since \(a^{-1}=3^{9/4}\pi/2\), this proves
\[
X_m\ge3\sqrt6\,\pi\,\nu^{3/4}.
\]
As \(s_m\) is a global minimum over one complete recurrence period, the
new conclusion is
\[
\boxed{\quad
\inf_{s\in\mathbb R}\|\nabla W(s)\|_2
\ge3\sqrt6\,\pi\,\nu^{3/4}.
\quad} \tag{7}
\]
This is stronger than the earlier peak statement
\(\sup_sX(s)\ge3\sqrt6\pi\nu^{3/4}\): the same constant is now a
**full-period lower envelope**, not merely a peak lower bound.

The same inequality also gives two additional bounds at the minimum phase:
\[
Y_m\ge a^{-1}\inf_{q>0}
\left(\nu q^{3/2}+\frac14q^{-1/2}\right)
=\frac{3\sqrt6\,\pi}{2}\nu^{1/4}, \tag{8}
\]
and, multiplying the \(X_m\) and \(Y_m\) inequalities before minimizing,
\[
\boxed{\quad
X_mY_m\ge a^{-2}\nu
=\frac{81\sqrt3\,\pi^2}{4}\nu.
\quad} \tag{9}
\]
The separate scalar minimizers in (6) and (8) differ; simultaneous
equality in (7)--(9) is not asserted.

## 4. Consequence for a globally tracked blow-up profile

Suppose a rescaled solution has the form \(U(s)=W(s)+E(s)\) and the
global \(\dot H^1\) tracking error satisfies
\[
\|\nabla E(s)\|_2\longrightarrow0\qquad(s\to\infty).
\]
By (7), for all sufficiently large \(s\),
\[
\|\nabla U(s)\|_2
\ge \|\nabla W(s)\|_2-\|\nabla E(s)\|_2
\ge \frac{3\sqrt6\,\pi}{2}\nu^{3/4}.
\]
With \(\tau=T-t\), the three-dimensional similarity scaling is
\[
\|\nabla_xu(t)\|_2=\tau^{-1/4}\|\nabla_yU(s)\|_2.
\]
Hence the tracking hypothesis yields the all-times-near-\(T\) lower bound
\[
\boxed{\quad
\|\nabla_xu(t)\|_2
\ge\frac{3\sqrt6\,\pi}{2}\nu^{3/4}(T-t)^{-1/4}
\quad} \tag{10}
\]
for every sufficiently late \(t<T\), not just along a sequence. If the
periodic profile has finite \(X_*=\sup_sX(s)\) and the tracking error is
bounded, the reverse triangle inequality also supplies the matching
upper rate \(O((T-t)^{-1/4})\).

## 5. What this does and does not establish

- It upgrades a peak-enstrophy obstruction to a uniform-in-phase lower bound.
- It removes the \(L^2\)-velocity assumption from the zero-slice step, so the argument is compatible with the critical \(W=O(|y|^{-1})\) tail.
- It supplies an explicit coefficient for the global \(\dot H^1\)-tracking blow-up lower bound.
- It remains conditional on a smooth recurrent profile, the stated tail/cutoff hypotheses, and global \(\dot H^1\) tracking.
- It does not construct the profile, validate a numerical certificate, prove stability, or by itself establish Navier–Stokes blow-up.

Related results:
- [BETCHOV_TALENTI_EXPLICIT_PEAK_ENSTROPHY_FLOOR.md](BETCHOV_TALENTI_EXPLICIT_PEAK_ENSTROPHY_FLOOR.md)
- [DSS_ZERO_SLICE_RIGIDITY.md](DSS_ZERO_SLICE_RIGIDITY.md)
- [SELF_SIMILAR_DOT_H1_TRACKING_CRITERION.md](SELF_SIMILAR_DOT_H1_TRACKING_CRITERION.md)

## 6. Reproducibility

Run:
\`\`\`sh
python3 -B research/check_betchov_uniform_phase_enstrophy_floor.py
\`\`\`
The companion checks the exact constants, Young coefficient, scalar
minimizers, and similarity scaling. It does not prove the PDE identities
or the analytic cutoff limits.
