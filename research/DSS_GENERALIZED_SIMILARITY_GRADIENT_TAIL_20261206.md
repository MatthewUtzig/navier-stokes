# Generalized similarity-gradient tails and physical H1 growth

**Date:** 2026-12-06  
**Status:** exact conditional scaling lemma; not a profile construction or a Navier–Stokes blow-up theorem.

## Statement

Let \(\tau=T-t\), \(y=x/\sqrt{\tau}\), \(s=-\log\tau\), and
\[
u(x,t)=\tau^{-1/2}U(y,s).
\]
Suppose that for a fixed angular patch \(\Gamma\subset S^2\) of area \(m>0\), constants \(b,R_0,R_1>0\), and all sufficiently small \(\tau>0\),
\[
|\nabla_y U(y,s)|\ge b|y|^{-\beta}
\]
whenever \(R_0\le |y|\le R_1/\sqrt{\tau}\) and \(y/|y|\in\Gamma\), where \(\beta>0\).

Then the chain rule gives
\[
|\nabla_xu(r\theta,t)|
\ge b\,\tau^{\beta/2-1}r^{-\beta}
\]
on \(R_0\sqrt{\tau}\le r\le R_1\), \(\theta\in\Gamma\). Consequently,
\[
\|\nabla u(t)\|_2^2
\ge b^2m\,\tau^{\beta-2}
\int_{R_0\sqrt{\tau}}^{R_1}r^{2-2\beta}\,dr.
\]

The exact integral is
\[
I_\beta(\tau)=
\begin{cases}
\displaystyle
\frac{R_1^{3-2\beta}-(R_0\sqrt{\tau})^{3-2\beta}}{3-2\beta},
&\beta\ne\frac32,\\[1.2ex]
\displaystyle
\log\!\left(\frac{R_1}{R_0\sqrt{\tau}}\right),
&\beta=\frac32.
\end{cases}
\]

## Three asymptotic regimes

1. **\(0<\beta<3/2\).** The radial integral tends to a positive finite constant. Hence
   \[
   \|\nabla u(t)\|_2\gtrsim \tau^{\beta/2-1}.
   \]
   Since \(\beta/2-1<-1/4\), this is stronger than a \(\tau^{-1/4}\) lower bound.

2. **\(\beta=3/2\).** The integral grows logarithmically, giving
   \[
   \|\nabla u(t)\|_2\gtrsim
   \tau^{-1/4}\sqrt{\log(1/\tau)}
   \]
   up to constants depending on \(R_0,R_1\).

3. **\(\beta>3/2\).** The lower endpoint dominates:
   \[
   I_\beta(\tau)\asymp\tau^{(3-2\beta)/2}.
   \]
   Thus
   \[
   \|\nabla u(t)\|_2^2\gtrsim\tau^{-1/2},
   \qquad
   \|\nabla u(t)\|_2\gtrsim\tau^{-1/4}.
   \]

The transition at \(\beta=3/2\) is the radial integrability threshold for the squared similarity-gradient tail in three dimensions. In particular, the inverse-square tail \(\beta=2\) used in the existing conditional lemma is one member of the entire \(\beta>3/2\) regime, not an isolated exponent.

## Proof boundary

This is a conditional implication from a uniform pointwise lower bound on the **full matrix gradient** over a fixed positive-area angular patch and an expanding similarity annulus. A velocity-amplitude tail does not imply this derivative lower bound.

A Navier–Stokes application must still establish the profile equation, pressure compatibility, divergence-free matching, the uniform tail from an actual profile or validated certificate, and physical-solution tracking on the expanding annuli. Cutoff and nonlinear errors must also be controlled. No existence claim follows from this lemma.

## Reproducible exact-arithmetic check

Run:

\`python3 research/check_generalized_similarity_gradient_tail.py\`

The checker uses rational exponents to verify the three regimes and the transition values. It checks scaling algebra only; it does not solve the PDE or certify a profile.
