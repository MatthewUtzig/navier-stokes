# Lp fractional dilation-duality coercivity for DSS Navier–Stokes profiles

**Date:** 2026-12-05
**Status:** exact duality identity under explicit domain assumptions; conditional necessary profile estimate, not a profile construction or blow-up theorem.
**Research parent:** FRACTIONAL_HOMOGENEOUS_DSS_DILATION_COERCIVITY.md.

## 1. Setup

In dimension $d\geq2$, let $1<p<\infty$ and $\sigma\in\mathbb R$. Consider the unforced backward similarity-profile equation
\[
\partial_s W+D_0W-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
where
\[
D_0=\frac12(y\cdot\nabla+1).
\]
Let $\Lambda^\sigma=(-\Delta)^{\sigma/2}$ and $F=\Lambda^\sigma W$. Assume relative-periodicity
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(d).
\]
Assume $F$, $\partial_sF$, and $y\cdot\nabla F$ lie in $L^p([0,S]\times\mathbb R^d)$, $|F|^p$ is integrable, the spatial boundary term in the dilation integration by parts vanishes, and all dual pairings below are integrable. These are explicit domain hypotheses; they are not automatic from a finite list of integer derivative bounds.

Set
\[
J_p(F)=|F|^{p-2}F.
\]
The orthogonal recurrence preserves $\|F(S)\|_p=\|F(0)\|_p$ because $\Lambda^\sigma$ commutes with orthogonal transformations.

## 2. Fractional commutator and Lp duality identity

Homogeneity of the Fourier multiplier gives
\[
\Lambda^\sigma D_0W=D_\sigma F,
\qquad
D_\sigma=\frac12(y\cdot\nabla+\sigma+1).
\]
Define the $L^p$ dilation generator
\[
A_{d,p}=\frac12\left(y\cdot\nabla+\frac d p\right),
\qquad
c_{d,p,\sigma}=\frac12\left(\sigma+1-\frac d p\right).
\]
Then $D_\sigma=A_{d,p}+c_{d,p,\sigma}I$.

The time derivative has zero period-averaged dual pairing:
\[
\int_0^S\!\int J_p(F)\cdot\partial_sF\,dy\,ds
=\frac1p\left(\|F(S)\|_p^p-\|F(0)\|_p^p\right)=0.
\]
The spatial dilation term also has zero dual pairing:
\[
\begin{aligned}
\int J_p(F)\cdot A_{d,p}F\,dy
&=\frac1{2p}\int y\cdot\nabla |F|^p\,dy
  +\frac d{2p}\int |F|^p\,dy\\
&=-\frac d{2p}\|F\|_p^p+\frac d{2p}\|F\|_p^p=0.
\end{aligned}
\]
Consequently the exact duality identity is
\[
\boxed{
\int_0^S\!\int J_p(F)\cdot
\Lambda^\sigma(\partial_sW+D_0W)\,dy\,ds
=
c_{d,p,\sigma}\,
\|F\|_{L^p([0,S]\times\mathbb R^d)}^p.
}
\tag{1}
\]
This is an $L^p$ duality identity, not a Hilbert-space Pythagorean identity. At $p=2$, the stronger square identity in FRACTIONAL_HOMOGENEOUS_DSS_DILATION_COERCIVITY.md is available.

By Hölder's inequality, (1) implies
\[
\boxed{
\left\|\Lambda^\sigma(\partial_sW+D_0W)\right\|_{L^p_{s,y}}
\geq
\frac12\left|\sigma+1-\frac d p\right|
\left\|W\right\|_{L^p_s\dot W^{\sigma,p}_y}.
}
\tag{2}
\]
If $F=0$, the inequality is immediate; otherwise divide the Hölder bound by $\|F\|_p^{p-1}$.

## 3. Unforced profile consequence and critical index

After Leray projection,
\[
\partial_sW+D_0W
=\nu\Delta W-\mathbb P[(W\cdot\nabla)W].
\]
On $L^p$, $1<p<\infty$, the Leray projection is bounded and commutes with the radial Fourier multiplier $\Lambda^\sigma$. Thus every profile in the stated domain satisfies
\[
\boxed{
\frac12\left|\sigma-\left(\frac d p-1\right)\right|
\|W\|_{L^p_s\dot W^{\sigma,p}_y}
\leq
\left\|\Lambda^\sigma
\left(\nu\Delta W-\mathbb P[(W\cdot\nabla)W]\right)
\right\|_{L^p_{s,y}}.
}
\tag{3}
\]
A triangle-inequality consequence is
\[
\boxed{
\frac12\left|\sigma-\left(\frac d p-1\right)\right|
\|W\|_{L^p_s\dot W^{\sigma,p}_y}
\leq
\nu\|W\|_{L^p_s\dot W^{\sigma+2,p}_y}
+
\|\mathbb P[(W\cdot\nabla)W]\|_{L^p_s\dot W^{\sigma,p}_y}.
}
\tag{4}
\]

The Navier–Stokes scaling-critical Sobolev index in $L^p$ is
\[
\sigma_c(d,p)=\frac d p-1.
\]
The scalar gap in (2)–(4) is exactly $|\sigma-\sigma_c|/2$. In three dimensions:
- $p=3,\ \sigma=0$ is the critical $L^3$ endpoint;
- $p=2,\ \sigma=1/2$ is the critical $\dot H^{1/2}$ endpoint;
- $p=3,\ \sigma>0$ has gap $\sigma/2$;
- $p=2,\ \sigma=1$ has gap $1/4$.

At $\sigma=\sigma_c$, the coercivity gap vanishes. Equation (1) then says that the critical residual is dual-orthogonal to $J_p(F)$, but it gives no positive lower bound proportional to the critical norm. In particular, at $d=p=3$ and $\sigma=0$, the identity is a conditional $L^3$ residual-orthogonality relation. A generic $|y|^{-1}$ DSS velocity tail is borderline in strong $L^3$, so this endpoint integrability must not be assumed for the candidate profile.

## 4. Fractional Lp low-frequency dilation obstruction

For a smooth divergence-free relative-periodic shape $\phi(s,z)$, compactly supported in $z$, set
\[
W_L(s,y)=L^{-1}\phi(s,y/L).
\]
Homogeneity and change of variables yield
\[
\|\Lambda^\sigma W_L\|_{L^p_{s,y}}
=L^{d/p-1-\sigma}\|\Lambda^\sigma\phi\|_{L^p_{s,z}},
\]
whereas both the viscous and quadratic terms scale as
\[
L^{d/p-3-\sigma}.
\]
Their ratio to the profile norm is therefore $L^{-2}$.

If $\sigma\ne\sigma_c(d,p)$ and $\Lambda^\sigma\phi\ne0$, (3) would force a fixed positive multiple of $\|\Lambda^\sigma\phi\|_p$ to be bounded by $L^{-2}$ times a fixed shape constant for arbitrarily large $L$, which is impossible. This excludes that uniformly controlled large-scale dilation family away from the critical index; it is not a compactness theorem for arbitrary profiles.

## 5. Interpretation and limitations

This extension connects the temporal-dilation argument to both critical spaces that matter most in three dimensions: $L^3$ and $\dot H^{1/2}$. It shows that the same scalar gap closes exactly at the scaling-critical index for every $1<p<\infty$.

The result is useful as a candidate-profile and residual diagnostic in noncritical $L^p$-Sobolev spaces. At the critical endpoint it gives an orthogonality condition, not regularity or blow-up. It does not establish that an actual DSS profile belongs to the required strong $L^p$ space, and it does not replace the missing numerical certificate.

**Classification**
- **Exact under the stated domain assumptions:** fractional commutator and $L^p$ duality identity.
- **Conditional PDE consequence:** residual lower bound for a smooth relative-periodic profile.
- **Exact scaling consequence:** obstruction to the specified uniformly controlled large-scale dilation family for $\sigma\ne d/p-1$.
- **Not established:** profile existence, certificate verification, stability, compactly supported initial-data matching, or finite-time blow-up.

## 6. Exact-rational companion

Run:
\[
\texttt{python3 research/check\_lp\_dss\_dilation\_coercivity.py}
\]
The companion checks the rational critical index, the duality shift, the $p=2$ special cases, and the $L^{-2}$ scaling gap. It does not prove the fractional commutator, integration by parts, Leray boundedness, or existence of a profile.
