# NS-28 — Distribution-weighted DSS Betchov fourth-moment gap

- **Status:** R1, conditional analytic lemma; independent review pending.
- **Date:** 2026-12-06.
- **Task:** NS-28, child of the DSS profile-existence program (NS-04); related to the Betchov sign audit (NS-16).
- **Branch:** `research/NS-28-dss-betchov-distribution-weighted-20261206`.
- **Base at final branch synchronization:** `9d0a11f0a81ea484b4158685a7e4896a23a67216`.

## 1. Result

This note refines the universal DSS fourth-moment lower bound by retaining the strain-eigenvalue distribution instead of replacing its pointwise geometric factor by its global maximum. The resulting universal coefficient (39/4) is (26/17) times the immediately preceding (51/8) coefficient (a 52.9% increase); it is (104/59) times the older (177/32) coefficient (a 76.3% increase).

Let (W(y,s)) be an (S)-periodic, divergence-free whole-space DSS profile, let
[
\Omega=\nabla\times W,\qquad
S_W=\tfrac12(\nabla W+\nabla W^T),\qquad
s_W=|S_W|,\qquad Y=|\Omega|^2,
]
and write (langle f
angle=S^{-1}\int_0^S f(s)\,ds). Define
[
A=\left\langle\int_{\mathbb R^3}|\nabla\Omega|^2\right\rangle,
\quad B=\left\langle\int_{\mathbb R^3}|\Omega|^2\right\rangle,
\quad M_4=\left\langle\int_{\mathbb R^3}|\nabla W|^4\right\rangle.
]
For a solenoidal profile residual (F), set
[
F_2=\left\langle\int|F|^2\right\rangle^{1/2},
\qquad Q=\nu A+\tfrac14B-F_2\sqrt A.
]
Assume (A,B,M_4,F_2) are finite, (B>0), (Q>0), and the cutoff/decay hypotheses needed for the residual-corrected enstrophy identity, the integrated Betchov identity, and the parent fourth-moment decomposition hold.

On (E=\{\operatorname{tr}(S_W^3)<0,\ s_W>0\}), define
[
\sigma=-\sqrt6\,\frac{\operatorname{tr}(S_W^3)}{s_W^3}>0.
]
If the ordered eigenvalues of (S_W) on (E) are (a\ge b\ge c), write
[
q=b/a\in(0,1],\qquad r=q(1+q)\in(0,2].
]
Define the increasing geometric weight
[
\kappa(r)=
\begin{cases}
\displaystyle\frac{27r^2}{(1+r)(1+4r)},&0\le r\le\tfrac12,\\[6pt]
\displaystyle\frac{81r^2}{4(1+r)^3},&\tfrac12\le r\le2.
\end{cases}
]
Finally set
[
K=\left\langle\int_E\kappa(r)\,s_W^2\right\rangle.
]

**Claim.** Under the stated hypotheses, (K>0) and
[
\boxed{\displaystyle
M_4\ge\left(\frac3B+\frac{81}{8K}\right)Q^2.}
\tag{NS28.1}
]
Since (K\le\tfrac32B), this implies the uniform corollary
[
\boxed{\displaystyle M_4\ge\frac{39}{4}\frac{Q^2}{B}.}
\tag{NS28.2}
]
## 2. Profile identities and nonnegative fourth-moment defect

The profile equation is taken in the convention
[
W_s+\tfrac12W+\tfrac12(y\cdot\nabla)W
-\nu\Delta W+(W\cdot\nabla)W+\nabla P=F,
\qquad \nabla\cdot W=0.
]
Pairing its curl with (\Omega), integrating over space and one DSS period, and using (\nabla\cdot W=\nabla\cdot\Omega=0), gives
[
T=\nu A+\tfrac14B+
\left\langle\int F\cdot\Delta W\right\rangle,
\qquad
T=\left\langle\int\Omega\cdot S_W\Omega\right\rangle.
]
Here (\|\Delta W\|_2=\|\nabla\Omega\|_2), so Cauchy–Schwarz gives (T\ge Q>0).

The integrated Betchov identity is
[
-\left\langle\int\operatorname{tr}(S_W^3)\right\rangle
=\tfrac34T.
]
Consequently,
[
\left\langle\int_E\sigma s_W^3\right\rangle
\ge\tfrac{3\sqrt6}{4}T
\ge\tfrac{3\sqrt6}{4}Q.
\tag{NS28.3}
]

Put (X=|\nabla W|^2=s_W^2+Y/2), and define
[
\mathfrak d=
\tfrac13(s_W^2-Y/2)^2+
Y(\tfrac23s_W^2-\lambda^2),
\qquad \lambda=\lambda_{\max}(S_W).
]
Then
[
D_{\rm mat}:=\left\langle\int\mathfrak d\right\rangle
=\left\langle\int(\tfrac13X^2-\lambda^2Y)\right\rangle.
]
The parent moment decomposition is the telescoping identity
[
\frac{M_4}{3}-\frac{Q^2}{B}
=D_{\rm mat}+D_{\rm var}+D_{\rm align}+D_{\rm res},
\tag{NS28.4}
]
where, with (L=\langle\int\lambda Y\rangle) and
(C=\langle\int\lambda^2Y\rangle),
[
D_{\rm var}=C-L^2/B,\quad
D_{\rm align}=(L^2-T^2)/B,\quad
D_{\rm res}=(T^2-Q^2)/B.
]
These three terms are nonnegative by Cauchy–Schwarz, (\lambda I-S_W\succeq0), and (T\ge Q>0), respectively. Also (D_{\rm mat}\ge0) since (\lambda^2\le\tfrac23s_W^2). Thus
[
M_4/3-Q^2/B\ge D_{\rm mat}.
\tag{NS28.5}
]

The whole-space divergence-free strain-mass identity is
[
\left\langle\int s_W^2\right\rangle
=\tfrac12\left\langle\int|\nabla W|^2\right\rangle
=\tfrac12B.
\tag{NS28.6}
]
It requires the stated homogeneous-(H^1)/cutoff justification if (W\notin L^2); it is not inferred from pointwise algebra alone.
## 3. Exact pointwise geometry

On (E), trace-freeness and (\operatorname{tr}(S_W^3)<0) imply that the ordered eigenvalues have signs (a,b>0>c). With (b=qa), (c=-(1+q)a), and (r=q(1+q)),
[
s_W^2=2a^2(1+r),\quad
\mu:=\lambda^2/s_W^2=\frac1{2(1+r)},\quad
\sigma^2=\frac{27}{4}\frac{r^2}{(1+r)^3}.
\tag{NS28.7}
]
For (t=Y/s_W^2\ge0), the normalized defect is
[
\delta:=\frac{\mathfrak d}{s_W^4}
=\frac13(1-t/2)^2+t(2/3-\mu)
=\frac13+\frac{2r-1}{6(1+r)}t+\frac{t^2}{12}.
\tag{NS28.8}
]
Minimizing over (t\ge0) gives
[
\delta_{\min}(r)=
\begin{cases}
\displaystyle\frac{1+4r}{4(1+r)^2},&0\le r\le\tfrac12,\\[5pt]
\displaystyle\frac13,&\tfrac12\le r\le2.
\end{cases}
\]
Therefore (\sigma^2/\delta\le\sigma^2/\delta_{\min}(r)=\kappa(r)), with the exact (\kappa) in Section 1.

The two branches join at (r=1/2), where (\kappa=3/2). Their derivatives are
[
\kappa_-'(r)=
\frac{27r(2+5r)}{(1+r)^2(1+4r)^2}\ge0,
\qquad
\kappa_+'(r)=
\frac{81}{4}\frac{r(2-r)}{(1+r)^4}\ge0.
]
Thus (0\le\kappa(r)\le3), with maximum (3) at (r=2).

An equivalent formula for a verifier using only
(\mu=\lambda^2/s_W^2) is
[
\kappa(\mu)=
\begin{cases}
\displaystyle\frac{27}{2}\frac{(1-2\mu)^2}{2-3\mu},
&\tfrac13\le\mu\le\tfrac12,\\[6pt]
\displaystyle\frac{81}{2}\mu(1-2\mu)^2,
&\tfrac16\le\mu\le\tfrac13.
\end{cases}
\tag{NS28.9}
]
## 4. Proof of the distribution-weighted bound

On (E), (\mathfrak d=\delta s_W^4), and hence
[
\sigma s_W^3
=\sqrt{\mathfrak d}\,
\frac{\sigma s_W}{\sqrt\delta}.
]
Cauchy–Schwarz, followed by the pointwise envelope from Section 3, yields
[
\begin{aligned}
\left\langle\int_E\sigma s_W^3\right\rangle^2
&\le
\left\langle\int_E\mathfrak d\right\rangle
\left\langle\int_E\frac{\sigma^2}{\delta}s_W^2\right\rangle\\
&\le D_{\rm mat}
\left\langle\int_E\kappa(r)s_W^2\right\rangle
=D_{\rm mat}K.
\end{aligned}
\]
Combining this with (NS28.3) gives
[
D_{\rm mat}\ge
\frac{(3\sqrt6/4)^2}{K}Q^2
=\frac{27}{8K}Q^2.
]
Now (NS28.5) implies
[
\frac{M_4}{3}-\frac{Q^2}{B}
\ge\frac{27}{8K}Q^2,
]
which is exactly (NS28.1). By (NS28.6) and (\kappa\le3),
[
K\le3\left\langle\int_Es_W^2\right\rangle
\le\frac32B.
]
Substitution gives (NS28.2).

## 5. High-skew mass corollary

Let
[
H=\left\langle\int_{E\cap\{r\ge1/2\}}s_W^2\right\rangle,
\qquad h=2H/B\in[0,1].
]
Using (\kappa\le3/2) on (r\le1/2) and (\kappa\le3) on (r\ge1/2),
[
K\le\tfrac32(B/2-H)+3H
=\tfrac34B(1+h).
]
Consequently,
[
\boxed{\displaystyle
M_4\ge\left(3+\frac{27}{2(1+h)}\right)\frac{Q^2}{B}.}
\tag{NS28.10}
]
This recovers (39/4) at (h=1), gives (12) at (h=1/2), and gives (33/2) at (h=0). The stronger distributional statistic is (K) itself; (h) is a cheaper but coarser certificate summary.
## 6. Certificate interface and interval-safe rejection rule

A certificate may enclose (K) directly, or use the coarser high-skew mass (h). The direct statistic is
[
K=\left\langle\int_{\{\operatorname{tr}S_W^3<0\}}
\kappa\!\left(\frac1{2\mu}-1\right)s_W^2\right\rangle,
\qquad \mu=\lambda_{\max}(S_W)^2/s_W^2.
]
A rigorous cellwise upper bound (K_+) can be formed as follows:

1. If the sign of (\operatorname{tr}(S_W^3)) is certified nonnegative on a cell, omit that cell.
2. If it is certified negative, enclose (\mu), convert to (r=1/(2\mu)-1), and use monotonicity of (\kappa(r)) to bound the weight from above.
3. If the sign is ambiguous, include the cell with the safe global weight (3); never discard it.
4. Multiply the weight upper bound by the cell's upper bound for (s_W^2), then sum with outward rounding and the exact period/cell weights.

Given outward bounds (A_-,A_+,B_-,B_+,M_{4,+},F_{2,+},K_+), form the conservative
[
Q_- = \nu_-A_-+B_-/4-F_{2,+}\sqrt{A_+}.
]
If (Q_->0), a candidate is rigorously rejected whenever
[
M_{4,+}<
\left(\frac3{B_+}+\frac{81}{8K_+}\right)Q_-^2.
\tag{NS28.11}
]
If no useful (K_+) is available, the universal test is
(M_{4,+}B_+<\tfrac{39}{4}Q_-^2). A nonpositive (Q_-) gives no rejection from this lemma.

For an exact profile (F=0), the necessary condition simplifies to
[
M_4B\ge\frac{39}{4}(\nu A+B/4)^2,
]
and (NS28.1) is stronger whenever (K<3B/2).

## 7. Validation, dependencies and limitations

- The pointwise eigenvalue reduction, minimization in (t), derivative signs, Cauchy step and exact constants are proved algebraically above.
- The accompanying Python test checks rational identities, branch continuity, endpoint values, monotonicity numerators and the high-skew coefficient table. It does **not** verify the PDE profile identities, cutoff limits, a numerical DSS profile, or a blow-up trajectory.
- Evidence level: **R1 conditional analytic result**. No claim of R2 independent review, R3 interval certificate, R4 formal verification, or R5 end-to-end blow-up proof.
- Required external hypotheses remain: the residual-corrected enstrophy identity, integrated Betchov identity, homogeneous-(H^1) strain-mass identity, and parent fourth-moment decomposition. Each must be verified for the same profile, period, normalization and domain.
- No exact nonzero DSS profile is constructed here. No actual profile-specific (K_+) is available yet. This is a stronger necessary screening inequality, not a blow-up proof.
- No X24 dispatch, cross-VPC transfer, large build or heavy solver run is used by this task.

## 8. Lineage and source pins

The proof is self-contained above. Its repository lineage at the final synchronized base `9d0a11f0a81ea484b4158685a7e4896a23a67216` is:
- `research/BETCHOV_STRAIN_WEIGHTED_PEAK_SUPERLEVEL.md` — existing Betchov/strain-mass framework.
- `research/MOMENT_BASED_WEIGHTED_KORN_BETCHOV_CLOSURE.md` — related weighted Korn and Betchov moment closure.
- `research/DSS_SPECTRAL_ALIGNMENT_CAP_FREE_MOMENT_ENCLOSURE.md` — related DSS spectral-alignment enclosure.
- Task dependencies `NS-04` (DSS profile existence) and `NS-16` (Betchov matrix-sign audit), recorded in `research/TASK_LEDGER.json`.

The contribution is the explicit continuous envelope `kappa(r)), its integrated profile statistic (K), and the necessary condition (NS28.1). It does not replace or silently strengthen any of the hypotheses in those prior results.
