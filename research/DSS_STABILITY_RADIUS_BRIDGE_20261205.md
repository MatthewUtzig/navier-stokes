# Quantitative bridge: divergence-free localization into the DSS blow-up stability basin

**Date:** 2026-12-05
**Branch:** research/dss-stability-radius-bridge-20261205-gpt62
**Status:** conditional analytic improvement; not a verification of the missing profile certificate.

## 1. Purpose and exact theorem dependency

This note makes the whole-space cutoff step in Alpöge–Buckmaster's profile-to-blow-up argument quantitatively explicit. It links:

1. the stability radius in Proposition 2.1;
2. the finite-dimensional correction theorem (Proposition 4.3 and Lemma 4.8);
3. the divergence-free vector-potential cutoff (Lemma 5.1).

The argument is conditional on the existence of the exact profile \(W\) assumed in Theorem 1.1. It does not construct that profile and does not verify the unreleased numerical certificate.

Primary source: Levent Alpöge and Tristan Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (20 November 2026), especially Proposition 2.1, Proposition 4.3, Lemmas 4.2, 4.7, 4.8, and 5.1; proof of Proposition 2.1 in §5.2, pp. 23–24. Repository: https://github.com/tristanbuckmaster/navier-stokes

## 2. Stability threshold

Use the paper's notation:

- \(C_{\mathcal R}>0\): norm bound for the linear right inverse in Proposition 4.3;
- \(c_*>0\): lower profile bound from Lemma 4.2,
  \[
  \|u^*(t)\|_{\dot H^1}\ge c_*(1-t)^{-1/4};
  \]
- \(C_{\mathrm{nl}}>0\): bilinear estimate constant in Lemma 4.7;
- \(\varepsilon_1=(8C_{\mathrm{nl}})^{-1}\): contraction threshold in Lemma 4.8.

The proof of Proposition 2.1 requires
\[
 C_{\mathcal R}^2\varepsilon_0\le\varepsilon_1,
 \qquad
 4C_{\mathcal R}\varepsilon_0\le c_*.
\]
Therefore the largest threshold justified by these two displayed conditions is
\[
\boxed{
\varepsilon_0=
\min\left\{
\frac{1}{8C_{\mathrm{nl}}C_{\mathcal R}^2},
\frac{c_*}{4C_{\mathcal R}}
\right\}.}
\]
Any smaller positive value is also admissible. This is an exact formula in terms of the proof constants, not a numerical value: the public paper does not give certified numerical values for \(C_{\mathcal R}\), \(c_*\), or \(C_{\mathrm{nl}}\).

## 3. Cutoff-to-stability radius

Lemma 5.1 defines the divergence-free cutoff through a vector potential:
\[
 A(t,x)=\int_0^1 \sigma u^*(t,\sigma x)\times x\,d\sigma,
 \qquad
 \bar u_r(t)=\operatorname{curl}\big(\eta(\cdot/r)A(t)\big).
\]
For every \(r>0\), this field is smooth, divergence-free, equals \(u^*(t)\) on \(B_{r/2}\), and vanishes outside \(B_r\). There is a constant \(C_{\mathrm{cut}}>0\), independent of \(r\) and \(t\), such that
\[
 \|\bar u_r(t)-u^*(t)\|_{\dot H^1}
 \le C_{\mathrm{cut}}r^{-1/2},
 \qquad
 \|\bar u_r(t)\|_{L^2}\le C_{\mathrm{cut}}r^{1/2}.
\]
The first estimate is the one needed for the stability basin. The second only shows that each fixed-radius cutoff has finite \(L^2\) energy; it is not a smallness estimate.

Choose
\[
\boxed{
r\ge r_{\min}:=
\max\left\{1,
\left(\frac{2C_{\mathrm{cut}}}{\varepsilon_0}\right)^2
\right\}.}
\]
Then
\[
\|\bar u_r(0)-u^*(0)\|_{\dot H^1}
\le \frac{\varepsilon_0}{2}<\varepsilon_0.
\]
Thus \(w_0=\bar u_r(0)\) lies strictly inside the Proposition 2.1 stability ball and is smooth, compactly supported, and divergence-free.

The proposition then supplies \(\gamma\in E\) and a solution with initial datum
\[
u_0=w_0+\gamma.
\]
Proposition 4.3 specifies that \(E\) is finite-dimensional and contained in \(C^\infty_{c,\mathrm{div}}\). Consequently \(u_0\) remains smooth, compactly supported, and divergence-free.

**Important:** the cutoff \(w_0\) is not asserted to be the blow-up datum by itself. The finite-dimensional correction \(\gamma\) is essential; the theorem proves existence of a suitable correction.

## 4. Recovering the exact blow-up rate

Lemma 4.8 and the heat estimate give
\[
\|v\|_\kappa
\le 2C_{\mathcal R}\|\bar u_r(0)-u^*(0)\|_{\dot H^1}
\le C_{\mathcal R}\varepsilon_0
\]
with the half-margin radius above. For a conservative bound, the proof also permits retaining the weaker estimate
\[
\|u(t)-u^*(t)\|_{\dot H^1}
\le 2C_{\mathcal R}\varepsilon_0(1-t)^{\kappa-1/4}
\le \frac{c_*}{2}(1-t)^{-1/4},
\]
because \(4C_{\mathcal R}\varepsilon_0\le c_*\) and \(0<\kappa<1/4\). Combining with the profile lower bound yields
\[
\boxed{
\|u(t)\|_{\dot H^1}
\ge \frac{c_*}{2}(1-t)^{-1/4}.}
\]
The corresponding upper bound follows from the upper profile estimate and the same perturbation bound. The relative error is \(O((1-t)^\kappa)\), so the solution retains the profile's \((1-t)^{-1/4}\) gradient blow-up rate.

## 5. Norm bookkeeping: homogeneous versus inhomogeneous \(H^1\)

The basin condition in Proposition 2.1 is explicitly in \(\dot H^1\), equivalently the gradient seminorm \(\|\nabla(\cdot)\|_{L^2}\). Do not silently replace it with the inhomogeneous \(H^1\) norm.

For the target profile with \(R=I\), the paper notes that the reference profile has infinite energy. The cutoff itself has finite \(L^2\) norm, but the difference \(\bar u_r-u^*\) need not be in \(L^2\). The valid smallness statement is the homogeneous gradient estimate \(C_{\mathrm{cut}}r^{-1/2}\). Any transcription that prints \(H^1\) without the dot at the final cutoff step must be checked against the proposition's explicit \(\dot H^1\) hypothesis and the paper's homogeneous energy-space convention; an inhomogeneous \(H^1\) interpretation would not follow from Lemma 5.1.

## 6. Exact-arithmetic checker and limitations

The research utility dss_stability_radius_bridge.py accepts positive rational values for \(C_{\mathcal R}\), \(c_*\), \(C_{\mathrm{nl}}\), and \(C_{\mathrm{cut}}\). It computes \(\varepsilon_1\), the admissible \(\varepsilon_0\), and the least integer radius satisfying the half-margin cutoff condition using fractions.Fraction only. It verifies both stability inequalities and the squared localization inequality without floating-point square roots.

The constants are inputs, not guessed defaults. Until the certificate and the quantitative constants are released or independently bounded, the checker can validate the algebraic bridge but cannot output the paper's actual numerical radius.

For an alternative divergence-free cutoff (for example, an angular/Bogovskii construction), the same bridge applies only after an independent proof establishes a uniform bound
\[
\|\widetilde u_r-u^*(0)\|_{\dot H^1}
\le C_{\mathrm{alt}}r^{-1/2}
\]
with a justified \(C_{\mathrm{alt}}\). Substitute \(C_{\mathrm{alt}}\) for \(C_{\mathrm{cut}}\); do not transfer the vector-potential constant to a different construction.

## 7. Next mathematical obligations

1. Recover or independently bound \(C_{\mathcal R}\) from the monodromy spectral gap and the chosen spectral projection.
2. Bound \(c_*\) from the minimum of \(\|\nabla W(s)\|_2\) over one profile period.
3. Bound \(C_{\mathrm{nl}}\) from the heat-kernel bilinear estimate and the chosen \(\kappa\).
4. Bound \(C_{\mathrm{cut}}\) from \(C_W\) and the cutoff \(\eta\).
5. Once the certificate is public, independently verify the numerical inputs and run the exact-rational checker on outward-rounded rational bounds.

Passing this bridge verifies only the localization/stability implication. The decisive unresolved obligation remains the exact profile/certificate construction.
