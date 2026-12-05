# Quantitative transfer of DSS critical-tail mass to physical L3 growth

**Date:** 2026-12-05
**Status:** conditional quantitative corollary; not a profile construction or independent blow-up proof.

**Depends on:**
- `DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md` for the period-averaged profile-tail lower bound.
- `NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md` for the fixed-radius profile-to-solution comparison principle.
- Alpöge–Buckmaster, Theorem 1.1, equation (1.6), for exponential similarity-variable stability.

## 1. Purpose

The period-averaged tail theorem proves logarithmically divergent strong-L3 mass for the infinite-energy DSS profile. The physical construction, however, uses a finite-energy localized solution that is close to the profile only in the homogeneous H1 norm. The embedding H1-dot into L6 does not control global L3 on an infinite-measure domain.

This note makes the comparison on a finite annulus whose radius grows with similarity time. The radius grows exponentially, while the profile-to-solution L6 error decays exponentially. Choosing the radius-growth exponent below twice the stability exponent makes the error vanish and yields a quantitative physical L3 lower bound.

## 2. Hypotheses

Normalize the blow-up time to T=1. Let W(s,y) be a smooth profile with period P>0 up to a fixed orthogonal map Q:
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume, for |y|≥R_*≥1,
\[
|W(s,y)|\le C_W |y|^{-1}
\]
uniformly in s.

Assume the period-averaged critical-tail estimate established in
DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md:
\[
\int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
\ge K\log\frac{R}{R_*},
\qquad R\ge R_*,
\tag{1}
\]
with K>0. In that result,
\[
K=K_{P,L}:=\frac{L^{3/2}}{4\sqrt{2\pi P}},
\]
where L>0 is the period-averaged spherical energy-trace limit.

Let u(t,x) be the localized whole-space solution and define its similarity rescaling U by
\[
u(t,x)=(1-t)^{-1/2}
U\!\left(s,\frac{x-x_0}{\sqrt{1-t}}\right),
\qquad s=-\log(1-t).
\tag{2}
\]
Assume the profile-to-solution stability estimate
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\le C_e e^{-\kappa s},
\qquad s\ge s_0,
\tag{3}
\]
for some C_e>0 and κ>0.

For the Alpöge–Buckmaster stability estimate, equation (1.6) gives
\[
\|\nabla_x(u-u^*)\|_2
\le C(1-t)^{\kappa-1/4}.
\]
Parabolic rescaling gives
\[
\|\nabla_y(U-W)\|_2\le C e^{-\kappa s};
\]
the three-dimensional Sobolev inequality then yields (3), with C_e equal to the Sobolev constant times C. The exponent in (3) is therefore the similarity-variable form of the paper's stated stability estimate, not an additional decay assumption.

## 3. Quantitative phase-set lemma

For R≥R_*, define
\[
f_R(s)^3
:=\int_{R_*<|y|<R}|W(s,y)|^3\,dy.
\]
The pointwise tail bound gives
\[
f_R(s)^3
\le 4\pi C_W^3\log\frac{R}{R_*}.
\tag{4}
\]
The profile is smooth on each compact annulus, so f_R is continuous in s. By (1),
\[
\int_0^P f_R(s)^3\,ds
\ge K\log\frac{R}{R_*}.
\tag{5}
\]

Set
\[
E_R:=
\left\{s\in[0,P]:
f_R(s)^3>
\frac{K}{4P}\log\frac{R}{R_*}
\right\}.
\]
On the complement, f_R^3 is at most the threshold; on E_R use (4). Hence
\[
\begin{aligned}
K\log\frac{R}{R_*}
&\le \int_0^P f_R^3\,ds\\
&\le \frac K4\log\frac{R}{R_*}
+4\pi C_W^3\log\frac{R}{R_*}\,|E_R|.
\end{aligned}
\]
Canceling the positive logarithm gives the uniform phase-measure bound
\[
\boxed{
|E_R|\ge \delta_0:=
\frac{3K}{16\pi C_W^3}>0.
}
\tag{6}
\]
Thus a positive fraction of each profile period carries a large truncated L3 norm. The hypotheses themselves imply K≤4πP C_W^3, so δ_0≤3P/4, as required for consistency.

## 4. Growing annuli and the stability error

Choose any
\[
0<a<2\kappa
\]
and, for each positive integer n, set
\[
R_n=R_*e^{a nP}.
\]
Then
\[
\log(R_n/R_*)=a nP.
\]
Define E_n=E_{R_n}. Equations (4)–(6) imply
\[
|E_n|\ge\delta_0,
\qquad
\|W(s)\|_{L^3(A_n)}
>
\left(\frac{Kan}{4}\right)^{1/3}
\quad(s\in E_n),
\tag{7}
\]
where A_n={y:R_*<|y|<R_n}.

The DSS relation and orthogonal invariance of the centered annulus give
\[
\|W(s+nP)\|_{L^3(A_n)}
=\|W(s)\|_{L^3(A_n)}.
\tag{8}
\]
For s∈E_n+nP, the annular volume is at most (4π/3)R_n^3. Hölder's inequality and (3) give
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^3(A_n)}
&\le |A_n|^{1/6}\|U(s)-W(s)\|_6\\
&\le C_e(4\pi/3)^{1/6}R_n^{1/2}e^{-\kappa s}\\
&\le C_*e^{-(\kappa-a/2)nP},
\end{aligned}
\tag{9}
\]
where C_*:=C_e(4π/3)^{1/6}R_*^{1/2}. Since a<2κ, the final expression decays exponentially in n. It is therefore at most one half of (Kan/4)^(1/3) for every sufficiently large n.

Combining (7)–(9), for all n≥n_0 and all s∈E_n+nP,
\[
\boxed{
\|U(s)\|_{L^3(A_n)}
\ge \frac12\left(\frac{Kan}{4}\right)^{1/3}.
}
\tag{10}
\]

## 5. Transfer to the physical velocity

The L3 norm is invariant under the three-dimensional Navier–Stokes similarity scaling:
\[
\left\|(1-t)^{-1/2}U
\left(s,\frac{\cdot-x_0}{\sqrt{1-t}}\right)
\right\|_{L^3_x}
=\|U(s)\|_{L^3_y}.
\]
In particular, the physical annulus
x_0+sqrt(1-t) A_n has exactly the same L3 norm as U on A_n. Thus (10) implies
\[
\boxed{
\|u(t(s))\|_{L^3_x}
\ge \frac12\left(\frac{Kan}{4}\right)^{1/3}
\quad
\text{for }s\in E_n+nP.
}
\tag{11}
\]

The set E_n+nP has similarity-time measure at least δ_0 in every period [nP,(n+1)P]. Since dt/ds=e^{-s}, its image in physical time has measure at least
\[
\delta_0 e^{-(n+1)P}.
\tag{12}
\]
Consequently,
\[
\boxed{
\operatorname*{ess\,sup}_{s\in[nP,(n+1)P]}
\|u(t(s))\|_{L^3_x}
\ge \frac12\left(\frac{Kan}{4}\right)^{1/3}
\quad(n\ge n_0).
}
\tag{13}
\]
Equivalently, the essential supremum over successive similarity-time periods grows at least like n^(1/3), or like |log(1-t)|^(1/3) along a positive-measure subset of each period.

This is not a pointwise-in-time lower bound and does not assert monotone growth. The high-norm set may vary from period to period.

## 6. Explicit constants

The certified inputs needed for the quantitative conclusion are:
- P: the DSS similarity period;
- L: the positive period-averaged spherical trace limit;
- C_W: the uniform r^-1 profile envelope;
- κ and C_e: the profile-to-solution stability constants;
- R_*: the radius from which the trace lower bound is valid.

The lower-tail coefficient and phase measure are
\[
K=\frac{L^{3/2}}{4\sqrt{2\pi P}},
\qquad
\delta_0=\frac{3L^{3/2}}
{64\pi C_W^3\sqrt{2\pi P}}.
\]
For any 0<a<2κ, the physical L3 lower bound is
\[
\frac12
\left(
\frac{a n L^{3/2}}{16\sqrt{2\pi P}}
\right)^{1/3}.
\]
The radius-growth exponent a can be chosen to optimize this coefficient subject to the exponential error margin; taking a close to 2κ improves the lower bound but slows the point at which the error is absorbed.

## 7. Scope and proof obligations

This result is conditional on the profile-level trace theorem and the profile-to-solution stability estimate. It does not:
1. reproduce or independently verify the missing numerical profile certificate;
2. establish the positive trace limit L or the strong-profile pressure-decay hypotheses;
3. prove the existence of the DSS profile;
4. prove the profile-to-solution stability theorem independently;
5. replace the analytical proof of the unforced blow-up construction.

It does provide a quantitative critical-norm consequence of those inputs. In particular, it closes the specific fixed-ball limitation of an L6 perturbation estimate by choosing the comparison annulus to grow slowly enough relative to the exponential similarity-time stability.

## 8. Next certificate-facing task

Extract rigorous interval enclosures for P, L, C_W, κ and C_e from the actual profile construction and stability theorem. Then compute an outward-rounded n_0 satisfying
\[
C_*e^{-(\kappa-a/2)nP}
\le \frac12\left(\frac{Kan}{4}\right)^{1/3}
\]
for all n≥n_0. The present repository does not contain the numerical profile certificate, so no numerical value of n_0 is claimed.

A certificate-independent algebraic reduction is now implemented in `dss_l3_transfer_n0.py`. Set \(\beta=\kappa-a/2>0\). Cubing the desired inequality gives
\[
32C_*^3\le Ka n\,e^{3\beta nP}.
\]
Using \(e^x\ge 1+x\) for \(x\ge0\), it is sufficient that
\[
32C_*^3\le Ka n(1+3\beta nP).
\]
The right-hand side is increasing for positive inputs, so an exact-rational search returns the least integer satisfying this sufficient condition, and the inequality then holds for every larger integer. Run `python3 -B research/test_dss_l3_transfer_n0.py`; these tests validate the rational cutoff logic only. A numerical \(n_0\) still requires actual certified values of \(C_*,K,a,\beta,P\), which are not currently available.
