# Profile-decay envelope forces a quantitative strain-moment threshold

**Date:** 2026-12-05
**Status:** new necessary condition for the strong, unforced, backward-DSS profile class formalized in lean/Breakdown/Defs.lean.
**Normalization:** viscosity \(\nu=1\), matching SimilarityResidual in the Lean statement.
**Scope:** this is a certificate-ready profile obstruction, not a profile construction or a blow-up theorem.

## 1. Profile envelope supplied by the formal statement

Assume \(W(s,y)\) is a nonzero, smooth, divergence-free solution of the unforced backward similarity-profile equation on \(\mathbb R^3\), periodic in similarity time up to a fixed orthogonal isometry. Let \(K>0\) be the common derivative envelope in the PeriodicSimilarityProfileExists statement:
\[
\|DW(s,y)\|_{\mathrm{op}}\le \frac{K}{(1+|y|)^2},
\qquad
\|D^2W(s,y)\|_{\mathrm{op}}\le \frac{K}{(1+|y|)^3}.
\tag{1}
\]
The norm on iteratedFDeriv is the multilinear operator norm. Only the \(j=1,2\) cases of the formal decay hypothesis are used below.

Put
\[
\Omega=\nabla\times W,\qquad
S=\tfrac12(DW+DW^{\mathsf T}),
\]
\[
B(s)=\|\Omega(s)\|_2^2,\qquad
A(s)=\|\nabla\Omega(s)\|_2^2,
\]
and let \(\bar B,\bar A\) denote their averages over one similarity period. Define
\[
B_*=\sup_s B(s),\quad A_*=\sup_s A(s),\quad
r=\frac{\bar A}{\bar B},\quad
\Lambda=\sup_{s,y}(1+|y|)^2|S(s,y)|_F.
\]
If \(\bar B=0\), smoothness gives \(\Omega\equiv0\). Together with \(\nabla\cdot W=0\), this makes each component of \(W\) harmonic; the \(j=0\) decay envelope forces \(W\to0\) at infinity, so Liouville gives \(W\equiv0\), contradicting the nonzero-profile hypothesis. Thus \(\bar B>0\). Orthogonal relative periodicity makes \(A(s),B(s)\) periodic.

## 2. Convert the derivative envelope into global enstrophy caps

For any real \(3\times3\) matrix \(M\), define \(\operatorname{curl}M=(M_{32}-M_{23},M_{13}-M_{31},M_{21}-M_{12})\) and let \(K_M=(M-M^{\mathsf T})/2\). Then
\[
|\operatorname{curl}M|=2\|K_M\|_{\mathrm{op}}
\le 2\|M\|_{\mathrm{op}}.
\tag{2}
\]
Indeed, a three-dimensional skew matrix has singular values \((a,a,0)\), and its axial vector has length \(2a\).

Applying (2) to \(DW\) gives
\[
|\Omega(s,y)|\le \frac{2K}{(1+|y|)^2}.
\tag{3}
\]
For each coordinate vector \(e_j\), \(\partial_j\Omega=\operatorname{curl}(DW[e_j])\). The derivative matrix of \(DW[e_j]\) has operator norm at most \(\|D^2W\|_{\mathrm{op}}\), so
\[
|\partial_j\Omega(s,y)|\le \frac{2K}{(1+|y|)^3},
\qquad
|\nabla\Omega(s,y)|_F^2
\le \frac{12K^2}{(1+|y|)^6}.
\tag{4}
\]

The exact radial integrals are
\[
\int_{\mathbb R^3}(1+|y|)^{-4}\,dy=\frac{4\pi}{3},
\qquad
\int_{\mathbb R^3}(1+|y|)^{-6}\,dy=\frac{2\pi}{15}.
\]
Therefore
\[
\boxed{B_*\le \frac{16\pi}{3}K^2,\qquad
A_*\le \frac{8\pi}{5}K^2,}
\tag{5}
\]
and hence
\[
\boxed{\sqrt{A_*B_*}\le
\pi\sqrt{\frac{128}{15}}\,K^2.}
\tag{6}
\]
The same first-derivative envelope gives
\[
\boxed{\Lambda\le \sqrt3\,K,}
\tag{7}
\]
because \(\|S\|_F\le\sqrt3\|S\|_{\mathrm{op}}\le\sqrt3\|DW\|_{\mathrm{op}}\).

## 3. Hardy ratio interval and the Jensen lower bound

The period-averaged vorticity-enstrophy identity at viscosity one is
\[
\mathbb E_\mu[\lambda_{\max}(S)]
\ge \frac14+r,
\qquad
d\mu=\frac{|\Omega|^2\,dy\,ds}{\int_0^P B(s)\,ds}.
\tag{8}
\]
Here \(\mu\) is a probability measure and \(\lambda_{\max}(S)\) is nonnegative because \(S\) is trace-free. Jensen gives
\[
Q:=\mathbb E_\mu[\lambda_{\max}(S)^2]
\ge \left(\frac14+r\right)^2.
\tag{9}
\]

The Hardy-enhanced weighted-strain estimate gives
\[
\Lambda\ge \frac14+\max\left\{r,\frac1{16r}\right\}.
\tag{10}
\]
Combining (7) and (10), put
\[
z=\sqrt3K-\frac14.
\]
Every nonzero profile must have \(\sqrt3K\ge1/2\), so \(z\ge1/4\), and
\[
\boxed{\frac1{16z}\le r\le z.}
\tag{11}
\]
In particular, (9) implies
\[
\boxed{Q\ge
\left(\frac14+\frac1{16z}\right)^2.}
\tag{12}
\]

## 4. Sobolev upper bound for the same second moment

Let
\[
C_{\mathrm{Sob}}=
\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\qquad
C_{\mathrm{Sob}}^3=\frac4{3\sqrt3\,\pi^2}.
\]
Kato's inequality extends the scalar homogeneous Sobolev inequality to vector and tensor fields. The exact divergence-free Fourier identities are
\[
\|S\|_2^2=\tfrac12 B(s),\qquad
\|\nabla S\|_2^2=\tfrac12 A(s).
\]
Using \(\lambda_{\max}(S)^2\le\tfrac23|S|_F^2\), Hölder, and \(\|S\|_3^2\le\|S\|_2\|S\|_6\), one obtains at each time
\[
\begin{aligned}
\int |\Omega|^2\lambda_{\max}(S)^2
&\le \frac23\|\Omega\|_6^2\|S\|_3^2\\
&\le \frac{C_{\mathrm{Sob}}^3}{3}
A(s)^{3/2}B(s)^{1/2}.
\end{aligned}
\tag{13}
\]
Since
\[
A(s)^{3/2}B(s)^{1/2}
\le \sqrt{A_*B_*}\,A(s),
\]
period integration and normalization by \(\int_0^P B(s)\,ds\) yield
\[
Q\le \frac{C_{\mathrm{Sob}}^3}{3}
\sqrt{A_*B_*}\,r.
\tag{14}
\]
Now use (6), (11), and the exact Sobolev constant:
\[
\boxed{
Q\le \frac{32\sqrt{10}}{135\pi}
K^2\left(\sqrt3K-\frac14\right).
}
\tag{15}
\]

## 5. New scalar necessary condition on the profile envelope

Comparing (12) and (15) gives the certificate-ready inequality
\[
\boxed{
\frac{32\sqrt{10}}{135\pi}
K^2\left(\sqrt3K-\frac14\right)
\ge
\left(
\frac14+\frac1{16(\sqrt3K-\frac14)}
\right)^2,
\qquad K\ge\frac1{2\sqrt3}.
}
\tag{16}
\]
For \(\nu=1\), the left side is strictly increasing in \(K\) on the admissible range, while the right side is strictly decreasing. There is a unique threshold
\[
K_{\min}=0.6771213753403275306\ldots
\]
and every profile satisfying the stated hypotheses must obey
\[
\boxed{K>K_{\min}>0.677121.}
\tag{17}
\]
The companion checker certifies the rational bracket
\[
0.677121<K_{\min}<0.677122
\]
using rational interval enclosures for \(\pi,\sqrt3,\sqrt{10}\).

## 6. How this advances certificate review

A validated global derivative-decay upper bound \(K_{\mathrm{cert}}\) below \(0.677121\) would rule out the nonzero strong profile class in PeriodicSimilarityProfileExists. A bound above the threshold is only compatible with this necessary condition; it does not establish profile existence.

The result turns the profile theorem's common \(j=1,2\) decay constant into a single observable that can be checked against the weighted-strain and Sobolev hierarchy. It avoids the invalid inference that period averages alone control time suprema: the suprema here come directly from the theorem's uniform-in-\(s\) spatial derivative envelope.

## 7. Scope and proof obligations

- The result is for the whole-space, viscosity-one, smooth, unforced profile equation and relative periodicity by an orthogonal isometry.
- The global envelope (1) must hold for every \(s,y\), not merely on a sampled grid or truncated ball.
- The operator-norm convention for iteratedFDeriv is essential to the factors in (3)–(5).
- The enstrophy identity, Hardy inequality, Sobolev inequality, and Fourier half-norm identities remain analytic inputs; the checker verifies only exact constants and the scalar threshold bracket.
- No conclusion is drawn about the forced equation, a torus profile, weak solutions, or the existence of a blow-up profile.

## 8. Reproduction

Run:
    python3 -B research/check_profile_decay_envelope_strain_obstruction.py

The checker uses only the Python standard library and rational arithmetic. It verifies the radial integral constants, the algebraic Sobolev prefactor, and the strict sign change bracketing the unique scalar threshold. It does not verify the PDE identities or the authors' numerical certificate.
