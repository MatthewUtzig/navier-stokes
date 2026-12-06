# Quantitative rate for uniform Hilbert-scale tails

**Date:** 2026-12-06
**Status:** rigorous conditional lemma; quantitative strengthening of the projection-independent Hilbert-tail bridge. It is not a profile-existence result or a Navier–Stokes blow-up proof.

## Theorem

Let (V\hookrightarrow H\hookrightarrow V') be a Hilbert triple with
[
\|v\|_H^2\le \|v\|_V\|v\|_{V'}.
]
Let (G:[0,P]\to V) satisfy
[
\sup_{t\in[0,P]}\|G(t)\|_V\le K,
\qquad
\|\partial_tG\|_{L^\infty(0,P;V')}\le M.
]
Let (Q_R:H\to H) be contractions and set
[
E_R=\int_0^P\|Q_RG(t)\|_H^2\,dt.
]
Define
[
H_0=2K\sqrt{2KM}.
]
If (H_0>0) and
[
E_R\le \frac{H_0P^{3/2}}{2\sqrt2},
]
then
[
\boxed{
\sup_{t\in[0,P]}\|Q_RG(t)\|_H^2
\le (8H_0^2E_R)^{1/3}.
}
]
If (H_0=0), then (G) is constant in (H) (or identically zero when (K=0)), and
[
\sup_t\|Q_RG(t)\|_H^2=E_R/P.
]

In particular, if (E_R\to0), the uniform tail converges to zero with the explicit cubic-root modulus above once (R) is sufficiently large.

## Proof

For (s,t\in[0,P]), the derivative bound gives
[
\|G(t)-G(s)\|_{V'}\le M|t-s|,
\qquad
\|G(t)-G(s)\|_V\le2K.
]
Hilbert-scale interpolation yields
[
\|G(t)-G(s)\|_H
\le\sqrt{2KM}\,|t-s|^{1/2}.
]
Put (f_R(t)=\|Q_RG(t)\|_H^2). Since (Q_R) is a contraction on (H) and (\|G(t)\|_H\le K),
[
\begin{aligned}
|f_R(t)-f_R(s)|
&\le(\|Q_RG(t)\|_H+\|Q_RG(s)\|_H)
  \|Q_R(G(t)-G(s))\|_H\\
&\le2K\sqrt{2KM}\,|t-s|^{1/2}
=H_0|t-s|^{1/2}.
\end{aligned}
]
Continuity gives a maximizer (t_0\) and (m_R=f_R(t_0)=\sup_t f_R(t)).

If (m_R>H_0\sqrt{2P}), then for every (t) with
(|t-t_0|\le P/2),
[
f_R(t)\ge m_R-H_0\sqrt{P/2}>m_R/2.
]
The intersection of this interval with ([0,P]) has measure at least (P/2), so
[
E_R\ge m_RP/4>H_0P^{3/2}/(2\sqrt2),
]
contradicting the theorem's smallness assumption. Hence
(m_R\le H_0\sqrt{2P}).

Set (\delta=m_R^2/(4H_0^2)\le P/2). On
([t_0-\delta,t_0+\delta]\cap[0,P]), the Hölder estimate gives
(f_R(t)\ge m_R/2). This intersection has measure at least (\delta).
Therefore
[
E_R\ge\frac{m_R}{2}\delta
=\frac{m_R^3}{8H_0^2},
]
which proves the bound.

If (M=0), the derivative vanishes in (V'); the continuous (H)-representative is constant. If (K=0), (G=0). This proves the degenerate case.

## Navier–Stokes / DSS use

For a profile vorticity (G=\Omega=\nabla\times W), take
(V=H^1(\mathbb R^3)), (H=L^2(\mathbb R^3)), and
(V'=H^{-1}(\mathbb R^3)). The profile-specific derivative estimate must include
[
\nabla\times(\mathcal LW)=\tfrac12(y\cdot\nabla+2)\Omega.
]
Under the previously recorded assumptions that control
\(\Omega\) in (L^\infty_sH^1_y\) and
\(\mathcal LW\) in (L^\infty_sL^2_y\), the theorem upgrades integrated
spatial vorticity-tail decay to an explicit uniform-in-phase rate.

For (Q_R=\mathbf1_{\{|y|>R\}}), the integrated tail (E_R\to0) follows
from dominated convergence. Thus the uniform tail squared is
(O(E_R^{1/3})), with the explicit constant above.

## Scope

This is a quantitative compactness lemma. It does not produce an explicit
rate in (R) unless an explicit bound for (E_R) is separately known.
It does not establish a critical velocity (L^3) estimate, pressure closure,
profile existence, or finite-time blow-up. The DSS dilation term may not be
omitted from the (H^{-1}) derivative estimate.
