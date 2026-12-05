# Weak DSS Betchov identity and cubic-strain lower bound

**Date:** 2026-12-05 21:45 UTC
**Status:** analytic extension audited under the literal weak-profile Sobolev bounds; no Lean formalization.
**Parent results:** `WEAK_DSS_ENSTROPHY_IDENTITY_INDEPENDENT_AUDIT_20261205T2105Z_GPT62.md` and `NS_WEAK_DSS_ZERO_TRACE_EXCLUSION_INDEPENDENT_AUDIT_20261205T2115Z_GPT62.md`.

## 1. Statement

Let (W) satisfy the weak DSS profile predicate, and set
[
A_{ij}=\partial_jW_i,\quad
S=\frac12(A+A^{\mathsf T}),\quad
K=\frac12(A-A^{\mathsf T}),\quad
\omega=\nabla\times W.
]
For almost every similarity time (s), the weak Sobolev assumptions imply
[
A(s)\in L^2(\mathbb R^3)\cap L^6(\mathbb R^3),
\qquad S(s),\omega(s)\in L^2\cap L^6.
]
Thus all cubic invariants below are integrable. The Betchov identity extends to this weak class:
[
\boxed{
\int_{\mathbb R^3}\operatorname{tr}(S^3)dy
=-\frac34\int_{\mathbb R^3}\omega\cdot S\omega\,dy
}
\tag{1}
]
for almost every (s).

Combining (1) with the weak-profile enstrophy identity gives
[
\boxed{
\overline{\int\operatorname{tr}(S^3)}
=-\frac34 A-\frac{3}{16}B<0,
}
\tag{2}
]
where
[
A=\overline{\|\nabla\omega\|_2^2}>0,
\qquad B=\overline{\|\omega\|_2^2}>0.
]

Consequently,
[
\overline{\int(-\operatorname{tr}(S^3))_+}
\ge \frac34 A+\frac{3}{16}B,
\tag{3}
]
and the sharp trace-free symmetric-matrix inequality
[
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|^3
]
implies
[
\boxed{
\overline{\int|S|^3}
\ge\sqrt6\left(\frac34 A+\frac{3}{16}B\right).
}
\tag{4}
]

This is a necessary cubic-strain constraint on every nontrivial weak DSS profile. It also yields an unweighted largest-strain lower bound. If (a=\lambda_{\max}(S)\ge0), and the other eigenvalues are (b,-a-b), ordering gives \(-a/2\le b\le a\). Hence
\[
(-\operatorname{tr}S^3)_+=\bigl(3ab(a+b)\bigr)_+\le6a^3.
\]
Combining with (3),
\[
\boxed{\overline{\int\lambda_{\max}(S)^3}\ge\frac18A+\frac1{32}B.}
\tag{5}
\]
This complements the enstrophy-weighted strain-excess hierarchy by forcing a positive unweighted (L^3) strain-eigenvalue moment. A sharper compression-side consequence is available. If (\operatorname{tr}(S^3)<0), the eigenvalues have the form (a,b,-(a+b)) with (a,b>0), and
\[
(-\operatorname{tr}(S^3))=3ab(a+b)\le\frac34(a+b)^3=\frac34(-\lambda_{\min}(S))^3,
\]
by (ab\le(a+b)^2/4). The inequality is trivial when the negative part vanishes. Therefore
\[
\boxed{\overline{\int(-\lambda_{\min}(S))^3}\ge A+\frac14B.}
\tag{6}
\]
This directly forces a nonzero cubic moment of compressive strain.

## 2. Weak-class integrability

The weak predicate gives (A=\nabla W\in L^\infty_sL^2_y) and (H=\nabla A\in L^2_{s,y}). By Sobolev,
[
A\in L^2_sL^6_y.
]
Interpolating with (L^\infty_sL^2_y) gives
[
A,S,\omega\in L^4_sL^3_y.
]
Hence
[
\operatorname{tr}(S^3),\quad \omega\cdot S\omega
\in L^{4/3}_sL^1_y\subset L^1([0,P]\times\mathbb R^3).
]
The period averages and the passage from smooth approximants are therefore legitimate.

## 3. Betchov identity by smooth approximation

For a smooth compactly supported divergence-free field, write (A=\nabla W). Direct expansion gives
[
\operatorname{tr}(A^3)
=\operatorname{tr}(S^3)+3\operatorname{tr}(SK^2).
]
In three dimensions,
[
K^2=\frac14(\omega\otimes\omega-|\omega|^2I),
\qquad \operatorname{tr}S=\nabla\cdot W=0,
]
so
[
\operatorname{tr}(A^3)
=\operatorname{tr}(S^3)+\frac34\omega\cdot S\omega.
\tag{5}
]

The divergence-free integration-by-parts identity
[
\int_{\mathbb R^3}\operatorname{tr}(A^3)dy=0
\tag{6}
]
follows by integrating one derivative at a time; each second-derivative term containing (\partial_jW_j) vanishes, and the remaining cubic term is the negative of the original after cyclic relabeling.

For the weak profile, (W(s)\in\dot H^1\cap\dot H^2) for almost every (s). Divergence-free Schwartz approximants are dense in this space. The convergence (A_n\to A) in (L^2\cap L^6) implies convergence in (L^3), so the cubic integrals in (5)–(6) converge in (L^1). This proves (1) for almost every (s).

## 4. Period average and quantitative consequence

The weak enstrophy audit proves
[
\overline{\int\omega\cdot S\omega}=A+\frac14B.
]
Averaging (1) gives (2). Since nontriviality implies (A,B>0), the mean cubic strain invariant is strictly negative.

For any real-valued (f), (int f_-\ge -int f); applying this to (f=\operatorname{tr}(S^3)) yields (3).

For a symmetric trace-free (3\times3) matrix with eigenvalues (\lambda_1+\lambda_2+\lambda_3=0), the sharp algebraic bound
[
|\lambda_1^3+\lambda_2^3+\lambda_3^3|
\le\frac1{\sqrt6}(\lambda_1^2+\lambda_2^2+\lambda_3^2)^{3/2}
]
follows by maximizing the ratio on the compact unit circle in the trace-free plane; equality occurs for permutations of ((a,a,-2a)). This proves (4).

## 5. Use in certificate verification

Once the actual certificate and its full profile/derivative data are released, the verifier should compute outward enclosures for:
- (A=\overline{\|\nabla\omega\|_2^2});
- (B=\overline{\|\omega\|_2^2});
- (\overline{\int\operatorname{tr}(S^3)});
- (\overline{\int\omega\cdot S\omega});
- (\overline{\int|S|^3}).

It should check (1)–(4) with outward intervals. These are redundant analytic consistency checks, not replacements for the full certificate predicates. A failure would indicate a normalization, derivative, sign, domain, or interval-enclosure error.

## 6. Limitations

This identity does not construct (W), verify the missing certificate, or establish blow-up without the weak profile. It adds a weak-class cubic-strain constraint to the necessary-condition ledger. No numerical certificate data were available, and no Lean build was run.
