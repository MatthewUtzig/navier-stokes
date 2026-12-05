# Explicit cutoff constants and finite-energy budget for the DSS blow-up localization

**Date:** 2026-12-05
**Status:** quantitative refinement of the whole-space localization step; conditional on the recurrent profile bounds and Proposition 2.1.
**Target:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, revision \`ad53419\`, equations (1.3), (1.4), Proposition 2.1, and Section 5.1 / Lemma 5.1.
**Scope:** this note makes the implicit cutoff constants explicit. It does not construct the profile, evaluate the existential stability threshold, verify the Appendix B certificate, or prove blow-up independently.

## 1. Input hypotheses

Normalize the blow-up time to \(T=1\), and write \(a=\sqrt{1-t}>0\). Assume the reference solution \(u^*\) satisfies, uniformly for \(0\leq t<1\),
\[
 |u^*(t,x)|\leq \frac{C_0}{|x|+a},
 \qquad
 |\nabla u^*(t,x)|\leq \frac{C_1}{(|x|+a)^2}.
 \tag{1}
\]
These follow from the profile bounds in (1.3) and the profile-to-Eulerian scaling (1.4); the paper's Remark 1.2 derives the first-derivative bound from the velocity bound and the profile equation. We keep \(C_0,C_1\) separate.

Choose a fixed \(\eta\in C_c^\infty(\mathbb R^3)\) with
\[
0\leq\eta\leq1,\qquad \eta=1\text{ on }B_{1/2},\qquad
\operatorname{supp}\eta\subset B_1.
\]
Set
\[
M_1=\|\nabla\eta\|_{L^\infty},\qquad
M_2=\|\nabla^2\eta\|_{L^\infty},
\]
where the derivative norms are Euclidean/Frobenius operator norms. Let \(\eta_R(x)=\eta(x/R)\).

## 2. Vector potential and uniform estimates

Define
\[
A(t,x)=\int_0^1 \sigma\,u^*(t,\sigma x)\times x\,d\sigma.
\tag{2}
\]
For divergence-free \(u^*\),
\[
\nabla\times[\sigma u^*(t,\sigma x)\times x]
=\partial_\sigma[\sigma^2u^*(t,\sigma x)],
\]
so \(\nabla\times A=u^*\). The pointwise comparisons
\[
\frac{\sigma}{\sigma r+a}\leq\frac1{r+a},\qquad
\frac{\sigma^2}{(\sigma r+a)^2}\leq\frac1{(r+a)^2}
\]
give
\[
|A(t,x)|\leq C_0\frac{r}{r+a}\leq C_0,
\qquad
|\nabla A(t,x)|\leq\frac{C_0+C_1}{r+a}.
\tag{3}
\]
For the second estimate, differentiate (2), use (1), and then use
\(r/(r+a)^2\leq1/(r+a)\). These bounds are uniform as \(t\uparrow1\).

Set
\[
\bar u_R(t)=\nabla\times(\eta_R A(t)).
\tag{4}
\]
Then \(\bar u_R\) is smooth, compactly supported in \(B_R\), divergence-free, equal to \(u^*\) on \(B_{R/2}\), and
\[
e_R:=\bar u_R-u^*=(\eta_R-1)u^*+\nabla\eta_R\times A.
\tag{5}
\]

## 3. Explicit homogeneous-\(H^1\) constant

On the transition annulus \(R/2\leq r\leq R\), (1)–(3) imply
\[
|u^*|\leq\frac{2C_0}{R},\quad
|\nabla u^*|\leq\frac{4C_1}{R^2},\quad
|A|\leq C_0,\quad
|\nabla A|\leq\frac{2(C_0+C_1)}R.
\]
Also \(|\nabla\eta_R|\leq M_1/R\) and
\(|\nabla^2\eta_R|\leq M_2/R^2\). Differentiating (5) term by term yields
\[
|\nabla e_R|
\leq \frac{C_\eta}{R^2},
\qquad
C_\eta=4C_1+2M_1C_0+M_2C_0+2M_1(C_0+C_1).
\tag{6}
\]
Equivalently,
\[
C_\eta=4C_1+4M_1C_0+2M_1C_1+M_2C_0.
\]

The annulus has volume \(7\pi R^3/6\). On \(r\geq R\), \(e_R=-u^*\), hence
\[
\begin{aligned}
\|\nabla e_R\|_2^2
&\leq \frac{7\pi}{6}\frac{C_\eta^2}{R}
 +4\pi C_1^2\int_R^\infty \frac{r^2}{(r+a)^4}\,dr\\
&\leq \frac{\pi}{R}\left(\frac76C_\eta^2+4C_1^2\right).
\end{aligned}
\tag{7}
\]
Using \(\pi<22/7\), define the fully rational upper bound
\[
K_\eta^2:=\frac{11}{3}C_\eta^2+\frac{88}{7}C_1^2.
\tag{8}
\]
Then, uniformly in \(0\leq t<1\),
\[
\boxed{\|\bar u_R(t)-u^*(t)\|_{\dot H^1}
\leq K_\eta R^{-1/2}.}
\tag{9}
\]

Consequently, if \(\varepsilon_0\) is the (profile-dependent) threshold in Proposition 2.1, any
\[
\boxed{R\geq \max\{1,K_\eta^2\varepsilon_0^{-2}\}}
\tag{10}
\]
makes \(w_0=\bar u_R(0)\) an admissible compactly supported solenoidal datum in the required \(\dot H^1\)-ball.

## 4. Explicit finite-energy cost

On \(B_{R/2}\), \(\bar u_R=u^*\) and
\[
\int_{B_{R/2}}|\bar u_R|^2
\leq4\pi C_0^2\int_0^{R/2}\frac{r^2}{(r+a)^2}\,dr
\leq2\pi C_0^2R.
\]
On the transition annulus,
\[
|\bar u_R|\leq|\eta_Ru^*|+|\nabla\eta_R\times A|
\leq\frac{(2+M_1)C_0}{R}.
\]
Outside \(B_R\), \(\bar u_R=0\). Therefore
\[
\|\bar u_R\|_2^2
\leq \pi C_0^2R\left(2+\frac76(2+M_1)^2\right).
\]
Again using \(\pi<22/7\), set
\[
L_\eta^2=C_0^2\left(\frac{44}{7}+\frac{11}{3}(2+M_1)^2\right).
\tag{11}
\]
Then
\[
\boxed{\|\bar u_R\|_2\leq L_\eta R^{1/2}.}
\tag{12}
\]

At the minimal radius in (10), the cutoff energy obeys
\[
\|\bar u_R\|_2^2
\leq L_\eta^2\max\{1,K_\eta^2\varepsilon_0^{-2}\}.
\tag{13}
\]
For small \(\varepsilon_0\), this is \(O(\varepsilon_0^{-2})\). The finite-dimensional correction \(\gamma\in E\) from Proposition 2.1 is also smooth and compactly supported. Since \(E\) is finite dimensional, its \(L^2\) and \(\dot H^1\) norms are equivalent; the paper's Lipschitz choice of \(\gamma\), vanishing at \(W(0)\), therefore adds a finite \(L^2\) amount. The final datum \(u_0=\bar u_R(0)+\gamma\) has finite energy for each fixed profile and fixed \(\varepsilon_0>0\).

This makes the energy trade-off explicit: tightening the stability neighborhood may require a larger cutoff and an initial energy budget proportional to \(\varepsilon_0^{-2}\). The Clay whole-space condition requires finite energy for the constructed datum, not a uniform energy bound as the auxiliary threshold varies.

## 5. Relation to the blow-up theorem

Proposition 2.1 is formulated in \(X=\dot H^1_{\mathrm{div}}(\mathbb R^3)\). It supplies \(\varepsilon_0>0\), a fixed finite-dimensional correction space \(E\), and a Lipschitz correction map on the full \(\dot H^1\)-ball about \(W(0)\). The vector-potential cutoff is therefore used only to produce a smooth compactly supported \(w_0\) in that ball; it does not need to be small in \(L^2\), \(L^3\), or any other topology.

The torus construction is separate: it periodizes a time-dependent cutoff and must control both the residual and the transferred right inverse. Equations (9)–(13) are only the whole-space initial-data localization estimate.

## 6. Exact-rational regression

Run:
\`\`\`sh
python3 -B -W error research/check_dss_vector_potential_cutoff_constants.py
\`\`\`

The checker verifies the algebraic expansion of \(C_\eta\), the rational \(\pi<22/7\) replacements, the shell-volume coefficient, and the radius/energy scaling for many exact rational inputs. It does not verify the profile bounds, the vector-potential identity, the stability theorem, or the numerical certificate; those are analytic or external obligations.

## 7. Status and next obligations

**New contribution:** (i) an explicit \(\dot H^1\) cutoff constant, (ii) a rational sufficient radius for the existential stability threshold, and (iii) an explicit finite-energy cost showing the \(O(\varepsilon_0^{-2})\) dependence.

**Still open:** obtain quantitative \(C_0,C_1\) for the certified profile; obtain or independently bound \(\varepsilon_0\) and the finite-dimensional correction constants in Proposition 2.1; verify the actual profile certificate and paper-to-Lean correspondence. No numerical value for these profile-dependent constants is claimed here.

**Classification:** quantitative conditional localization improvement. It closes no certificate or profile-existence obligation by itself.

## References

- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, revision \`ad53419\`: https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/paper/finite-time-blow-up-navier-stokes.pdf
- Explanatory reading edition, based on the same manuscript revision: https://wcook04.github.io/library/navier-stokes/pdf/navier-stokes-adapted-v8.pdf
