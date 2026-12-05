# Endpoint uniform-integrability criterion for DSS critical-L3 phase overlap

**Date:** 2026-12-05  
**Parent:** \`DSS_L3_LOCAL_INTERPOLATION_BRIDGE.md\`  
**Status:** conditional endpoint refinement; no profile construction or blow-up theorem.

## 1. Objective

The local interpolation bridge proves vanishing periodwise \(L^3\) tracking error from vanishing \(L^2\)-in-time/\(L^2\)-in-space error and a bounded \(L^q\)-in-time/\(H^1\)-in-space moment for some \(q>3\). This note replaces the power-moment hypothesis by the weaker endpoint condition of uniform integrability of the cubic \(H^1\) envelope.

The improvement is useful because \(q>3\) is sufficient but not necessary. The actual interpolation proof only needs the high-\(H^1\) tail of \(b^3\) to be uniformly small.

## 2. Setup

Let \(P,R>0\), \(I_n=[nP,(n+1)P]\), and \(v(s)=U(s)-W(s)\). Define
\[
a(s)=\|v(s)\|_{L^2(B_{2R})},\qquad
b(s)=\|v(s)\|_{H^1(B_{2R})}.
\]
Then \(0\le a(s)\le b(s)\). Assume a local Sobolev constant \(S_R\) satisfies
\[
\|v(s)\|_{L^6(B_R)}\le S_R b(s)
\quad\text{for a.e. }s.
\]
Set
\[
A_n(R)=\int_{I_n}a(s)^2\,ds,\qquad A_n(R)\longrightarrow0.
\]
Define the cubic tail modulus
\[
\rho_R(K)=\sup_n\int_{I_n\cap\{b>K\}}b(s)^3\,ds.
\]
The endpoint hypothesis is
\[
\boxed{\lim_{K\to\infty}\rho_R(K)=0.}\tag{UI}
\]
Equivalently, the family \(b^3\), translated to the common period interval \([0,P]\), is uniformly integrable.
## 3. Endpoint interpolation theorem

**Theorem.** Under the setup above and (UI),
\[
\boxed{\int_{I_n}\|U(s)-W(s)\|_{L^3(B_R)}^3\,ds\longrightarrow0.}
\]

More quantitatively, for every \(K>0\) and every \(n\),
\[
\boxed{
\int_{I_n}\|v(s)\|_{L^3(B_R)}^3\,ds
\le S_R^{3/2}\left[
P^{1/4}K^{3/2}A_n(R)^{3/4}+\rho_R(K)
\right].}\tag{1}
\]

**Proof.** Interpolation and local Sobolev give
\[
\|v(s)\|_{L^3(B_R)}^3
\le \|v(s)\|_{L^2(B_R)}^{3/2}\|v(s)\|_{L^6(B_R)}^{3/2}
\le S_R^{3/2}a(s)^{3/2}b(s)^{3/2}.
\]
Split \(I_n\) into \(\{b\le K\}\) and \(\{b>K\}\). On the first set,
\[
a^{3/2}b^{3/2}\le K^{3/2}a^{3/2},
\qquad
\int_{I_n}a^{3/2}\,ds\le P^{1/4}A_n(R)^{3/4}.
\]
On the second set, \(a\le b\) gives \(a^{3/2}b^{3/2}\le b^3\). These two estimates prove (1).

For fixed \(K\), the first term in (1) tends to zero as \(n\to\infty\). Hence
\[
\limsup_{n\to\infty}\int_{I_n}\|v(s)\|_{L^3(B_R)}^3\,ds
\le S_R^{3/2}\rho_R(K).
\]
Let \(K\to\infty\) and use (UI). QED.

## 4. Relation to the \(q>3\) condition

If for some \(q>3\),
\[
\sup_n\int_{I_n}b(s)^q\,ds\le B_R,
\]
then
\[
\rho_R(K)\le K^{3-q}B_R\longrightarrow0.
\]
Thus the previous \(q>3\) theorem is a quantitative sufficient special case of (UI). Uniform integrability permits non-power tail moduli and does not require any fixed \(q>3\) moment.

On finite measure spaces, the de la Vallée Poussin criterion gives an equivalent formulation: it suffices that there be a convex superlinear function \(\Phi\) such that
\[
\sup_n\int_{I_n}\Phi(b(s)^3)\,ds<\infty.
\]
## 5. Quantitative tail-modulus rate

Suppose more specifically that
\[
\rho_R(K)\le C_R K^{-\alpha},\qquad \alpha>0.
\]
Balancing the two terms in (1) with
\[
K_n=A_n(R)^{-3/[4(\alpha+3/2)]}
\]
gives
\[
\int_{I_n}\|v(s)\|_{L^3(B_R)}^3\,ds
\le S_R^{3/2}\big(P^{1/4}+C_R\big)
A_n(R)^{\,3\alpha/(4\alpha+6)}.
\]
For a bounded \(L^q_tH^1_x\) moment, \(\alpha=q-3\), and the exponent reduces to
\[
\frac{3(q-3)}{4q-6},
\]
exactly the rate in the preceding interpolation bridge.

## 6. Positive-measure phase overlap

Suppose \(W\) is \(P\)-periodic in its centered-ball \(L^3\) norm and, for a fixed \(M>0\), there are \(R_M<\infty\) and a measurable \(E_M\subset[0,P)\) with
\[
|E_M|=\delta_M>0,\qquad
\|W(s)\|_{L^3(B_{R_M})}>\frac{3M}{2}
\quad\text{for a.e. }s\in E_M.
\]
Apply the theorem at \(R=R_M\). Chebyshev yields
\[
\left|\left\{s\in I_n:
\|U(s)-W(s)\|_{L^3(B_{R_M})}\ge M/2\right\}\right|
\le (2/M)^3\int_{I_n}\|U-W\|_{L^3(B_{R_M})}^3\,ds
\longrightarrow0.
\]
For all sufficiently large \(n\), the bad-time measure is at most \(\delta_M/2\). Therefore
\[
\left|\left\{s\in E_M+nP:
\|U(s)-W(s)\|_{L^3(B_{R_M})}<M/2\right\}\right|
\ge\delta_M/2.
\]
The minimal positive-measure overlap condition follows.

## 7. Endpoint sharpness and scope

A bounded \(L^3_tH^1_x\) moment alone does not imply (UI). Let \(a_n=b_n=2^n\) on a set of measure \(2^{-3n}\), and zero elsewhere. Then
\[
A_n=\int a_n^2=2^{-n}\to0,\qquad
\int b_n^3=1,\qquad
\int a_n^{3/2}b_n^{3/2}=1.
\]
For every fixed \(K\), the cubic tail integral is \(1\) for all sufficiently large \(n\), so uniform integrability fails. This is a scalar norm example, not a Navier–Stokes solution.

The standard Leray–Hopf energy inequality does not establish (UI): it gives only unweighted physical-time \(L^2\) control of the gradient, not uniform integrability of the cubic similarity-time local \(H^1\) error. Deriving (UI) from the perturbation equation, local parabolic smoothing, or a structural cancellation remains an open PDE obligation.

**Classification:** endpoint interpolation refinement and a weaker sufficient tracking hypothesis. It does not construct a DSS profile, verify the external numerical certificate, derive (UI) for an actual Navier–Stokes solution, or prove blow-up.
