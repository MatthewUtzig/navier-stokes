# A weighted-\(L^2\) no-zero-phase lemma for backward DSS profiles

**Date:** 2026-12-06  
**Status:** conditional analytic lemma; independent proof audit required.  
**Objective:** derive a uniform-in-phase lower bound for the gradient of a nontrivial backward discretely self-similar (DSS) profile.

## 1. Why this lemma matters

The certificate-to-gradient argument in `CERTIFICATE_TO_PHYSICAL_GRADIENT_BLOWUP_COEFFICIENT_20261206.md` gives a positive period-averaged gradient norm. By itself, that yields a nonzero phase and a subsequential physical blowup coefficient.

A stronger conclusion is possible if a smooth DSS profile cannot have a zero time slice. Relative periodicity then makes the spatial gradient norm a positive continuous periodic function, so it has a strictly positive minimum over one period. Combined with the profile-tracking conclusion, this gives a lower blowup-rate bound at every sufficiently late time, not only along a selected sequence.

The key step is a weighted-\(L^2\) forward uniqueness estimate for the profile equation, comparing the profile with the zero solution.

## 2. Hypotheses

Assume \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) is a smooth divergence-free solution of the unit-viscosity profile equation

\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\tag{2.1}
\]

Assume the uniform profile decay

\[
|W(s,y)|\leq C(1+|y|)^{-1},
\qquad
|\nabla W(s,y)|\leq C(1+|y|)^{-2},
\tag{2.2}
\]

together with the additional smoothness/derivative decay needed to justify cutoff integration by parts in (2.1).

Use the canonical decaying pressure normalization

\[
q=R_iR_j(W_iW_j)
\tag{2.3}
\]

up to the immaterial sign convention for the Riesz transforms. Any harmonic pressure component must be shown to vanish under the paper's decay and normalization assumptions.

Assume relative periodicity: for some \(S>0\) and orthogonal \(R\),

\[
W(s+S,y)=R\,W(s,R^{-1}y).
\tag{2.4}
\]

The profile is assumed nontrivial: \(W\not\equiv0\).

## 3. A weighted space adapted to the \(1/r\) tail

Choose

\[
\rho(y)=\frac{1}{1+|y|^2}.
\tag{3.1}
\]

This weight is comparable to \((1+|y|)^{-2}\) and belongs to the Muckenhoupt \(A_2\) class in \(\mathbb R^3\), since the power exponent \(-2\) lies in \((-3,3)\).

The profile decay gives

\[
E(s):=\int_{\mathbb R^3}\rho(y)|W(s,y)|^2\,dy<\infty,
\tag{3.2}
\]

and

\[
D(s):=\int_{\mathbb R^3}\rho(y)|\nabla W(s,y)|^2\,dy<\infty.
\tag{3.3}
\]

For example, the radial tail of (3.2) is bounded by

\[
C\int_1^\infty
r^2\cdot r^{-2}\cdot r^{-2}\,dr
=
C\int_1^\infty r^{-2}\,dr<\infty.
\]

Also \(W\otimes W\in L^2(\rho)\), because

\[
\int_{\mathbb R^3}\rho|W|^4\,dy
\lesssim
\int_1^\infty r^2\cdot r^{-2}\cdot r^{-4}\,dr
<\infty.
\]

The elementary weight identities are

\[
\nabla\log\rho=-\frac{2y}{1+|y|^2},
\qquad
\|\nabla\log\rho\|_\infty\leq1,
\tag{3.4}
\]

and

\[
\frac{\operatorname{div}(\rho y)}{\rho}
=3+y\cdot\nabla\log\rho
=\frac{3+|y|^2}{1+|y|^2}\in[1,3].
\tag{3.5}
\]

The Riesz transforms are bounded on \(L^2(\rho)\) by the weighted Calderón–Zygmund theorem for \(A_2\) weights. Therefore, writing \(M_I=\sup_{s\in I}\|W(s)\|_\infty\) on a finite time interval \(I\),

\[
\begin{aligned}
\|q(s)\|_{L^2(\rho)}
&\leq C_\rho\|W(s)\otimes W(s)\|_{L^2(\rho)}\\
&\leq C_\rho\|W(s)\|_\infty\|W(s)\|_{L^2(\rho)}.
\end{aligned}
\tag{3.6}
\]

Here \(C_\rho\) depends only on the \(A_2\) characteristic of the fixed weight.

## 4. Weighted energy estimate

Multiply (2.1) by \(\rho W\), integrate over space, and use cutoffs before passing to the limit. The decay in (2.2), together with the stated derivative assumptions, is intended to make the boundary terms vanish.

Write the four non-time terms as linear drift/damping, diffusion, convection, and pressure.

### 4.1 Linear drift and damping

Using (3.5),

\[
\begin{aligned}
L(s)
&=\int \rho W\cdot
\left(\frac12W+\frac12(y\cdot\nabla)W\right)\,dy\\
&=\int \rho|W|^2
\left(\frac12-\frac14
\frac{3+|y|^2}{1+|y|^2}\right)\,dy\\
&=\int \rho|W|^2
\frac{|y|^2-1}{4(1+|y|^2)}\,dy.
\end{aligned}
\]

Consequently,

\[
|L(s)|\leq\frac14 E(s).
\tag{4.1}
\]

### 4.2 Diffusion

Integration by parts gives

\[
-\int \rho W\cdot\Delta W
=
D(s)+\int \rho\, W\cdot
\big((\nabla\log\rho)\cdot\nabla W\big)\,dy.
\]

By (3.4) and Young's inequality,

\[
-\int \rho W\cdot\Delta W
\geq\frac12D(s)-\frac12E(s).
\tag{4.2}
\]

### 4.3 Convection

Since \(\nabla\cdot W=0\),

\[
\begin{aligned}
N(s)
&=\int \rho W\cdot(W\cdot\nabla W)\,dy\\
&=\frac12\int \rho W\cdot\nabla|W|^2\,dy\\
&=-\frac12\int \rho |W|^2
W\cdot\nabla\log\rho\,dy.
\end{aligned}
\]

Thus

\[
|N(s)|\leq\frac12\|W(s)\|_\infty E(s).
\tag{4.3}
\]

### 4.4 Pressure

Using \(\nabla\cdot W=0\),

\[
\int \rho W\cdot\nabla q\,dy
=
-\int \rho q\,W\cdot\nabla\log\rho\,dy.
\]

Equations (3.4) and (3.6) imply

\[
\left|\int \rho W\cdot\nabla q\,dy\right|
\leq C_\rho\|W(s)\|_\infty E(s).
\tag{4.4}
\]

### 4.5 Gronwall inequality

Combining (4.1)–(4.4) with (2.1), there is a constant \(C_\rho'>0\), depending only on the fixed weight and its Riesz-transform bound, such that

\[
\boxed{
\frac12E'(s)+\frac12D(s)
\leq C_\rho'\big(1+\|W(s)\|_\infty\big)E(s).
}
\tag{4.5}
\]

On every compact \(s\)-interval, smoothness and decay give a finite bound for \(\|W(s)\|_\infty\). Gronwall therefore proves:

**Weighted forward uniqueness against zero.** If \(W(s_0,\cdot)=0\), then \(E(s_0)=0\), and (4.5) implies \(E(s)=0\) for every \(s\geq s_0\). Since \(\rho>0\), \(W(s,\cdot)=0\) for every \(s\geq s_0\).

## 5. No-zero-phase consequence

Suppose \(W(s_0,\cdot)=0\). By weighted forward uniqueness, \(W(s,\cdot)=0\) for all \(s\geq s_0\).

For any \(s\in\mathbb R\), choose an integer \(n\) sufficiently large that \(s+nS\geq s_0\). Iterating (2.4),

\[
W(s+nS,y)=R^nW(s,R^{-n}y).
\]

The left side is zero, so \(W(s,\cdot)=0\). This contradicts \(W\not\equiv0\).

Therefore a nontrivial profile has no zero time slice. If

\[
F(s)=\|\nabla W(s,\cdot)\|_{L^2_y}
\]

vanished at some \(s_0\), smoothness would imply that \(W(s_0,\cdot)\) is spatially constant; the decay (2.2) forces that constant to be zero. Hence

\[
F(s)>0\qquad\text{for every }s.
\tag{5.1}
\]

Smoothness and the uniform decay imply continuity of \(F\). Relative periodicity and orthogonality of \(R\) imply \(F(s+S)=F(s)\). Compactness of one period now gives

\[
\boxed{
m_*:=\min_{s\in[0,S]}F(s)>0.
}
\tag{5.2}
\]

This is a qualitative, not yet computable, lower bound.

## 6. Consequence for the physical blowup rate

Let \(U(s)\) be the solution in backward similarity variables. If the profile-tracking theorem gives

\[
\|\nabla(U(s)-W(s))\|_{L^2_y}\longrightarrow0,
\]

then (5.2) yields

\[
\liminf_{s\to\infty}
\|\nabla U(s)\|_{L^2_y}\geq m_*>0.
\]

Under the physical scaling

\[
\|\nabla_xu(t)\|_{L^2_x}
=(T-t)^{-1/4}\|\nabla_yU(s)\|_{L^2_y},
\]

we obtain

\[
\boxed{
\liminf_{t\uparrow T}
(T-t)^{1/4}\|\nabla u(t)\|_{L^2_x}
\geq m_*>0.
}
\tag{6.1}
\]

Thus, conditional on the exact profile and the tracking theorem, the lower \((T-t)^{-1/4}\) rate holds uniformly at all sufficiently late times, not merely along a phase subsequence.

The certificate-to-gradient result in PR #782 supplies a direct route to \(W\not\equiv0\). This weighted uniqueness lemma would upgrade that nontriviality to (5.2).

## 7. Proof obligations and limitations

This is a proof route to audit, not yet an accepted theorem. The following details must be checked against the exact profile class and paper:

1. The stated \(1/r\) and \(1/r^2\) decay, together with higher derivative bounds, must justify every cutoff limit in the weighted energy identity.
2. The pressure normalization must imply (2.3), with no nonzero harmonic gradient component.
3. The \(A_2\)-weighted Riesz-transform estimate must be applied to the actual pressure tensor \(W\otimes W\), which must belong to \(L^2(\rho)\).
4. The profile must be smooth enough in \(s,y\) for \(E'(s)\) and the integrations by parts.
5. The profile-tracking theorem must give convergence in the global \(\dot H^1\) norm used in (6.1).

The lemma does not establish the missing numerical certificate, profile existence, or the upper blowup-rate bound. It gives a separate analytic route to the lower-rate half once those ingredients are available.

## 8. Relationship to the certificate coefficient

The period-average receipt in `CERTIFICATE_TO_PHYSICAL_GRADIENT_BLOWUP_COEFFICIENT_20261206.md` proves that the exact profile is nontrivial and supplies a positive subsequential coefficient.

The present lemma uses only that nontriviality, the profile decay, the canonical pressure representation, and relative periodicity. It yields existence of a positive phase minimum \(m_*\), but does not compute it.

A future certificate extension could attempt to produce a phase-uniform interval lower bound for \(F(s)\), which would turn \(m_*\) into an explicit rational lower enclosure. The current period-averaged certificate condition alone does not provide that number.

## Reproduction

Run the dependency-free exact-rational regression checks for the weight identities:

`python3 -B -m unittest research.test_dss_profile_weighted_uniqueness_algebra -v`

These tests check the algebraic coefficients at rational sample points. The proof for all radii is the explicit factorization in (3.4)–(3.5), not the finite test grid. The tests do not verify the weighted Calderón–Zygmund theorem or the profile hypotheses.

## References

- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (2026), profile equation, decay hypotheses, Theorem 7.1, and Theorem 1.1.
- B. Muckenhoupt, *Weighted norm inequalities for the Hardy maximal function*, Transactions of the AMS 165 (1972), 207–226.
- B. Muckenhoupt and R. Wheeden, *Weighted norm inequalities for singular and fractional integrals*, Transactions of the AMS 161 (1971), 249–258.
- The certificate-to-gradient coefficient note and exact-rational receipt checker merged in PR #782.
