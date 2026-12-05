# Dilation-defect closure for the temporal strain second moment

**Status:** conditional analytic estimate; not a claim that the candidate profile satisfies the new hypothesis.  
**Target:** replace the unclosed cubic temporal dissipation moment in `WEIGHTED_STRAIN_SECOND_MOMENT_TEMPORAL_OBSTRUCTION.md` by a directly certifiable norm of the *combined similarity transport derivative*.

## 1. Profile equation and notation

Use the profile normalization audited in `SIMILARITY_PROFILE_EQUATION_AUDIT.md`:

[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
]

Define the similarity transport operator

[
\mathcal T W
:=\partial_s W+\frac12(y\cdot\nabla W+W).
]

Let

[
X(s):=\|\nabla W(s)\|_2,\qquad
Y(s):=\|\Delta W(s)\|_2,\qquad
X_*:=\operatorname*{ess\,sup}_{s\in[0,P]}X(s),
]

and let (C_S) be the homogeneous Sobolev constant used in
`VORTICITY_SOBOLEV_MOMENT_HIERARCHY.md):

[
\|f\|_6\le C_S\|\nabla f\|_2,
\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
]

For divergence-free (W), Plancherel gives
(|\nabla^2W\|_2=\|\Delta W\|_2=Y), and hence

[
\|W\|_6\le C_S X,
\qquad
\|\nabla W\|_6\le C_S Y.
]

## 2. Main estimate: control of (Y) by the combined transport derivative

**Proposition.** Suppose (W(s,cdot)) is divergence-free and sufficiently regular for the projected profile equation and the displayed Sobolev estimates. For almost every (s),

[
Y(s)\le
\frac{2}{\nu}\|\mathcal T W(s)\|_2
+\frac{C_S^3}{\nu^2}X(s)^3.
\tag{2.1}
]

**Proof.** Apply the Leray projector (mathbb P) to the profile equation. Since
(partial_sW), (Delta W), and ((y\cdot\nabla+1)W) are divergence-free, while
(mathbb P\nabla q=0),

[
\mathcal T W-\nu\Delta W
+\mathbb P((W\cdot\nabla)W)=0.
]

The (L^2) operator norm of (mathbb P) is at most one. Thus

[
\nu Y
\le \|\mathcal T W\|_2
+\|(W\cdot\nabla)W\|_2.
]

Hölder, interpolation, and Sobolev give

[
\begin{aligned}
\|(W\cdot\nabla)W\|_2
&\le \|W\|_6\|\nabla W\|_3\\
&\le \|W\|_6
  \|\nabla W\|_2^{1/2}\|\nabla W\|_6^{1/2}\\
&\le C_S^{3/2}X^{3/2}Y^{1/2}.
\end{aligned}
]

Use the exact Young inequality

[
a\sqrt{Y}\le \frac{\nu}{2}Y+\frac{a^2}{2\nu}
]

with (a=C_S^{3/2}X^{3/2}). Rearranging yields (2.1). (square)

For an approximate profile satisfying

[
\mathcal T W-\nu\Delta W
+\mathbb P((W\cdot\nabla)W)=R,
]

the same proof gives (2.1) with
(|\mathcal T W\|_2) replaced by
(|\mathcal T W\|_2+|R\|_2).

## 3. The cubic temporal dissipation moment closes conditionally

Define

[
Z_3:=\|\mathcal T W\|_{L^3([0,P];L^2(\mathbb R^3))}.
]

Taking the (L^3_s) norm of (2.1) and using (X(s)\le X_*),

[
\boxed{
\|Y\|_{L^3_s}
\le \frac{2}{\nu}Z_3
+\frac{C_S^3}{\nu^2}P^{1/3}X_*^3.
}
\tag{3.1}
]

For the approximate profile, replace (Z_3) by
(Z_3+\|R\|_{L^3_sL^2_y}).

Now use the established pointwise estimate from
`WEIGHTED_STRAIN_SECOND_MOMENT_TEMPORAL_OBSTRUCTION.md`:

[
I(s):=\int_{\mathbb R^3}|\Omega|^2\lambda_{\max}(S)^2\,dy
\le C_* X(s)Y(s)^3,
\qquad C_*:=\sqrt2\,C_S^3C_G^2,
]

where (C_G) is the Gagliardo–Nirenberg constant fixed in that note. Let

[
B_0:=\int_0^P X(s)^2\,ds>0,
\qquad
Q_P:=\frac{\int_0^P I(s)\,ds}{B_0}.
]

Then

[
\boxed{
Q_P\le
C_*\frac{X_*}{B_0}
\left(
\frac{2}{\nu}Z_3
+\frac{C_S^3}{\nu^2}P^{1/3}X_*^3
\right)^3.
}
\tag{3.2}
]

This is a profile-specific upper bound for the weighted strain second moment. It replaces the previously unclosed (int_0^P Y(s)^3ds) by (Z_3), (X_*), and the nonzero enstrophy denominator (B_0).

The useful new certificate target is therefore not separate bounds on
(partial_sW) and (y\cdot\nabla W), but a bound on their combined operator
(mathcal T W). The two terms can fail to be spatially (L^2) separately when (W) has an (r^{-1}) tail, even when their sum has cancellation.

## 4. Far-field transport law for an (r^{-1}) log-periodic tail

Suppose the candidate has a differentiable far-field expansion

[
W(s,r\theta)
=r^{-1}\Phi(s,\rho,\theta)+O(r^{-2}),
\qquad \rho=\log r,
]

where the (O(r^{-2})) remainder and its (s)- and (r\partial_r)-derivatives are uniform on one similarity period. Direct differentiation gives

[
\mathcal T W(s,r\theta)
=r^{-1}
\left(\partial_s+\frac12\partial_\rho\right)
\Phi(s,\rho,\theta)+O(r^{-2}).
\tag{4.1}
]

If (mathcal T W\in L^2([0,P]\times\mathbb R^3)), the leading coefficient must vanish:

[
\boxed{
\left(\partial_s+\frac12\partial_\rho\right)
\Phi=0.
}
\tag{4.2}
]

Indeed, a nonzero coefficient periodic in (ho) gives a radial contribution proportional to
(int_R^\infty |G(\log r)|^2dr), which diverges. The (O(r^{-2})) remainder is spatially square-integrable.

The characteristic form of (4.2) is

[
\Phi(s,\rho,\theta)=\Psi(\rho-s/2,\theta).
\tag{4.3}
]

If the profile is discretely periodic up to an orthogonal map (Q),

[
\Phi(s+P,\rho,\theta)
=Q\Phi(s,\rho,Q^{-1}\theta),
]

then (4.3) implies the compatibility condition

[
\boxed{
\Psi(\xi-P/2,\theta)
=Q\Psi(\xi,Q^{-1}\theta).
}
\tag{4.4}
]

This does **not** force (Psi) to be constant in log-radius. It says that any leading log-periodic tail must be transported along the similarity characteristics and must satisfy the DSS/isometry compatibility (4.4).

## 5. What this advances—and what it does not

1. It gives a rigorous conditional route from a norm of the natural similarity transport derivative to the cubic temporal dissipation moment needed by the weighted-strain estimate.
2. It identifies a better numerical-certificate target: (Z_3), rather than separate norms of (partial_sW) and (y\cdot\nabla W).
3. It supplies a far-field compatibility test for any proposed (r^{-1}) log-periodic trace.
4. It does **not** prove that the candidate profile has finite (Z_3), nor does it establish profile existence or Navier–Stokes blow-up independently of the underlying certificate.

## 6. Next falsifiable checks

- Determine whether the paper's profile regularity theorem or the certificate gives a uniform (L^3_sL^2_y) bound on (mathcal T W).
- If only a residual is available, compute the projected residual in the same norm and insert it into (3.1)–(3.2).
- Check whether the certified far-field coefficients satisfy (4.2) and the DSS/isometry condition (4.4).
- If (Z_3) cannot be bounded, construct a smooth divergence-free family with bounded (X_*), (B_0), and profile residual but unbounded (Z_3) or (Q_P), to identify the missing control.

This is an intermediate closure lemma, not a claimed solution of the Millennium problem.


## 7. C1-decay and energy norms alone do not control (Z_3)

The paper's stated profile decay bounds control (W), (
abla W), and (
abla q), but do not explicitly state a quantitative (L^3_sL^2_y) bound for (mathcal T W) or a uniform second-derivative bound. The following family shows that such a bound cannot be inferred from those C1 and weak-profile norms alone.

Choose nonzero divergence-free
(psi,\phi\in C_c^\infty(\mathbb R^3;\mathbb R^3)) with
(operatorname{supp}\psi\subset B(0,1/2)),
(operatorname{supp}\phi\subset\{1<|z|<2\}), and
((z\cdot\nabla+1)\phi\not\equiv0). Such fields can be obtained as curls of compactly supported vector potentials.

For (R\ge2), set

[
W_R(s,y)=\psi(y)+R^{-1}\phi(y/R),
\]

independent of (s), and take (q_R=0). The two supports are disjoint. Each (W_R) is smooth, divergence-free, and periodic in (s) with every period.

The weighted pointwise bounds are uniform in (R):

[
|W_R(y)|\le C\langle y\rangle^{-1},
\qquad
|\nabla W_R(y)|\le C\langle y\rangle^{-2},
\qquad
|\nabla q_R(y)|=0.
]

The weak-profile norms are also uniformly bounded:

[
\sup_R\|W_R\|_6<\infty,
\qquad
0<c\le\|\nabla W_R\|_2\le C,
\qquad
\sup_R\|\nabla^2W_R\|_2<\infty.
]

The lower bound on (|\nabla W_R\|_2) comes from the fixed inner field (psi), so
(B_0=P\|\nabla W_R\|_2^2) stays bounded away from zero.

But the outer annulus scales as

[
\begin{aligned}
\|R^{-1}\phi(\cdot/R)\|_6
  &=R^{-1/2}\|\phi\|_6,\\
\|\nabla(R^{-1}\phi(\cdot/R))\|_2
  &=R^{-1/2}\|\nabla\phi\|_2,\\
\|\nabla^2(R^{-1}\phi(\cdot/R))\|_2
  &=R^{-3/2}\|\nabla^2\phi\|_2,\\
\|\mathcal T(R^{-1}\phi(\cdot/R))\|_2
  &=\frac12R^{1/2}\|(z\cdot\nabla+1)\phi\|_2.
\end{aligned}
]

Consequently,

[
Z_3(W_R)=P^{1/3}\|\mathcal T W_R\|_2
\sim c_\phi P^{1/3}R^{1/2}\longrightarrow\infty,
]

while the displayed C1 weighted bounds, (X_*), (B_0), and the time-integrated (H^2) bound remain uniformly controlled.

This family is **not** a solution of the profile equation. Its projected profile residual

[
\mathcal R_R=\mathcal T W_R-\nu\Delta W_R
+\mathbb P((W_R\cdot\nabla)W_R)
]

has norm growing like (R^{1/2}): the transport term grows like (R^{1/2}), whereas the outer-shell Laplacian and quadratic terms are (O(R^{-3/2})) in (L^2). Thus the example does not challenge the PDE theorem. It proves the narrower and useful statement that the theorem's listed C1/energy bounds alone cannot supply (Z_3); one must use additional PDE structure or a quantitative residual/derivative estimate.

This makes the next certificate audit precise: locate a bound on the combined transport derivative, on the projected residual together with enough elliptic control, or on a stronger second-derivative norm. Do not infer (Z_3<\infty) merely from the stated C1 decay.
