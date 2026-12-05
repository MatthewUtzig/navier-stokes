# Explicit Lorentz-space bound for the tensor double-Riesz pressure map

**Date:** 2026-12-05
**Parent:** PR #750, weak-profile Sobolev/Caccioppoli criterion
**Status:** conditional operator-norm receipt; not a profile-existence or blow-up theorem.

## 1. Result

The weak-profile Caccioppoli estimate in PR #750 leaves the tensor double-Riesz pressure norm \(C_{\mathcal T}\) as an external analytic receipt. This note supplies an explicit upper bound after fixing the Lorentz-space norm convention:

\[
\boxed{C_{\mathcal T}\le \frac{117}{4}.}
\]

The bound is for the canonical whole-space pressure operator
\[
\mathcal T(F)=\sum_{i,j=1}^{3}R_iR_jF_{ij}
\]
from Frobenius-valued \(L^{3/2,2}\) to scalar \(L^{3/2,2}\), where the \(L^{3/2,2}\) norm is the real-interpolation \(K\)-method normalization specified below.

This is deliberately a conservative bound. It is not a numerical approximation to the exact tensor norm.

## 2. Norm convention

For \(f\in L^{4/3}(\mathbb R^3)+L^2(\mathbb R^3)\), define
\[
K(t,f)=\inf_{f=f_0+f_1}
\big(\|f_0\|_{4/3}+t\|f_1\|_2\big),\qquad t>0,
\]
and
\[
\|f\|_{\mathcal L}
=
\left(\int_0^\infty
[t^{-1/3}K(t,f)]^2\,\frac{dt}{t}\right)^{1/2}.
\]
Thus
\[
\mathcal L=(L^{4/3},L^2)_{1/3,2}=L^{3/2,2}
\]
with this explicit interpolation normalization. Indeed,
\[
\frac{1}{3/2}
=\frac{2}{3}\frac{1}{4/3}
+\frac{1}{3}\frac{1}{2}.
\]

For a measurable \(3\times3\) tensor field \(F\), set
\[
\|F\|_{\mathcal L(F)}=\big\||F|_F\big\|_{\mathcal L},
\qquad
|F|_F=\left(\sum_{i,j=1}^{3}|F_{ij}|^2\right)^{1/2}.
\]
This fixes the tensor norm as well as the scalar Lorentz norm.

## 3. Directional Riesz-transform bounds

Let
\[
R_j=\partial_j(-\Delta)^{-1/2},\qquad j=1,2,3.
\]
The exact Euclidean \(L^p\) norm of each directional Riesz transform is
\[
\|R_j\|_{L^p\to L^p}
=\cot\left(\frac{\pi}{2p^*}\right),
\qquad
p^*=\max\left\{p,\frac{p}{p-1}\right\}.
\]
This is the Iwaniec–Martin extension of the Pichorides constant; see the reference in Section 7.

At \(p=4/3\), \(p^*=4\), hence
\[
\|R_j\|_{4/3\to4/3}
=\cot(\pi/8)=1+\sqrt2.
\]
At \(p=2\), Plancherel gives
\[
\|R_j\|_{2\to2}=1.
\]

The real interpolation theorem for linear operators therefore yields
\[
\|R_j\|_{\mathcal L\to\mathcal L}
\le (1+\sqrt2)^{2/3}.
\]
No endpoint estimate on a Lorentz space is being assumed here: the displayed estimate follows by interpolation between the two strong Lebesgue-space bounds.

Consequently, for every \(i,j\),
\[
\|R_iR_j\|_{\mathcal L\to\mathcal L}
\le (1+\sqrt2)^{4/3}.
\]

## 4. Tensor contraction

For every component,
\[
|F_{ij}(x)|\le |F(x)|_F.
\]
The \(K\)-method Lorentz norm is a lattice norm, so
\[
\|F_{ij}\|_{\mathcal L}\le \|F\|_{\mathcal L(F)}.
\]
Using the triangle inequality over the nine ordered pairs,
\[
\begin{aligned}
\|\mathcal T(F)\|_{\mathcal L}
&\le \sum_{i,j=1}^{3}
\|R_iR_jF_{ij}\|_{\mathcal L}\\
&\le (1+\sqrt2)^{4/3}
\sum_{i,j=1}^{3}\|F_{ij}\|_{\mathcal L}\\
&\le 9(1+\sqrt2)^{4/3}\|F\|_{\mathcal L(F)}.
\end{aligned}
\]
Thus the operator norm satisfies
\[
C_{\mathcal T}\le 9(1+\sqrt2)^{4/3}.
\]

## 5. Exact rational upper receipt

We now bound the algebraic constant without floating-point arithmetic. Since
\[
(1+\sqrt2)^4=17+12\sqrt2,
\]
it suffices to show
\[
17+12\sqrt2<\frac{2197}{64}
=\left(\frac{13}{4}\right)^3.
\]
This is equivalent to
\[
12\sqrt2<\frac{1109}{64}.
\]
Both sides are positive, and squaring reduces the claim to the integer comparison
\[
288\cdot4096=1{,}179{,}648
<1{,}229{,}881=1109^2.
\]
Therefore
\[
(1+\sqrt2)^{4/3}<\frac{13}{4},
\qquad
C_{\mathcal T}<\frac{117}{4}.
\]
The rational upper receipt used downstream may safely be recorded as
\[
\boxed{C_{\mathcal T}\le117/4.}
\]

The companion checker verifies the interpolation exponent and the final algebraic/rational comparison using integer arithmetic only. It does not verify the cited sharp Riesz-transform theorem or the abstract interpolation theorem.

## 6. Relation to the weak-profile Caccioppoli estimate

PR #750 uses the pressure receipt
\[
\|\Pi E\|_1\le4C_{\mathcal T}M e_n^2.
\]
The present note supplies the operator-norm component \(C_{\mathcal T}\) for the explicitly defined tensor and interpolation norms. Under those same conventions, the local pressure-product factor satisfies
\[
4C_{\mathcal T}\le117.
\]

An independent absorption audit was subsequently merged as PR #757. It shows that the localized energy identity retains only \(\tfrac12G_n^2\) after the cutoff cross-term estimate, and therefore doubles the expanded Caccioppoli coefficients relative to PR #750's original display. The pressure-operator bound here is independent of that correction and must be inserted into the **corrected** expansion, not used to rehabilitate the superseded smaller estimate. In the corrected expansion of PR #757, the pressure contribution is
\[
32P C_\phi C_{\mathcal T}M e_n^2
\le936P C_\phi M e_n^2.
\]
This replaces the unspecified operator constant by a concrete rational upper bound while retaining the factor-two correction.

**Compatibility condition:** the Lorentz norms and tensor norm in the parent pressure-product estimate must be interpreted with the normalization fixed in Section 2, or the corresponding norm-equivalence factors must be inserted into the product estimate. An equivalent Lorentz norm does not have the same numerical operator norm automatically. This note does not silently identify different normalizations.

The result does not prove the pressure-product estimate, the canonical pressure gauge, the weak-\(L^3\) profile receipt, or trajectory-to-profile convergence. Those remain separate hypotheses/obligations in PR #750 and PR #757.

## 7. Analytic scope and references

- The operator is the whole-space Euclidean pressure map on \(\mathbb R^3\). A periodic-domain version needs the corresponding periodic Riesz-transform endpoint bounds and normalization.
- The pressure must be the canonical Riesz reconstruction; an uncontrolled nonconstant harmonic pressure component is outside this estimate.
- The argument first applies to smooth compactly supported tensor fields and extends to the interpolation space by density and boundedness.
- The nine-term contraction is intentionally coarse. No optimality of \(117/4\) is claimed.
- The exact Riesz-transform norm is a published harmonic-analysis input, not a new theorem of this research note.

Reference: X.-D. Li, “Martingale transforms and \(L^p\)-norm estimates of Riesz transforms on complete Riemannian manifolds,” *Probability Theory and Related Fields* **141** (2008), 247–281, DOI: [10.1007/s00440-007-0085-y](https://doi.org/10.1007/s00440-007-0085-y), pp. 248–249. The introduction records the Iwaniec–Martin identity for the norm of each Euclidean directional Riesz transform.

**Classification:** conditional analytic operator bound with an exact rational upper receipt. It closes only the numerical-constant sub-obligation of the weak-profile pressure/Caccioppoli route, subject to norm-convention compatibility. It is not a DSS profile construction, a finite-energy reconstruction, or a Navier–Stokes blow-up proof.
