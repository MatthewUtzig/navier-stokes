# DSS H1 perturbation estimate and critical Serrin closure

**Date:** 6 December 2026  
**Scope:** Unforced three-dimensional Navier–Stokes on \(\mathbb R^3\)  
**Status:** Conditional H1 estimate derived; profile-specific smallness is unverified

## 1. Objective

The L2 perturbation identity gives a useful stability target, but the critical Serrin transfer needed for smooth-data localization requires decay strong enough to control a spacetime norm. This note derives an H1 estimate for the full nonlinear perturbation equation and identifies a sufficient small-error condition that yields decay in the critical pair \((q,r)=(4,6)\).

The result is conditional. It does not establish that the proposed DSS profile has the derivative bounds or smallness required below.

## 2. Perturbation equation

Use \(\tau=T-t\), \(s=-\log\tau\), and \(y=x/\sqrt\tau\). Let \(W\) be a smooth divergence-free solution of the unforced rescaled Navier–Stokes equation and write \(U=W+E\). With \(q=P_U-P_W\),
\[
\partial_s E=\Delta E-\frac12 y\cdot\nabla E-\frac12 E
 -(W\cdot\nabla)E-(E\cdot\nabla)W
 -(E\cdot\nabla)E-\nabla q,
\qquad \nabla\cdot E=0.
\]
Assume sufficient smoothness, decay, and integrability for the integrations by parts below. In particular, take \(E\in H^2(\mathbb R^3)\), \(\nabla W\in L^\infty\), and \(\nabla^2W\in L^3\) at the times under consideration.

## 3. Exact H1 identity

Set \(X(s)=\|\nabla E(s)\|_2^2\) and \(Y(s)=\|\Delta E(s)\|_2^2\). Taking the inner product of the differentiated perturbation equation with \(\nabla E\) gives
\[
\frac12 X'(s)+Y(s)
=\frac{d-4}{4}X(s)-I_1-I_{2a}-I_{2b}-I_3,
\]
where repeated indices are summed and
\[
\begin{aligned}
I_1&=\int \partial_kE_i\,\partial_kW_j\,\partial_jE_i\,dy,\\
I_{2a}&=\int \partial_kE_i\,\partial_kE_j\,\partial_jW_i\,dy,\\
I_{2b}&=\int \partial_kE_i\,E_j\,\partial_{kj}W_i\,dy,\\
I_3&=\int \partial_kE_i\,\partial_kE_j\,\partial_jE_i\,dy.
\end{aligned}
\]
The similarity drift and amplitude terms combine to \((d-4)/4\): differentiating \(-y\cdot\nabla E/2\) contributes the commutator term \(-\nabla E/2\), and the explicit \(-E/2\) contributes another \(-\nabla E/2\). Integration by parts in the drift then contributes \(d/4\) to the H1 energy.

The transport pieces \(W\cdot\nabla(\nabla E)\) and \(E\cdot\nabla(\nabla E)\) vanish because both fields are divergence-free. The pressure term vanishes after integration by parts using \(\nabla\cdot E=0\). Unlike the L2 identity, the nonlinear term leaves the cubic form \(I_3\).

## 4. Three-dimensional bounds

In \(\mathbb R^3\), Hölder and Sobolev give
\[
|I_1|+|I_{2a}|
\le C\|\nabla W\|_\infty X,
\]
and
\[
|I_{2b}|
\le C\|\nabla^2W\|_3\|E\|_6\|\nabla E\|_2
\le C\|\nabla^2W\|_3 X.
\]
For the cubic term, Gagliardo–Nirenberg and the Fourier estimate
\(\|\nabla^2E\|_2\le C\|\Delta E\|_2\) yield
\[
\begin{aligned}
|I_3|
&\le C\|\nabla E\|_3\|\nabla E\|_2^2\\
&\le C\|\nabla E\|_2^{5/2}\|\Delta E\|_2^{1/2}
 = C X^{5/4}Y^{1/4}\\
&\le \varepsilon Y+C_\varepsilon X^{5/3},
\end{aligned}
\]
for every \(\varepsilon>0\), by Young's inequality with conjugate exponents \(4\) and \(4/3\).

Combining these bounds with \((d-4)/4=-1/4\) in three dimensions gives
\[
\boxed{
\frac12X'+(1-\varepsilon)Y+\frac14X
\le C\big(\|\nabla W\|_\infty+\|\nabla^2W\|_3\big)X
   +C_\varepsilon X^{5/3}.
}
\]
The constants depend only on the dimension and the chosen Sobolev/Young normalizations.

## 5. Conditional small-error decay

Suppose uniformly in similarity time
\[
M:=\sup_s\big(\|\nabla W(s)\|_\infty+\|\nabla^2W(s)\|_3\big)<\infty.
\]
If there are \(\delta>0\), \(\varepsilon\in(0,1)\), and a bootstrap threshold \(X_*\) such that
\[
CM+C_\varepsilon X_*^{2/3}\le\frac14-\delta,
\]
then any solution that starts with \(X(s_0)\le X_*\) and remains in the bootstrap region satisfies
\[
\frac12X'+(1-\varepsilon)Y+\delta X\le0,
\qquad
X(s)\le X(s_0)e^{-2\delta(s-s_0)}.
\]
This is a sufficient small-profile/small-error criterion, not a necessary condition. If the actual profile does not make \(M\) small enough, this rough estimate is inconclusive and must be replaced by a sharper spectral or weighted coercivity argument.

## 6. Critical Serrin tail consequence

The pair \((q,r)=(4,6)\) is critical in three dimensions:
\[
\frac2q+\frac3r=\frac24+\frac36=1.
\]
If the H1 bootstrap above closes, Sobolev gives
\[
\|E(s)\|_6\le C\|\nabla E(s)\|_2
\le C X(s_0)^{1/2}e^{-\delta(s-s_0)}.
\]
For any fixed similarity-period length \(P>0\),
\[
\|E\|_{L^4_sL^6_y([s_n,s_n+P])}
\le C P^{1/4}X(s_0)^{1/2}e^{-\delta(s_n-s_0)}
\longrightarrow0.
\]
Thus the conditional H1 estimate supplies the vanishing critical Serrin error on successive logarithmic slabs. Under the usual similarity scaling, this is also the vanishing physical critical norm on the corresponding intervals approaching \(T\).

This directly addresses the small-error condition needed by a critical Serrin transfer argument for the \((4,6)\) pair. It does not automatically give higher spatial exponents such as \(r=8\); those require additional regularity.

## 7. Dimension threshold

The exact H1 similarity coefficient is \((d-4)/4\):
| Dimension | H1 coefficient |
|---:|---:|
| 3 | \(-1/4\) |
| 4 | 0 |
| 5 | \(1/4\) |

The three-dimensional sign is favorable: the similarity drift supplies a quarter-unit of H1 damping before the profile and nonlinear terms are estimated. Dimension four is the threshold for this particular H1 energy identity.

## 8. Verification obligations and limitations

1. The bounds require uniform control of \(\nabla W\) in \(L^\infty\) and \(\nabla^2W\) in \(L^3\). These must be proved for the actual DSS profile, including spatial tails.
2. The smallness threshold may be too restrictive for the claimed profile. Failure of this sufficient condition does not imply instability.
3. The estimate is for the unforced whole-space problem. The periodic problem needs a separate moving-rescaled-cell treatment; it is not silently included.
4. A numerical or interval certificate of sampled derivative bounds is insufficient without analytic tail and time-interpolation errors.
5. The estimate is a stability route, not a blowup proof. The profile construction, spectral modes, localization, and smooth initial-data argument remain independent obligations.

**Next experiment:** obtain a reproducible profile representation, bound \(M\) with analytic tail control, and test whether the inequality closes for any nontrivial neighborhood of the proposed profile. If the crude \(L^\infty\times L^3\) bound is too large, retain the exact trilinear forms \(I_1,I_{2a},I_{2b}\) and seek cancellations or a weighted spectral estimate instead of discarding their structure.
