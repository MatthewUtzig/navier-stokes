# Pointwise-in-time enstrophy stretching and Sobolev closure

**Date:** 2026-12-05
**Status:** conditional necessary estimate for a smooth unforced similarity-periodic profile. It strengthens the period-averaged mixed-moment hierarchy by retaining the exact similarity-time derivative of enstrophy. It is not a profile construction or a blow-up theorem.

## 1. Profile class and notation

Let \(W(s,y)\), \(q(s,y)\) solve the backward discretely self-similar profile equation in three dimensions,
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with period \(P\), possibly modulo a fixed proper rotation. Assume enough smoothness and spatial decay to justify the integrations by parts below, including the pressure pairing and cutoff limits.

Set
\[
\Omega=\nabla\times W,\qquad
S=\frac12(\nabla W+\nabla W^{\mathsf T}),
\]
\[
B(s)=\|\Omega(s)\|_2^2,\qquad
A(s)=\|\nabla\Omega(s)\|_2^2,\qquad
X(s)=\|\Omega(s)\|_2,\qquad
Y(s)=\|\nabla\Omega(s)\|_2.
\]
For divergence-free decaying fields, \(X=\|\nabla W\|_2\) and \(Y=\|\Delta W\|_2\).

Assume \(B(s)>0\). For a nonzero recurrent profile, the existing DSS zero-slice rigidity lemma supplies this under its explicit energy, decay, pressure, gauge, and recurrence hypotheses: a zero-gradient phase forces the whole profile to vanish. Continuity and compactness of one period then give \(\inf_s B(s)>0\). Do not use this conclusion without those hypotheses.

Write \(\langle\cdot\rangle=P^{-1}\int_0^P(\cdot)\,ds\), and define the exact instantaneous stretching balance
\[
F(s)=\nu A(s)+\frac14B(s)+\frac12B'(s),\qquad F_+(s)=\max(F(s),0).
\]

## 2. Pointwise enstrophy identity

Taking curl of the profile equation gives
\[
\partial_s\Omega-\nu\Delta\Omega+(W\cdot\nabla)\Omega
-(\Omega\cdot\nabla)W+\frac12(y\cdot\nabla)\Omega+\Omega=0.
\]
Pair with \(\Omega\) and integrate over \(\mathbb R^3\). The transport term vanishes by incompressibility. The skew part of \(\nabla W\) is orthogonal to \(\Omega\otimes\Omega\), so
\[
\int \Omega\cdot((\Omega\cdot\nabla)W)
=\int \Omega\cdot S\Omega.
\]
The dilation term contributes \(-3B/4\), and the final \(+\Omega\) contributes \(+B\). Therefore, at each similarity time,
\[
\boxed{\quad
\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy
=\frac12B'(s)+\nu A(s)+\frac14B(s)=F(s).
\quad} \tag{1}
\]
The familiar period-averaged identity follows by integrating (1) over one period and using \(B(P)=B(0)\). The pointwise identity retains information discarded by that averaging.

## 3. Pointwise-in-time Jensen lower bound

Since \(S\) is symmetric and trace-free, \(\lambda(s,y)=\lambda_{\max}(S(s,y))\ge0\). Pointwise,
\[
\Omega\cdot S\Omega\le\lambda|\Omega|^2.
\]
Consequently,
\[
\int\lambda|\Omega|^2\,dy\ge F_+(s).
\]
For every \(q\ge1\), Jensen's inequality with the finite measure \(|\Omega|^2dy\) gives
\[
\boxed{\quad
\int\lambda^q|\Omega|^2\,dy
\ge \frac{F_+(s)^q}{B(s)^{q-1}}.
\quad} \tag{2}
\]
This step uses no global \(L^\infty\) strain cap. The positive part is essential: the instantaneous stretching integral \(F(s)\) may be negative even though its period average is positive.

## 4. Sobolev upper bound and the temporal refinement

Let \(1\le q\le4\), \(r_q=12/(6-q)\), and \(\theta=q/4\). The sharp homogeneous Sobolev inequality in three dimensions is
\[
\|g\|_6\le C_S\|\nabla g\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Kato's inequality, divergence-free Plancherel, and interpolation give
\[
\|S\|_6\le C_SY,\qquad
\|\Omega\|_6\le C_SY,\qquad
\|\Omega\|_{r_q}
\le X^{1-q/4}(C_SY)^{q/4}.
\]
Because \(q/6+2/r_q=1\) and \(\lambda\le|S|_F\),
\[
\int\lambda^q|\Omega|^2
\le \|S\|_6^q\|\Omega\|_{r_q}^2
\le C_S^{3q/2}X^{2-q/2}Y^{3q/2}.
\]
Combining with (2) and averaging in \(s\) yields the new temporal refinement:
\[
\boxed{\quad
\left\langle X^{\,2-q/2}Y^{\,3q/2}\right\rangle
\ge C_S^{-3q/2}
\left\langle\frac{F_+^q}{B^{q-1}}\right\rangle,
\qquad 1\le q\le4.
\quad} \tag{3}
\]
The right-hand side retains the full time variation of \(A(s)\), \(B(s)\), and \(B'(s)\), rather than replacing them immediately by period averages.

For \(q=2\), this reads
\[
\boxed{\quad
\langle XY^3\rangle
\ge\frac{3\sqrt3\,\pi^2}{4}
\left\langle
\frac{\big(\nu A+B/4+B'/2\big)_+^2}{B}
\right\rangle.
\quad} \tag{4}
\]
Equivalently, the integrand on the right is
\[
B(s)\left(
\nu\frac{A(s)}{B(s)}+\frac14+\frac12(\log B(s))'
\right)_+^2.
\]

## 5. Dominance over the period-averaged hierarchy

Weighted Hölder gives, whenever \(\langle F\rangle>0\),
\[
\left\langle\frac{F_+^q}{B^{q-1}}\right\rangle
\ge
\frac{\langle F\rangle^q}{\langle B\rangle^{q-1}}.
\]
For an exact periodic profile,
\[
\langle F\rangle=\nu\langle A\rangle+\frac14\langle B\rangle.
\]
Thus (3) implies the earlier period-averaged bound
\[
\left\langle X^{\,2-q/2}Y^{\,3q/2}\right\rangle
\ge C_S^{-3q/2}
\frac{(\nu\langle A\rangle+\langle B\rangle/4)^q}
{\langle B\rangle^{q-1}}.
\]
The refinement is never weaker and is strictly stronger if \(F<0\) on a set of positive time measure or, for \(q>1\), if \(F/B\) is not almost everywhere constant. Equality in the weighted-Hölder comparison requires \(F\ge0\) almost everywhere and \(F/B\) constant almost everywhere.

This gives a directly certificate-checkable temporal Jensen gap. A candidate profile with large oscillations in its instantaneous enstrophy balance must pay for them in the mixed Sobolev moment.

## 6. Finite-window form

For an interval \(I=[s_0,s_1]\) of length \(L\), assume \(B>0\) throughout \(I\) and the same pointwise profile identity holds. With \(\langle G\rangle_I=L^{-1}\int_I G(s)\,ds\), (3) holds with period averages replaced by interval averages:
\[
\left\langle X^{\,2-q/2}Y^{\,3q/2}\right\rangle_I
\ge C_S^{-3q/2}
\left\langle\frac{F_+^q}{B^{q-1}}\right\rangle_I.
\]
The endpoint term is explicit:
\[
\langle F\rangle_I
=\nu\langle A\rangle_I+\frac14\langle B\rangle_I
+\frac{B(s_1)-B(s_0)}{2L}.
\]
If this mean is positive, weighted Hölder gives the corresponding finite-window lower bound
\[
\left\langle\frac{F_+^q}{B^{q-1}}\right\rangle_I
\ge\frac{\langle F\rangle_I^q}{\langle B\rangle_I^{q-1}}.
\]
This retains the endpoint enstrophy defect instead of assuming exact periodicity. An approximate profile with a nonzero PDE residual needs an additional residual-pairing term; it is not covered by (1) without that correction.

## 7. Scope and next use

- This is a necessary estimate for the stated smooth, decaying unforced profile class, not a construction of a profile.
- It improves the earlier mixed-moment lower bound by preserving instantaneous enstrophy growth/decay.
- It can reject a validated profile if an outward-rounded upper bound for the left-hand mixed moment falls below a certified lower bound for the right-hand temporal moment.
- It does not turn finite-grid samples, truncated spatial integrals, or ordinary floating-point derivatives into rigorous global bounds.
- The analytic Sobolev inequalities, spatial tails, pressure cancellation, positivity of \(B\), and exact profile equation remain proof obligations.

## 8. Exact-rational companion

Run:
`python3 -B research/check_pointwise_temporal_enstrophy_closure.py`

The checker verifies the weighted temporal Jensen inequality, its equality and strict-gap examples, the finite-window endpoint algebra, and the exact Sobolev exponent bookkeeping. It does not verify the PDE hypotheses, spatial tails, or a numerical profile certificate.

---
