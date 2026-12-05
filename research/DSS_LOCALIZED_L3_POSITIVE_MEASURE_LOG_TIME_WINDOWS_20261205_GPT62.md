# Positive-measure logarithmic-time windows for localized critical-L3 blow-up

**Date:** 2026-12-05
**Status:** conditional transfer theorem; it does not construct a DSS profile, verify a numerical certificate, or independently prove Navier-Stokes blow-up.

## 1. Hypotheses and notation

Let W(s,y) be a smooth backward discretely self-similar profile with period P>0 and orthogonal recurrence
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
Assume the Type-I bound and positive spherical-trace hypothesis used in
DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md. Under the stronger profile decay
class, the companion DSS_PRESSURE_GRADIENT_NOLOG_CANCELLATION_GPT62_20261205.md
derives the pressure-gradient tail needed by the radial energy-flux identity,
provided the stated second-derivative decay and canonical pressure normalization
hold. This closes that pressure-decay step but does not construct the profile.
With the constants b_3>0 and C_U>=b_3 defined there, put
\[
A_n(s)=\int_{R_*<|y|<R_*e^n}|W(s,y)|^3\,dy,\qquad
g_n(s)=A_n(s)/n.
\]
For every integer n>=1, the sphere-to-annulus estimate and Type-I bound give
\[
0\le g_n(s)\le C_U,\qquad
\frac1P\int_0^P g_n(s)\,ds\ge b_3.
\tag{1.1}
\]

Assume also that a finite-energy Navier-Stokes solution u, with blow-up
candidate time T, has rescaled field U satisfying the uniform similarity-time
stability estimate
\[
\|\nabla_y(U(s)-W(s))\|_{L^2(\mathbb R^3)}
\le C_{\rm stab}e^{-\kappa s},
\qquad s\ge s_0,\quad 0<\kappa<1/4.
\tag{1.2}
\]
Here
\[
s=\log\frac{T}{T-t},\quad
y=\frac{x-x_0}{\sqrt{T-t}},\quad
u(t,x)=(T-t)^{-1/2}U(s,y).
\]

## 2. Uniform positive measure at every annular scale

Fix 0<alpha<b_3 and define, for each n,
\[
E_{\alpha,n}=\{s\in[0,P):g_n(s)>\alpha\},\qquad
\delta_{\alpha,n}=|E_{\alpha,n}|/P.
\]
On the complement, g_n<=alpha; on E_{\alpha,n}, g_n<=C_U.
Using (1.1),
\[
b_3\le\frac1P\int_0^P g_n(s)\,ds
\le\alpha(1-\delta_{\alpha,n})+C_U\delta_{\alpha,n}.
\]
Therefore, for every n>=1,
\[
\boxed{\delta_{\alpha,n}\ge
\delta_\alpha:=\frac{b_3-\alpha}{C_U-\alpha}>0.}
\tag{2.1}
\]
This supplies a uniformly positive-measure set at each finite annular scale,
not merely a positive-measure set of phases with an infinite tail.

For s in E_{\alpha,n},
\[
\|W(s)\|_{L^3(A_n)}^3>\alpha n,\qquad
A_n=\{R_*<|y|<R_*e^n\}.
\tag{2.2}
\]

## 3. Quantitative finite-annulus tracking error

By homogeneous Sobolev and (1.2),
\[
\|U(s)-W(s)\|_{L^6}
\le C_{\rm Sob}C_{\rm stab}e^{-\kappa s}.
\]
Since
\[
|A_n|\le\frac{4\pi}{3}R_*^3e^{3n},
\]
Hölder on A_n gives
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s},
\tag{3.1}
\]
where
\[
C_{\rm ann}=C_{\rm Sob}C_{\rm stab}
\left(\frac{4\pi}{3}\right)^{1/6}R_*^{1/2}.
\]
The constant is independent of n and s.

## 4. Optimized phase-to-logarithmic-time transfer

The earlier synchronization choice s>=n/kappa made the annular error
exponentially small, but that is stronger than needed. The profile L3 norm
grows like n^(1/3), so a bounded annular error is already negligible.

For each sufficiently large n and s in [0,P), define
\[
k_n(s)=\left\lceil\frac{n/(2\kappa)-s}{P}\right\rceil,\qquad
\sigma_n(s)=s+k_n(s)P.
\]
Then
\[
\frac n{2\kappa}\le\sigma_n(s)<\frac n{2\kappa}+P.
\tag{4.1}
\]
For large n, k_n(s) is nonnegative. The map s -> sigma_n(s) is injective:
if two images agree, their original phases differ by an integer multiple of P,
but both phases lie in [0,P), so they are equal. The map is a translation
on at most two subintervals, hence preserves Lebesgue measure.

By orthogonal DSS recurrence, the annular L3 norm of W is invariant under
the shift by k_n(s)P. Combining (2.2), (3.1), and (4.1),
\[
\|U(\sigma_n(s))\|_{L^3(A_n)}
\ge(\alpha n)^{1/3}-C_{\rm ann}
\quad(s\in E_{\alpha,n}).
\tag{4.2}
\]
For every 0<epsilon<1, the constant error is eventually bounded by
\[
C_{\rm ann}
\le[1-(1-\epsilon)^{1/3}](\alpha n)^{1/3}.
\]
Thus, uniformly for all s in E_{\alpha,n}, for sufficiently large n,
\[
\|U(\sigma_n(s))\|_{L^3(A_n)}^3
\ge(1-\epsilon)\alpha n.
\tag{4.3}
\]
Critical Navier-Stokes scaling preserves the L3 norm, so (4.3) also holds
with U replaced by the physical solution u at the corresponding time.

Define
\[
G_{\alpha,n}=\sigma_n(E_{\alpha,n})
\subset[n/(2\kappa),n/(2\kappa)+P).
\]
The injective piecewise-translation property gives
\[
\boxed{|G_{\alpha,n}|=|E_{\alpha,n}|\ge\delta_\alpha P.}
\tag{4.4}
\]
Every similarity time in this set is therefore a good time for the localized
finite-energy solution, not merely for the infinite-energy profile.

## 5. Logarithmic lower bound on each good-time set

Let
\[
t(\sigma)=T(1-e^{-\sigma}),\qquad
\sigma=\log\frac{T}{T-t(\sigma)}.
\]
For every gamma with 0<gamma<2*alpha*kappa, choose epsilon sufficiently small
that gamma<2*(1-epsilon)*alpha*kappa. Since
\[
\frac{(1-\epsilon)\alpha n}{n/(2\kappa)+P}
\longrightarrow2(1-\epsilon)\alpha\kappa,
\]
there is N such that, for every n>=N and every sigma in G_{\alpha,n},
\[
\boxed{
\|u(t(\sigma))\|_{L^3(\mathbb R^3)}^3
\ge\gamma\log\frac{T}{T-t(\sigma)}.
}
\tag{5.1}
\]
Consequently every sufficiently large logarithmic-time window
\[
[n/(2\kappa),n/(2\kappa)+P)
\]
contains a measurable good-time subset of measure at least delta_alpha P.
The result is a positive-measure statement in logarithmic time; the good set
need not contain an interval.

In physical time, let
\[
I_n=[t(n/(2\kappa)),t(n/(2\kappa)+P)).
\]
Since dt/dsigma=T e^{-sigma}, (4.4) gives
\[
\boxed{
\frac{|t(G_{\alpha,n})|}{|I_n|}
\ge\frac{\delta_\alpha P}{e^P-1}>0.
}
\tag{5.2}
\]
Thus a fixed positive fraction of each corresponding physical-time window
is occupied by times satisfying (5.1), even though the windows shrink toward T.
A sharper fraction follows from monotone rearrangement: because e^(-sigma)
is decreasing, the smallest physical measure among sets of logarithmic measure
at least delta_alpha*P is attained by placing that set at the right edge of the
window. Hence
\[
\frac{|t(G_{\alpha,n})|}{|I_n|}
\ge\frac{e^{-(1-\\delta_\\alpha)P}-e^{-P}}{1-e^{-P}}.
\]
The simpler bound (5.2) is a weaker consequence of the same density estimate.

At every such good time, the physical annulus is
\[
\mathcal A_n(t)=\{x:R_*\sqrt{T-t}<|x-x_0|<R_*e^n\sqrt{T-t}\}.
\]
Because \(T-t=Te^{-\sigma}\) and \(\sigma\ge n/(2\kappa)\), its outer radius obeys
\[
r_{\rm out}\le R_*\sqrt T\exp\!\left[-\left(\frac1{4\kappa}-1\right)n\right]\longrightarrow0
\quad(\kappa<1/4).
\]
The L3 integral is scaling-invariant, so
\[
\int_{\mathcal A_n(t)}|u(t,x)|^3\,dx\ge(1-\epsilon)\alpha n.
\]
Moreover, \(n\le2\kappa\sigma\) on the selected window, so the outer radius
also satisfies the physical-time form
\[
r_{\rm out}\le R_*\sqrt T\left(\frac{T-t}{T}\right)^{1/2-2\kappa}.
\]
Hence the positive-measure good-time sets carry logarithmically growing L3 mass
inside balls centered at \(x_0\) with a power-law shrinking radius. This is a
local concentration statement, not merely divergence of the global L3 norm.

The same estimate yields a pointwise lower bound. If the solution is smooth
for t<T, then
\[
\|u(t)\|_{L^\infty}\ge
\left(\frac{3\gamma}{4\pi}\right)^{1/3}
\frac{\sigma^{1/3}}{r_{\rm out}(t)}.
\]
Writing \(\beta=1/2-2\kappa\in(0,1/2)\), the physical-radius bound gives, on
the same good-time sets,
\[
\|u(t)\|_{L^\infty}
\ge c_{\beta,\gamma,R_*,T}
(T-t)^{-\beta}
\left(\log\frac{T}{T-t}\right)^{1/3}.
\]
Since every \(\beta\in(0,1/2)\) corresponds to
\(\kappa=(1/2-\beta)/2\), this gives lower blow-up rates arbitrarily close
to the Type-I exponent 1/2 from below, on positive-measure time sets. In
particular, conditionally on the profile/stability hypotheses,
\[
\limsup_{t\uparrow T}(T-t)^\beta\|u(t)\|_{L^\infty}=+\infty
\qquad(0<\beta<1/2).
\]
The constant and good-time density depend on the chosen beta.

To obtain infinitely many disjoint windows, choose the integer spacing
\[
M=\lfloor2\kappa P\rfloor+1>2\kappa P,\qquad n_j=n_0+jM.
\]
Then the windows [n_j/(2kappa),n_j/(2kappa)+P) are disjoint and tend to infinity.
Their physical-time images are disjoint windows accumulating at T, each with
the positive-measure lower bound (5.2).

## 6. Improved coefficient and limitations

For every gamma<2*alpha*kappa, the localized solution has positive-measure
sets in infinitely many disjoint time windows approaching T on which
\[
\|u(t)\|_3^3\ge\gamma\log\frac{T}{T-t}.
\]
In particular,
\[
\limsup_{t\uparrow T}
\frac{\|u(t)\|_3^3}{\log(T/(T-t))}
\ge2\alpha\kappa.
\]
Taking the supremum over 0<alpha<b_3 and 0<kappa<1/4 gives the
conditional coefficient b_3/2. With the trace constant from the companion
phase-divergence note, this is
\[
\frac{b_3}{2}=\frac{L_{\rm trace}^{3/2}}{8\sqrt{2\pi}\,P^{3/2}}.
\]
There is also a coefficient-versus-density frontier. For fixed kappa and
any 0<gamma<2*kappa*b_3, choose alpha>gamma/(2*kappa). The logarithmic-time
good-set fraction is at least (b_3-alpha)/(C_U-alpha). Letting alpha decrease
toward gamma/(2*kappa), fractions arbitrarily close to
\[
\delta_\gamma(\kappa)=\frac{b_3-\gamma/(2\kappa)}{C_U-\gamma/(2\kappa)}
\]
are available. As kappa approaches 1/4, the frontier becomes
\[
0<\gamma<b_3/2,\qquad
\delta_\gamma\to\frac{b_3-2\gamma}{C_U-2\gamma}.
\]
Combining this with the sharp physical-time rearrangement gives a physical
window fraction arbitrarily close to
\((e^{\delta_\gamma P}-1)/(e^P-1)\).

The earlier b_3/4 bound is valid but uses the unnecessarily late
synchronization s>=n/kappa.

The factor two is optimal for this particular dot-H1-to-L6-to-annular-L3
estimate: the annulus contributes e^(n/2), while the stability error
contributes e^(-kappa*s). This does not establish optimality among all
possible localization or stability arguments.

This does not show that every time near T is good, nor does it establish
finite-p time-integrability conclusions.

The result remains conditional on:
1. the positive spherical trace and Type-I bounds for a nonzero DSS profile;
2. the exact profile recurrence;
3. the uniform dot-H1 stability estimate (1.2) for the localized solution;
4. the validity of the source profile-existence and stability theorem.

It does not verify the missing numerical certificate, its hash/serialization,
the Arb/FLINT computation, or the paper-to-Lean correspondence. It is not
an independent proof of the unforced blow-up claim.

## 7. Reproducibility

Run:
\[
\texttt{python3 -B research/check\_dss\_localized\_l3\_positive\_measure\_windows.py}
\]
The exact-rational checker validates the scalar measure extremizer, phase
shift window, disjoint-window spacing, constant-error absorption, and
logarithmic lower-bound algebra. It does not validate the PDE hypotheses
or the Sobolev estimate.

## 8. References

- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Theorem 1.1 and its similarity-time stability estimate (1.6); PDF linked from https://github.com/tristanbuckmaster/navier-stokes.
- DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md — spherical trace, Type-I annular mean, and per-scale phase measure.
- DSS_PRESSURE_GRADIENT_NOLOG_CANCELLATION_GPT62_20261205.md — canonical-pressure derivative-kernel cancellation under the stated second-derivative decay.
- DSS_PROFILE_TO_LOCALIZED_L3_OPTIMAL_LOG_COEFFICIENT.md — earlier conservative transfer, superseded in coefficient by this note.
