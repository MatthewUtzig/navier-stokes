# Periodic total-variation sharpening of the DSS enstrophy supremum bound

**Task:** NS-25
**Date:** 2026-12-05
**Evidence:** R1, with exact-rational regression checks for the scalar steps
**Scope:** Conditional necessary estimate for smooth periodic similarity profiles. It is not a profile construction or a finite-time blow-up theorem.

## 1. Setup and hypotheses

Let \(W(y,s)\) be a smooth, divergence-free backward-similarity profile on
\(\mathbb R^3\), periodic in similarity time \(s\) with period \(P>0\).
Write
\[
\Omega=\nabla\times W,\qquad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}).
\]
Define
\[
b(s)=\|\Omega(s)\|_2^2,\qquad
a(s)=\|\nabla\Omega(s)\|_2^2,
\]
\[
B=\frac1P\int_0^P b(s)\,ds,\qquad
A=\frac1P\int_0^P a(s)\,ds,\qquad
B_*=\max_{s\in[0,P]}b(s).
\]
Assume \(b\in W^{1,1}_{\rm per}(0,P)\), \(A,B,B_*<\infty\), and, for
the nontrivial profile case, \(A,B>0\). The global profile enstrophy identity
is assumed to hold before period averaging:
\[
\frac12 b'(s)
=\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy
-\nu a(s)-\frac14 b(s).
\tag{1}
\]
All spatial integrations by parts and Sobolev estimates below are assumed
justified by the profile regularity and decay.

Use the sharp homogeneous Sobolev constant in three dimensions,
\[
\|f\|_6\le C_S\|\nabla f\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\tag{2}
\]

## 2. Sharp periodic maximum-versus-mean estimate

For every absolutely continuous periodic scalar function \(b\),
\[
\boxed{\quad
B_* - B\le \frac12\int_0^P |b'(s)|\,ds.
\quad}
\tag{3}
\]
To prove this, extend \(b\) periodically. For any \(s\), choose a point
\(s_*\in[s,s+P]\) where \(b(s_*)=B_*\). Then
\[
B_*-b(s)=\int_s^{s_*}b'(r)\,dr
\le \int_0^P (b'(r))_+\,dr.
\]
Periodicity gives \(\int_0^P b'=0\), hence
\[
\int_0^P(b')_+\,ds=\frac12\int_0^P|b'|\,ds.
\]
Average the preceding pointwise bound over \(s\) to obtain (3).

The factor \(1/2\) is optimal among all periodic absolutely continuous
functions. A periodic piecewise-linear triangular spike of height one and
width tending to zero has total variation two, while its mean tends to zero;
therefore \((B_*-B)/\int|b'|\) tends to \(1/2\).

## 3. Sobolev control of the enstrophy derivative

For divergence-free decaying \(W\), Plancherel gives
\[
\|\nabla W\|_2=\|\Omega\|_2.
\]
The symmetric part satisfies \(\|S\|_2\le\|\nabla W\|_2\).
Interpolation and (2) yield
\[
\|\Omega\|_4^2
\le \|\Omega\|_2^{1/2}\|\Omega\|_6^{3/2}
\le C_S^{3/2}\|\Omega\|_2^{1/2}
                    \|\nabla\Omega\|_2^{3/2}.
\]
Consequently,
\[
\left|\int\Omega\cdot S\Omega\right|
\le \|S\|_2\|\Omega\|_4^2
\le C_S^{3/2}b(s)^{3/4}a(s)^{3/4}.
\tag{4}
\]
Combining (1) and (4),
\[
|b'(s)|
\le 2C_S^{3/2}b(s)^{3/4}a(s)^{3/4}
   +2\nu a(s)+\frac12b(s).
\tag{5}
\]
By Hölder in similarity time,
\[
\int_0^P b^{3/4}a^{3/4}\,ds
\le \left(\int_0^P b^3\,ds\right)^{1/4}
     \left(\int_0^P a\,ds\right)^{3/4}
\le P B_*^{3/4}A^{3/4}.
\tag{6}
\]

## 4. Improved peak-enstrophy bound

Integrating (5), using (6), and applying the sharp periodic estimate (3),
\[
\begin{aligned}
B_*
&\le B+\frac12\int_0^P|b'(s)|\,ds\\
&\le \left(1+\frac P4\right)B+\nu PA
   +C_S^{3/2}P B_*^{3/4}A^{3/4}.
\end{aligned}
\tag{7}
\]
For \(q,t\ge0\), the exact Young inequality
\[
qt^3\le\frac12t^4+\frac{27}{32}q^4
\tag{8}
\]
follows from the factorization
\[
\frac12t^4-qt^3+\frac{27}{32}q^4
=\frac{(2t-3q)^2(4t^2+4qt+3q^2)}{32}\ge0.
\]
In (7), take \(t=B_*^{1/4}\) and
\(q=C_S^{3/2}P A^{3/4}\). Absorbing \(B_*/2\) gives
\[
\boxed{\quad
B_*\le
\left(2+\frac P2\right)B+2\nu PA
+\frac{27}{16}C_S^6P^4A^3.
\quad}
\tag{9}
\]
Since
\[
C_S^6=\frac{16}{27\pi^4},
\]
the bound has the simpler exact form
\[
\boxed{\quad
B_*\le
\left(2+\frac P2\right)B+2\nu PA
+\frac{P^4A^3}{\pi^4}.
\quad}
\tag{10}
\]

For comparison, using only \(B_*\le B+\int|b'|\) in the same
calculation gives the coarser estimate
\[
B_*\le(2+P)B+4\nu PA+\frac{16P^4A^3}{\pi^4}.
\tag{11}
\]
The old right-hand side minus the new one is exactly
\[
\frac P2B+2\nu PA+\frac{15P^4A^3}{\pi^4}>0
\]
for \(P,\nu,A,B>0\). Thus (10) is a strict coefficient improvement under
the same hypotheses; in particular, the cubic term is smaller by a factor
of sixteen.

## 5. Improved necessary profile constraint

Averaging (4) and using Hölder in time gives
\[
\nu A+\frac14B
=\overline{\int\Omega\cdot S\Omega}
\le C_S^{3/2}\,\overline{b^{3/4}a^{3/4}}
\le C_S^{3/2}B_*^{3/4}A^{3/4}.
\]
Raise to the power \(4/3\), then substitute (10):
\[
\boxed{\quad
\left(\nu A+\frac14B\right)^{4/3}
\le C_S^2 A
\left[
\left(2+\frac P2\right)B
+2\nu PA+\frac{P^4A^3}{\pi^4}
\right].
\quad}
\tag{12}
\]
This is a stronger necessary algebraic constraint on a smooth periodic
profile than the corresponding estimate obtained from (11). It may be used
as a rejection test only when \(A\) and \(B\) are rigorously enclosed and
the profile hypotheses are independently established.

## 6. Reproducibility and limitations

Run:
    python3 -B research/check_ns24_periodic_enstrophy_variation.py

The companion checks the periodic maximum/mean inequality on exact-rational
piecewise-linear periodic data, its sharpness sequence, the exact Young
factorization, the Sobolev-constant simplification, and the strict comparison
with the earlier coefficient family.

The algebraic checks do **not** verify the analytic profile equation,
Sobolev hypotheses, whole-space integrations by parts, or existence of a
nonzero periodic profile. This result is a conditional R1 necessary estimate.
It does not prove a DSS profile exists, does not establish stability or
finite-energy initial-data reconstruction, and does not prove finite-time
blow-up. The next useful step is to combine (12) with an independent
profile-PDE upper bound for the same moments \(A,B\), not to iterate the
same enstrophy identity.
