# Residual-aware pointwise temporal enstrophy/Sobolev closure

**Date:** 2026-12-05
**Status:** exact conditional a posteriori inequality for approximate unforced DSS profiles; not a profile construction or blow-up theorem.

## 1. Purpose and hypotheses

The pointwise temporal enstrophy/Sobolev closure gives a stronger mixed-moment lower bound for an exact similarity-periodic profile. Numerical searches, however, produce approximate profiles with a nonzero velocity-equation residual. This note combines the pointwise time refinement with the residual-aware vorticity identity, retaining both the instantaneous enstrophy derivative and a certified residual budget.

Let \(W(s,y)\) be smooth and divergence-free on \(\mathbb R^3\), with pressure \(q\), and define
\[
\mathcal R=\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q.
\]
Thus \(\mathcal R=0\) is the exact backward similarity-profile equation; here \(\mathcal R\) is allowed to be nonzero. Assume spatial decay and time regularity sufficient for all curl integrations by parts, Sobolev inequalities, and cutoff limits below.

Set
\[
\Omega=\nabla\times W,\qquad
S=\frac12(\nabla W+\nabla W^{\mathsf T}),
\]
\[
B(s)=\|\Omega(s)\|_2^2,\quad A(s)=\|\nabla\Omega(s)\|_2^2,\quad
X(s)=\sqrt{B(s)},\quad Y(s)=\sqrt{A(s)}.
\]
Assume \(B(s)>0\) throughout the time interval under consideration. For a nonzero exact periodic DSS profile this follows from the existing zero-slice rigidity result under its stated hypotheses. For an approximate numerical profile, a positive lower enclosure for \(B(s)\) is an additional certificate obligation.

## 2. Exact residual-aware pointwise enstrophy identity

Curling the residual equation gives
\[
\nabla\times\mathcal R
=\partial_s\Omega-\nu\Delta\Omega+(W\cdot\nabla)\Omega
-(\Omega\cdot\nabla)W+\frac12(y\cdot\nabla)\Omega+\Omega.
\]
Pair with \(\Omega\) in space. The transport term vanishes; the similarity drift contributes \(-3B/4\), while the final \(+\Omega\) contributes \(+B\). Define
\[
T(s)=\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy,\qquad
\delta(s)=\langle\nabla\times\mathcal R,\Omega\rangle.
\]
Then
\[
\boxed{\quad
T(s)=\nu A(s)+\frac14B(s)+\frac12B'(s)-\delta(s).
\quad} \tag{1}
\]
Write \(F(s)=\nu A(s)+B(s)/4+B'(s)/2\), so \(T=F-\delta\). The residual sign in (1) is essential.

## 3. Two dual residual bounds

For smooth decaying fields,
\[
\delta(s)=\langle\nabla\times\mathcal R,\Omega\rangle
=\langle\mathcal R,\nabla\times\Omega\rangle
=\langle P\mathcal R,\nabla\times\Omega\rangle,
\]
where \(P\) is the Leray projection. Since \(\nabla\cdot W=0\),
\[
\nabla\times\Omega=-\Delta W,\qquad
\|\nabla\times\Omega\|_2=\|\nabla\Omega\|_2=Y.
\]
Consequently, whenever the indicated norms are finite,
\[
|\delta(s)|\le X(s)\,\epsilon_c(s),\qquad
|\delta(s)|\le Y(s)\,\epsilon_P(s),
\]
where
\[
\epsilon_c(s)=\|\nabla\times\mathcal R(s)\|_2,\qquad
\epsilon_P(s)=\|P\mathcal R(s)\|_2.
\]
If both are certified, define the sharper combined residual allowance
\[
\boxed{\quad \eta(s)=\min\{X(s)\epsilon_c(s),Y(s)\epsilon_P(s)\}.\quad} \tag{2}
\]
If only one residual norm is available, use its corresponding bound instead. The Leray projection removes any pressure-gradient component; the curl norm does so as well.

From \(T=F-\delta\) and \(|\delta|\le\eta\),
\[
T(s)\ge F(s)-\eta(s).
\]

## 4. Residual-aware pointwise Jensen and Sobolev closure

Because \(S\) is symmetric and trace-free, \(\lambda(s,y)=\lambda_{\max}(S(s,y))\ge0\). Also
\[
\Omega\cdot S\Omega\le\lambda|\Omega|^2,\qquad
\int\lambda|\Omega|^2\,dy\ge T(s).
\]
Thus
\[
\int\lambda|\Omega|^2\,dy\ge(F(s)-\eta(s))_+.
\]
For every \(q\ge1\), Jensen with the measure \(|\Omega|^2dy\) gives
\[
\int\lambda^q|\Omega|^2\,dy
\ge\frac{(F(s)-\eta(s))_+^q}{B(s)^{q-1}}. \tag{3}
\]

For \(1\le q\le4\), set \(r_q=12/(6-q)\). The sharp three-dimensional Sobolev inequality and Kato/interpolation yield
\[
\int\lambda^q|\Omega|^2
\le C_S^{3q/2}X^{2-q/2}Y^{3q/2},
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Combining with (3), on any interval \(I\) where \(B>0\),
\[
\boxed{\quad
\left\langle X^{\,2-q/2}Y^{\,3q/2}\right\rangle_I
\ge C_S^{-3q/2}
\left\langle\frac{(F-\eta)_+^q}{B^{q-1}}\right\rangle_I,
\qquad 1\le q\le4.
\quad} \tag{4}
\]
Here \(\langle G\rangle_I=|I|^{-1}\int_I G(s)\,ds\). This is the pointwise temporal refinement with an explicit a posteriori residual penalty.

For \(q=2\),
\[
\boxed{\quad
\langle XY^3\rangle_I
\ge\frac{3\sqrt3\,\pi^2}{4}
\left\langle
\frac{\big(\nu A+B/4+B'/2-\eta\big)_+^2}{B}
\right\rangle_I.
\quad} \tag{5}
\]

## 5. Finite-window endpoint and residual budget

Integrating \(F-\eta\) over \(I=[s_0,s_1]\), \(L=s_1-s_0\), gives
\[
\langle F-\eta\rangle_I
=\nu\langle A\rangle_I+\frac14\langle B\rangle_I
+\frac{B(s_1)-B(s_0)}{2L}-\langle\eta\rangle_I.
\]
Weighted Hölder applied to (4) therefore gives
\[
\boxed{\quad
\left\langle X^{\,2-q/2}Y^{\,3q/2}\right\rangle_I
\ge C_S^{-3q/2}
\frac{\big(\langle F-\eta\rangle_I\big)_+^q}
{\langle B\rangle_I^{q-1}}.
\quad} \tag{6}
\]
No periodicity is assumed in (6); the endpoint enstrophy defect is explicit. For a periodic or orthogonally recurrent profile, \(B(s_1)=B(s_0)\) over one period, so the endpoint term vanishes.

If only space-time RMS residual bounds are available, define
\[
\epsilon_{c,\mathrm{rms}}=
\left\langle\epsilon_c^2\right\rangle_I^{1/2},\qquad
\epsilon_{P,\mathrm{rms}}=
\left\langle\epsilon_P^2\right\rangle_I^{1/2}.
\]
Cauchy–Schwarz and (2) imply
\[
\langle\eta\rangle_I
\le\min\left\{
\sqrt{\langle B\rangle_I}\,\epsilon_{c,\mathrm{rms}},
\sqrt{\langle A\rangle_I}\,\epsilon_{P,\mathrm{rms}}
\right\}, \tag{7}
\]
when both residual norms are available. Thus the mean enstrophy source survives the residual budget whenever
\[
\nu\langle A\rangle_I+\frac14\langle B\rangle_I
+\frac{B(s_1)-B(s_0)}{2L}
>
\min\left\{
\sqrt{\langle B\rangle_I}\,\epsilon_{c,\mathrm{rms}},
\sqrt{\langle A\rangle_I}\,\epsilon_{P,\mathrm{rms}}
\right\}.
\]
This is a quantitative threshold for whether a computed approximate profile has a residual small enough for the enstrophy balance to force positive stretching.

## 6. Exact periodic-profile fallback

For a period \(P\), write \(\bar A=\langle A\rangle\), \(\bar B=\langle B\rangle\), and \(\bar\eta=\langle\eta\rangle\). Then
\[
\boxed{\quad
\left\langle X^{\,2-q/2}Y^{\,3q/2}\right\rangle
\ge C_S^{-3q/2}
\frac{(\nu\bar A+\bar B/4-\bar\eta)_+^q}{\bar B^{q-1}}.
\quad} \tag{8}
\]
When \(\mathcal R=0\), \(\eta=0\) and (8) reduces to the period-averaged exact-profile bound. If pointwise residual enclosures are available, (4) is at least as informative as this mean-only fallback.

## 7. Certificate protocol and limitations

A validated approximate profile should report:
1. a positive lower enclosure for \(B(s)\) on the interval;
2. enclosures for \(A(s)\), \(B(s)\), and \(B'(s)\);
3. pointwise or time-cell upper bounds for \(\|\operatorname{curl}\mathcal R\|_2\) and/or \(\|P\mathcal R\|_2\);
4. the derived \(\eta(s)\) and the positive-part lower moment in (4);
5. endpoint enclosures for \(B(s_0),B(s_1)\), or certified period closure;
6. spatial-tail and cutoff errors that justify the integrations by parts and Sobolev estimates.

A sampled residual is not a rigorous norm bound. Ordinary floating-point values are not outward-rounded enclosures. If only a global RMS residual is available, use (7) and (8), not an invented pointwise residual bound. If \(B\) can vanish, the denominator in (4) is not justified; first establish a positive lower bound or use a separate nonvanishing argument.

This result does not prove that an approximate profile can be corrected to an exact one, that the profile has the required stability, or that it matches smooth finite-energy initial data. It supplies a sharper, falsifiable necessary inequality for approximate-profile validation.

**Classification:** exact conditional residual identity plus pointwise a posteriori Sobolev/Jensen bound; not a blow-up theorem.

---
