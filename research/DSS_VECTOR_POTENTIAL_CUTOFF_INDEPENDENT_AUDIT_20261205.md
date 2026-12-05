# Independent audit of the DSS vector-potential cutoff

**Date:** 2026-12-05
**Scope:** Independent derivation of the profile-to-smooth-data localization step in Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (20 November 2026).
**Status:** Conditional cutoff lemma checked; this is not a verification of the profile certificate or of the full blow-up theorem.

## 1. Exact proof obligations in the manuscript

The manuscript defines a smooth divergence-free DSS profile \(W\) satisfying
\[
|W(s,y)|\leq C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\leq C_W(1+|y|)^{-2}. \tag{1.3}
\]
For \(T=1\), its associated field \(u^*(t,x)\) therefore obeys, for \(x\ne0\) and \(0\leq t<1\),
\[
|u^*(t,x)|\leq C_W|x|^{-1},\qquad
|\nabla u^*(t,x)|\leq C_W|x|^{-2}.
\]
The stability space in Section 2.1 is \(X=H^1_{\rm div}(\mathbb R^3)\), with homogeneous norm
\[
\|v\|_{\dot H^1}=\|\nabla v\|_{L^2}.
\]
Proposition 2.1 requires closeness in this norm, not smallness in \(L^3\).

Section 5.1 uses the explicit vector-potential cutoff
\[
A(t,x)=\int_0^1 \sigma u^*(t,\sigma x)\times x\,d\sigma,\qquad
\bar u_R(t)=\operatorname{curl}\big(\eta(x/R)A(t,x)\big),
\]
where \(\eta=1\) on \(B_{1/2}\) and \(\eta=0\) outside \(B_1\). Lemma 5.1 states
\[
\|\bar u_R(t)-u^*(t)\|_{\dot H^1}\leq C R^{-1/2},\qquad
\|\bar u_R(t)\|_2\leq C R^{1/2}.
\]
The derivation below independently checks the mechanism and scaling of this lemma.

## 2. Curl identity and support

For divergence-free \(u^*(t,\cdot)\),
\[
\operatorname{curl}_x\!\left[\sigma u^*(t,\sigma x)\times x\right]
=\partial_\sigma\!\left[\sigma^2u^*(t,\sigma x)\right].
\]
Integrating from \(\sigma=0\) to \(1\) gives
\[
\operatorname{curl}A(t,x)=u^*(t,x);
\]
the lower endpoint vanishes because \(u^*(t,\cdot)\) is smooth for each \(t<1\).

Consequently,
\[
\bar u_R=\eta_R u^*+\nabla\eta_R\times A,\qquad \eta_R(x)=\eta(x/R).
\]
Since \(\bar u_R\) is a curl, it is divergence-free. It equals \(u^*\) on \(B_{R/2}\), vanishes outside \(B_R\), and is smooth and compactly supported for every \(t<1\).

## 3. Pointwise bounds for the potential

Write \(\rho=|x|>0\). Differentiating under the integral and using the profile bounds gives
\[
|A(t,x)|
\leq C_W\rho\int_0^1 \sigma(\sigma\rho)^{-1}\,d\sigma
\leq C_W,
\]
and
\[
|\nabla A(t,x)|
\leq C_W\int_0^1\left[
\frac{\sigma^2\rho}{(\sigma\rho)^2}
+\frac{\sigma}{\sigma\rho}\right]d\sigma
\leq \frac{2C_W}{\rho}.
\]
These estimates are uniform in \(0\leq t<1\). The apparent singularities at \(\sigma=0\) are only upper bounds: the original integrand is smooth there, and the displayed majorants are integrable in \(\sigma\).

Fix \(R\geq1\). On the transition annulus \(R/2\leq |x|\leq R\), the cutoff satisfies
\[
|\nabla\eta_R|\leq C_\eta R^{-1},\qquad
|\nabla^2\eta_R|\leq C_\eta R^{-2}.
\]
From
\[
\bar u_R-u^*=(\eta_R-1)u^*+\nabla\eta_R\times A
\]
and the bounds on \(u^*,\nabla u^*,A,\nabla A\), every term in
\(\nabla(\bar u_R-u^*)\) is bounded by \(C(C_W,\eta)R^{-2}\) on this annulus. Inside \(B_{R/2}\) the difference is zero. Outside \(B_R\), its gradient is \(-\nabla u^*\), bounded by \(C_W|x|^{-2}\).

## 4. The homogeneous-energy estimate

Suppressing the fixed spherical factor \(4\pi\), the squared gradient error is bounded by
\[
C R^{-4}\int_{R/2}^{R}\rho^2\,d\rho
+C\int_R^\infty \rho^{-4}\rho^2\,d\rho
\leq \frac{C}{R}.
\]
Thus
\[
\boxed{\|\bar u_R(t)-u^*(t)\|_{\dot H^1}\leq C R^{-1/2}.}
\]

For the \(L^2\) estimate, the first term \(\eta_Ru^*\) contributes at most
\[
C\int_0^R \rho^{-2}\rho^2\,d\rho\leq CR.
\]
The correction \(\nabla\eta_R\times A\) is supported on the transition annulus and has size at most \(C/R\), so its squared \(L^2\) norm is at most
\[
C R^{-2}\int_{R/2}^{R}\rho^2\,d\rho\leq CR.
\]
Therefore
\[
\boxed{\|\bar u_R(t)\|_2\leq C R^{1/2}.}
\]
Both estimates are uniform for \(0\leq t<1\), as required by Lemma 5.1.

## 5. Consequence for the finite-codimension stability proposition

Let \(\varepsilon_0>0\) and \(E\subset C^\infty_{c,\mathrm{div}}\) be those of Proposition 2.1. Choose \(R\) sufficiently large that \(CR^{-1/2}\leq\varepsilon_0\), and set
\[
w_0=\bar u_R(0).
\]
Then \(w_0\in C^\infty_{c,\mathrm{div}}\) and
\[
\|w_0-W(0,\cdot)\|_{\dot H^1}\leq\varepsilon_0.
\]
Proposition 2.1 supplies \(\gamma\in E\) such that \(u_0=w_0+\gamma\) generates the stated solution. Since both summands are smooth, compactly supported and divergence-free, so is \(u_0\). Lemma 2.3 then gives a smooth finite-energy Navier–Stokes solution on \([0,1)\) with the claimed blow-up rate.

This verifies the **conditional localization bridge**:
\[
\text{DSS profile with (1.3)}
\Longrightarrow
\text{smooth compactly supported datum close in }\dot H^1
\Longrightarrow
\text{Proposition 2.1 applies}.
\]
It does not establish that the required nonzero profile exists.

## 6. Correction to the radial-Bogovskii investigation

The published Section 5.1 cutoff is a curl of a compactly supported vector potential. It does not require:
- an annular Bogovskii right inverse;
- a separate zero-mean compatibility calculation for an annular divergence defect; or
- a nonzero radial coefficient in an asymptotic expansion \(W(r,\theta)=r^{-1}A(\theta)+\cdots\).

The earlier critical-\(L^3\) lower bound remains a valid, norm-specific result for the radial correction model. It is not an obstruction to this published construction: Proposition 2.1 uses \(\dot H^1\) closeness, and the vector-potential cutoff is \(O(R^{-1/2})\) in that norm.

## 7. What remains unverified

1. The existence and nontriviality of the DSS profile.
2. The unpublished certificate identified in the manuscript by SHA-256 3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5.
3. The external 128-bit Arb/FLINT computation that is said to verify Appendix B.
4. A fresh build of the patched Lean package and an independent check that its formal statements match the final paper.

**Conclusion:** the vector-potential localization step is not the present bottleneck. The decisive remaining dependency is the certificate-to-profile construction in Section 7 and Appendix B. No independent blow-up theorem is claimed by this audit.
