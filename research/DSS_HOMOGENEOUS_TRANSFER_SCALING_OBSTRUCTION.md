# Scaling obstruction for homogeneous Sobolev transfer improvements

**Date:** 2026-12-05  
**Status:** scaling lemma, not a no-go theorem for all Navier–Stokes structure.  
**Purpose:** determine whether weighted or higher-derivative Sobolev control alone can improve the \(b_3/2\) logarithmic coefficient.

## 1. Setup

Consider the drift-only similarity evolution
\[
E(s,y)=e^{-s/2}E_0(e^{-s/2}y),
\]
which captures the dilation part of the backward self-similar profile equation.

Let \(m=1+\sigma\) with \(0\le\sigma<1/2\), and consider the weighted homogeneous norm
\[
\|E\|_{\dot H^m_\delta}
:=\big\||y|^\delta D^mE\big\|_{L^2(\mathbb R^3)}.
\]

## 2. Drift scaling of the weighted norm

Differentiating the drift evolution gives
\[
D^mE(s,y)=e^{-(1+m)s/2}D^mE_0(e^{-s/2}y).
\]
With \(z=e^{-s/2}y\), the Jacobian contributes \(e^{3s/2}\) and the weight contributes \(e^{\delta s}\). Therefore
\[
\begin{aligned}
\|E(s)\|_{\dot H^m_\delta}^2
&=e^{-(1+m)s+\delta s+3s/2}
\|E_0\|_{\dot H^m_\delta}^2\\
&=e^{(\delta+1/2-m)s}
\|E_0\|_{\dot H^m_\delta}^2.
\end{aligned}
\]
For \(m=1+\sigma\), the natural drift decay rate is
\[
\boxed{
\kappa_{\delta,\sigma}
=\frac14+\frac\sigma2-\frac\delta2.
}
\tag{2.1}
\]

## 3. Local L3 transfer on a radius-R annulus

For \(m=1+\sigma\), the homogeneous Sobolev exponent in three dimensions is
\[
p=\frac{6}{1-2\sigma},
\qquad 0\le\sigma<\frac12.
\]
Hölder on an annulus of radius \(R\), followed by Sobolev embedding, gives
\[
\|E\|_{L^3(A_R)}
\le C R^{3(1/3-1/p)}
\|D^mE\|_{L^2(A_R^*)}
\le C R^{1/2+\sigma-\delta}
\|E\|_{\dot H^m_\delta},
\tag{3.1}
\]
where \(A_R^*\) is a fixed-factor enlargement of \(A_R\).

Thus the annular loss exponent is
\[
\boxed{
a_{\delta,\sigma}=\frac12+\sigma-\delta.
}
\tag{3.2}
\]

The initial localization tail \(E_0\sim |y|^{-1}\) has
\[
|D^{1+\sigma}E_0(y)|\sim |y|^{-2-\sigma}.
\]
Its weighted squared norm at infinity behaves like
\[
\int^∞ r^{2\delta}r^{-4-2\sigma}r^2\,dr
=\int^∞ r^{2\delta-2-2\sigma}\,dr.
\]
This is finite exactly when
\[
\delta<\frac12+\sigma,
\]
which is precisely the condition \(a_{\delta,\sigma}>0\).

## 4. The cancellation: no coefficient gain from homogeneous scaling alone

Comparing (2.1) and (3.2),
\[
\boxed{
a_{\delta,\sigma}=2\kappa_{\delta,\sigma}.
}
\tag{4.1}
\]
If the stability estimate decays at the drift-limited rate \(\kappa<\kappa_{\delta,\sigma}\), suppressing the annular error requires
\[
s\gtrsim\frac{a_{\delta,\sigma}}{\kappa}n.
\]
An annular profile mass \(\alpha n\) therefore transfers with logarithmic coefficient
\[
\frac{\alpha\kappa}{a_{\delta,\sigma}}
<\frac\alpha2.
\]
As \(\kappa\uparrow\kappa_{\delta,\sigma}\), the coefficient approaches \(\alpha/2\), independently of \(\sigma\) and \(\delta\).

For the unweighted \(\dot H^1\) case, \(\sigma=\delta=0\), this is exactly the previously obtained coefficient \(2\alpha\kappa\to\alpha/2\).

## 5. Research implication

Changing from unweighted \(\dot H^1\) to a homogeneous weighted or higher-derivative Sobolev norm does not, by itself, improve the asymptotic logarithmic coefficient. The annular embedding gain and the drift-induced decay rate scale in exactly compensating ways.

To improve beyond \(b_3/2\), a proof must exploit structure not captured by homogeneous scaling alone, for example:

- Profile-specific angular localization or cancellation.
- A spectral gap stronger than the drift-limited rate in the relevant error subspace.
- Nonlinear orthogonality or modulation conditions that suppress the worst annular error modes.
- A direct local \(L^3\) stability estimate that avoids generic Sobolev transfer.

This is not a theorem ruling out such improvements. It is a guide against spending effort on norm changes that preserve the same similarity scaling.

## 6. Reproducibility

`check_dss_homogeneous_transfer_scaling_obstruction.py` checks the exact exponent identities and the weighted-tail integrability range using rational arithmetic. It does not prove the full nonlinear stability estimate or exclude non-homogeneous structural improvements.
