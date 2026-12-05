# Logarithmic DSS phase-window bound from pointwise spatial tails

**Date:** 2026-12-05  
**Status:** conditional analytic refinement; no profile or Navier–Stokes solution constructed.  
**Parent:** \`DSS_L3_PROFILE_EQUATION_DERIVATIVE_ENVELOPE.md\` and \`DSS_L3_QUANTITATIVE_PHASE_WINDOW_LIPSCHITZ_BOUND.md\`.

## 1. Improvement

The previous local PDE estimate used
\[
\|(y\cdot\nabla)W\|_{L^3(B_R)}
\le R\|\nabla W\|_{L^3(B_R)}.
\]
This loses the radial decay of the derivative and can produce an artificial \(O(R)\) phase-Lipschitz constant.

Assume, uniformly over the full similarity period,
\[
\begin{aligned}
|W(s,y)|&\le C_0(1+|y|)^{-1},\\
|\nabla W(s,y)|&\le C_1(1+|y|)^{-2},\\
|\Delta W(s,y)|&\le C_2(1+|y|)^{-3},\\
|\nabla q(s,y)|&\le C_q(1+|y|)^{-3}.
\end{aligned}
\]
These are stronger pointwise hypotheses; they are not inferred from a finite-grid profile or from the weak-profile theorem.

## 2. Radial integral bounds

For \(R\ge0\), set
\[
I_0(R)=\int_0^R\frac{r^2}{(1+r)^3}\,dr,\qquad
J(R)=\int_0^R\frac{r^5}{(1+r)^6}\,dr.
\]
The pointwise comparisons
\[
\frac{r^2}{(1+r)^3}\le\frac1{1+r},\qquad
\frac{r^5}{(1+r)^6}\le\frac1{1+r}
\]
give
\[
I_0(R)\le\log(1+R),\qquad J(R)\le\log(1+R).
\]
The integrable derivative tails have exact whole-space bounds
\[
\int_0^\infty\frac{r^2}{(1+r)^6}\,dr
=B(3,3)=\frac1{30},
\]
\[
\int_0^\infty\frac{r^2}{(1+r)^9}\,dr
=B(3,6)=\frac1{168}.
\]

Consequently, with \(c_a=(4\pi/30)^{1/3}\), \(c_b=(4\pi/168)^{1/3}\), and \(G(R)=(4\pi\log(1+R))^{1/3}\),
\[
\begin{aligned}
A_0(R)&\le C_0G(R),&
A_\infty(R)&\le C_0,\\
A_1(R)&\le C_1c_a,&
A_2(R)&\le C_2c_b,\\
A_q(R)&\le C_qc_b,&
\|y\cdot\nabla W\|_{L^3(B_R)}&\le C_1G(R).
\end{aligned}
\]
The last inequality follows directly from the weighted radial integral \(J(R)\); it is sharper than multiplying the unweighted derivative norm by \(R\).

## 3. Improved similarity-time derivative bound

For the unforced profile equation
\[
\partial_sW=\nu\Delta W-(W\cdot\nabla)W
-\tfrac12(y\cdot\nabla)W-\tfrac12W-\nabla q,
\]
the nonlinear term satisfies
\[
\|(W\cdot\nabla)W\|_{L^3(B_R)}
\le \|W\|_{L^\infty(B_R)}\|\nabla W\|_{L^3(B_R)}
\le C_0C_1c_a.
\]
Therefore
\[
\boxed{
L_R^{\rm PDE}\le C_{\rm fix}+C_{\log}G(R)
}
\]
where
\[
C_{\rm fix}
=\nu C_2c_b+C_0C_1c_a+C_qc_b,
\qquad
C_{\log}=\tfrac12(C_0+C_1).
\]
This improves the crude \(O(R)\) estimate to \(O((\log R)^{1/3})\).

The estimate is valid provided the profile is absolutely continuous as an \(L^3(B_R)\)-valued map and the displayed strong/weak profile equation is valid with these norms. The pressure gradient is measured in the same canonical gauge as the profile equation.

## 4. Consequence at the logarithmic-growth radius

Suppose the period-averaged lower bound is
\[
\frac1P\int_0^P\|W(s)\|_{L^3(B_R)}^3\,ds
\ge \frac KP\log(R/R_*),
\qquad K>0,\ R_*\ge1.
\]
For a target threshold \(2M\), choose the explicit radius
\[
R_M=R_*\exp\left(1+\frac{8P}{K}M^3\right).
\]
The added unit in the exponent is deliberate: it makes the averaged lower bound strictly greater than \((2M)^3\), so a phase with profile norm strictly above \(2M\) exists. For \(M\ge1\),
\[
\log(1+R_M)
\le \left(\log 2+\log R_*+1+\frac{8P}{K}\right)M^3.
\]
Writing
\[
D=\log 2+\log R_*+1+\frac{8P}{K},
\qquad
C_* = C_{\rm fix}+C_{\log}(4\pi D)^{1/3},
\]
we obtain
\[
L_{R_M}^{\rm PDE}\le C_*M.
\]
The phase-window radius from the parent lemma can therefore be chosen with the uniform lower bound
\[
\boxed{
\delta_M(R_M)\ge
\min\left\{\frac P4,\frac1{4C_*}\right\}>0
\qquad(M\ge1).
}
\]
Thus the exponentially large radius selected by logarithmic \(L^3\) growth does not, under the stronger pointwise tail assumptions, force the profile's phase window to collapse. The earlier crude estimate obscured this fact.

## 5. Scope and remaining obligations

This is a conditional improvement to the profile-phase continuity estimate, not a construction or blow-up theorem.

The following remain to be established for an actual unforced DSS profile:

1. Uniform-in-phase \(W=O(r^{-1})\), \(\nabla W=O(r^{-2})\), \(\Delta W=O(r^{-3})\) bounds.
2. A canonical pressure reconstruction with \(\nabla q=O(r^{-3})\), including exclusion of uncontrolled harmonic components.
3. Strong enough time regularity for the profile equation to imply the \(L^3(B_R)\)-valued absolute continuity.
4. The logarithmic period-averaged \(L^3\) lower bound with certified \(K>0\).
5. A moving-window tracking estimate for an actual physical solution.
6. All smooth-data, finite-energy, pressure, and endpoint-regularity hypotheses in the unforced problem.

In particular, a pointwise tail estimate for \(W\) alone does not supply the required derivative and pressure tails. The four decay bounds must be proved or certified together.

## 6. Reproducibility

Run:
\`python3 research/check_dss_logarithmic_phase_window.py\`

The checker validates the exact beta-integral constants, radial comparison exponents, and the algebraic \(R_M\mapsto L_{R_M}=O(M)\) implication. It does not verify the PDE tail hypotheses or construct a profile.
