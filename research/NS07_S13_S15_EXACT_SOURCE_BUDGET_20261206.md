# NS-07-S18: exact S13-to-S15 source-budget transfer and optimized shadowing window

**Date:** 2026-12-06  
**Status:** conditional analytic theorem; evidence level R1 after exact-rational regression.  
**Task:** NS-07-S18.  
**Base:** \`2c5b6cc46e071f276ab1401b3d14e50ded672239\` (\`origin/main\`).  
**Dependencies:** NS-07-S13, merged PR #952; NS-07-S14, open PR #956; NS-07-S15, open PR #1004 at head \`7073d80cf390265581f4740bf04e524afe6b0bfd\`.

This contribution is deliberately separate from PR #1004. It does not rewrite that branch. It supplies the exact source-budget calculation needed to instantiate its one-sided compressive-strain relative-energy inequality from the already merged S13 residual bounds.

## 1. Hypotheses and notation

Fix \(r_0>0\), \(R\ge r_0\), and set
\[
\rho=\frac{R}{r_0}\ge1,\qquad a=1+\log\rho.
\]
Let \(B,D,C_-\ge0\) and \(\nu>0\). Assume the S13 similarity-time residual estimates hold for all \(s\ge0\):
\[
\|F_2(s)\|_{L^2_y}
\le B R^{-1/2}e^{-s/4}
+D R^{-3/2}e^{-3s/4}(a+s/2),
\tag{1}
\]
\[
\|F_{-1}(s)\|_{\dot H^{-1}_y}
\le C_-R^{-1/2}e^{-s/4}.
\tag{2}
\]
Here \(F_2\) is the similarity-generator component and \(F_{-1}\) is the projected stress/viscosity component, with the same decomposition and constants as NS-07-S13 / PR #952.

Assume the relative-energy inequality in the S15 formulation is valid for a smooth divergence-free comparison field and a Leray–Hopf perturbation with zero initial difference:
\[
Y'(s)+\nu \mathcal D(s)
\le \left(\frac12+2\Lambda_-(s)+2\varepsilon\right)Y(s)
+\frac{1}{2\varepsilon}\|F_2(s)\|_2^2
+\frac1\nu\|F_{-1}(s)\|_{\dot H^{-1}}^2,
\tag{3}
\]
where \(Y=\|v\|_2^2\), \(\mathcal D=\|\nabla v\|_2^2\), \(\varepsilon>0\), and
\[
\Lambda_-(s)=\operatorname*{ess\,sup}_{y}
\bigl(-\lambda_{\min}(S_p(s,y))\bigr)_+,\qquad
S_p=\frac{\nabla U_p+\nabla U_p^\top}{2}.
\]
The physical-energy variable is \(Z(s)=e^{-s/2}Y(s)\). Equation (3) gives
\[
Z'(s)+\nu e^{-s/2}\mathcal D(s)
\le (2\Lambda_-(s)+2\varepsilon)Z(s)
+e^{-s/2}g_\varepsilon(s),
\tag{4}
\]
with
\[
g_\varepsilon(s)=\frac{1}{2\varepsilon}\|F_2(s)\|_2^2
+\frac1\nu\|F_{-1}(s)\|_{\dot H^{-1}}^2.
\]

## 2. Exact unweighted source budget

Squaring (1), integrating the three terms, and using
\[
\int_0^\infty s^k e^{-\lambda s}\,ds=\frac{k!}{\lambda^{k+1}}
\]
gives
\[
\boxed{
\begin{aligned}
I_2(R)&:=\int_0^\infty\|F_2(s)\|_2^2\,ds\\
&\le \frac{2B^2}{R}
+\frac{2BD}{R^2}\left(a+\frac12\right)
+\frac{D^2}{R^3}
\left(\frac{2a^2}{3}+\frac{4a}{9}+\frac4{27}\right).
\end{aligned}}
\tag{5}
\]
Similarly,
\[
\boxed{
I_{-1}(R):=\int_0^\infty\|F_{-1}(s)\|_{\dot H^{-1}}^2\,ds
\le\frac{2C_-^2}{R}.}
\tag{6}
\]
Thus the S15 source receipt is explicitly
\[
\boxed{
\begin{aligned}
G_R(\varepsilon)
&:=\int_0^\infty g_\varepsilon(s)\,ds\\
&\le \frac{B^2}{\varepsilon R}
+\frac{BD}{\varepsilon R^2}\left(a+\frac12\right)\\
&\quad+\frac{D^2}{2\varepsilon R^3}
\left(\frac{2a^2}{3}+\frac{4a}{9}+\frac4{27}\right)
+\frac{2C_-^2}{\nu R}.
\end{aligned}}
\tag{7}
\]
For fixed \(\varepsilon>0\), this is \(O(R^{-1})\), with the logarithmic cross and remainder terms explicitly displayed.

## 3. Exact physical-energy-weighted source budget

The physical-energy inequality (4) uses the stronger weighted receipt
\[
\widetilde G_R(\varepsilon)
:=\int_0^\infty e^{-s/2}g_\varepsilon(s)\,ds.
\]
The same moment calculation, now with the additional \(e^{-s/2}\), yields
\[
\boxed{
\begin{aligned}
\widetilde I_2(R)
&:=\int_0^\infty e^{-s/2}\|F_2(s)\|_2^2\,ds\\
&\le \frac{B^2}{R}
+\frac{4BD}{3R^2}\left(a+\frac13\right)\\
&\quad+\frac{D^2}{R^3}
\left(\frac{a^2}{2}+\frac a4+\frac1{16}\right),
\end{aligned}}
\tag{8}
\]
and
\[
\boxed{
\widetilde I_{-1}(R)
:=\int_0^\infty e^{-s/2}
\|F_{-1}(s)\|_{\dot H^{-1}}^2\,ds
\le\frac{C_-^2}{R}.}
\tag{9}
\]
Consequently,
\[
\boxed{
\begin{aligned}
\widetilde G_R(\varepsilon)
&\le \frac{1}{2\varepsilon}
\left[
\frac{B^2}{R}
+\frac{4BD}{3R^2}\left(a+\frac13\right)\right.\\
&\qquad\left.
+\frac{D^2}{R^3}
\left(\frac{a^2}{2}+\frac a4+\frac1{16}\right)
\right]
+\frac{C_-^2}{\nu R}.
\end{aligned}}
\tag{10}
\]

This is the source quantity that directly enters the physical \(L^2\)-energy and physical dissipation estimate. It is not necessary to infer (10) from the physical \(L^1_tL^2_x+L^2_t\dot H^{-1}_x\) norm alone; it follows directly from the pointwise similarity-time estimates (1)–(2).

## 4. A cutoff-dependent Young parameter

A fixed \(\varepsilon\) is not optimal for a growing logarithmic shadowing window: its contribution \(2\varepsilon S\) to the Gronwall exponent grows with \(S\).

Choose, for each cutoff \(R\),
\[
\boxed{\varepsilon_R=\rho^{-\theta},\qquad 0<\theta<1.}
\tag{11}
\]
This is legitimate because \(\varepsilon_R\) is a positive constant in similarity time for each fixed member of the approximating sequence. No derivative of \(\varepsilon_R\) appears in (3) or (4).

Using \(a=1+\log\rho\), \(\log\rho\le\rho\) for \(\rho\ge1\), and \(R=r_0\rho\), (10) implies the explicit power bound
\[
\boxed{
\widetilde G_R(\varepsilon_R)
\le K\,\rho^{\theta-1},
}
\tag{12}
\]
where one valid cutoff-independent constant is
\[
\boxed{
K=
\frac{B^2}{2r_0}
+\frac{C_-^2}{\nu r_0}
+\frac{14BD}{9r_0^2}
+\frac{41D^2}{32r_0^3}.
}
\tag{13}
\]
For clarity, the cross term uses
\[
\frac{a+1/3}{\rho}
=\frac{4/3+\log\rho}{\rho}\le\frac73,
\]
and the final term uses
\[
\frac{1}{\rho^2}
\left(\frac{a^2}{2}+\frac a4+\frac1{16}\right)
\le\frac{41}{16}.
\]
These deliberately simple bounds are not claimed sharp.

## 5. Integrating factor and the compressive-strain threshold

Define the accumulated one-sided compression
\[
C_R(S)=\int_0^S\Lambda_-(s)\,ds.
\]
Since \(\Lambda_-\ge0\), the integrating factor for (4), together with \(Z(0)=0\), gives
\[
\boxed{
Z(S)+\nu\int_0^S e^{-s/2}\mathcal D(s)\,ds
\le
\exp\!\bigl(2C_R(S)+2\varepsilon_R S\bigr)
\widetilde G_R(\varepsilon_R).
}
\tag{14}
\]
The dissipation term follows because the integrating-factor weight at an earlier time is at least its terminal value.

Suppose a family of shadowing windows satisfies
\[
S_R\le c\log\rho,\qquad
C_R(S_R)\le\kappa\log\rho+C_0
\tag{15}
\]
for constants \(c,C_0\ge0\), \(\kappa\ge0\), independent of \(R\). Since
\[
\sup_{\rho\ge1}\rho^{-\theta}\log\rho=\frac1{e\theta},
\]
(12)–(15) imply
\[
\boxed{
\begin{aligned}
&Z(S_R)+\nu\int_0^{S_R}e^{-s/2}\mathcal D(s)\,ds\\
&\qquad\le
K\exp\!\left(2C_0+\frac{2c}{e\theta}\right)
\rho^{\,2\kappa+\theta-1}.
\end{aligned}}
\tag{16}
\]
Therefore, if
\[
\boxed{\kappa<\frac12,}
\tag{17}
\]
any choice
\[
0<\theta<1-2\kappa
\]
makes the physical perturbation energy and accumulated physical dissipation tend to zero as \(R\to\infty\). The balanced choice
\[
\theta=\frac{1-2\kappa}{2}
\]
gives the explicit rate
\[
Z(S_R)+\nu\int_0^{S_R}e^{-s/2}\mathcal D(s)\,ds
=O\!\left(\rho^{-(1-2\kappa)/2}\right).
\tag{18}
\]

For comparison, the unweighted similarity \(L^2\) estimate retains the extra similarity-drift factor \(e^{S_R/2}\). Its sufficient exponent condition is
\[
\frac c2+2\kappa+\theta<1.
\]
The physical-energy reweighting removes this \(c/2\) loss, but not the actual compressive-strain budget.

## 6. Proof and evidence boundary

Equations (5)–(10) are exact integrations of the S13 pointwise envelopes. Equations (12)–(13) are elementary envelope estimates. Equation (14) is the integrating-factor consequence of the S15 relative-energy inequality. The threshold (17) is a sufficient condition for vanishing physical shadowing error on logarithmic windows.

**The new result is the explicit transfer and optimized parameter choice.** It does not prove (15). In particular, it does not derive a logarithmic bound on the accumulated compressive strain of the candidate DSS profile.

The result remains conditional on:
1. the S13 profile, pressure, cutoff, and pointwise residual hypotheses;
2. validity of the smooth-comparison relative-energy inequality for the actual Leray–Hopf perturbation;
3. zero initial perturbation in the comparison formulation;
4. the profile-specific compression budget (15).

It does not construct the DSS profile, prove a stable manifold, establish an exact unforced solution, or prove finite-time blow-up. If \(\kappa\ge1/2\), this particular source/energy estimate does not yield a vanishing error for any \(\theta>0\); that is a limitation of this estimate, not a no-go theorem for Navier–Stokes blow-up.

## 7. Relation to the merged Floquet energy identity

PR #1006 now supplies a separate exact nonlinear perturbation-energy identity and a sufficient coercivity/Floquet criterion. It keeps the full quadratic form
\[
\mathcal Q_s[E]=\nu\|\nabla E\|_2^2+\int E^T S(W)E\,dy-\frac14\|E\|_2^2
\]
instead of replacing the strain pairing by its pointwise one-sided supremum. A profile-specific positive gap on a suitable invariant stable subspace could therefore provide an alternative to the logarithmic compression hypothesis (15).

There is one additional bridge before that route can absorb the S13 residual: the \(\dot H^{-1}\) component pairs with \(\nabla E\). A forced coercivity estimate must retain a positive fraction of the gradient term as well as a positive \(L^2\) gap, or otherwise control the residual in the dual of the certified stable space. PR #1006 gives the unforced identity and conditional gap criterion; it does not establish this forced estimate or a profile-specific gap. The S18 source receipts (7)–(10) provide the exact integrable forcing budgets needed to formulate that next theorem.

## 8. Next proof obligation

The immediate compression-route obligation is to derive or refute (15) from the DSS profile equation and its spectral/strain structure, with constants uniform in the cutoff sequence. The complementary Floquet-route obligation is to establish a profile-specific coercivity gap and a forced version that absorbs the S13 (L^2+\dot H^{-1}) residual while retaining dissipation. Neither route is presently closed. This task supplies the exact source receipt and the sharp (1/2) logarithmic compression threshold, not the missing gap or compression estimate.
