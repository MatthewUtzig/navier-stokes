# Gradient-energy zero-slice rigidity for non-\(L^2\) DSS profiles

**Date:** 2026-12-05
**Status:** conditional analytic lemma. No profile existence, numerical certificate, or blow-up theorem is claimed.
**Depends on:** `DSS_TAIL_TO_LAPLACIAN_L2_WITHOUT_TIME_DERIVATIVE_ASSUMPTION.md` and the canonical Leray pressure estimate therein.

## 1. Purpose and statement

The existing velocity-energy zero-slice argument assumes \(W\in L^2(\mathbb R^3)\). That excludes the borderline \(W\sim |y|^{-1}A(\widehat y)\) profile class, even though such a profile can have \(\nabla W\in L^2\).

This note proves the corresponding **gradient-energy** statement. Assume that a smooth divergence-free solution of
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla W+W)+\nabla q=0,\qquad \nu>0,
\tag{1}
\]
satisfies the hypotheses of the subleading-tail lemma, uses the canonical decaying Leray pressure, and is relatively DSS:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\tag{2}
\]
Then, on every compact similarity-time interval,
\[
\nabla W\in L^\infty_sL^2_y,\qquad
\nabla^2W\in L^2_sL^2_y,\qquad
\nabla q\in L^2_sL^2_y.
\tag{3}
\]
The first bound follows from the uniform \(r^{-1}\) leading tail and its first-derivative remainder; the second and third are supplied by the cited tail lemma.

Let \(G=\nabla W\), with \(G_{ij}=\partial_jW_i\), and \(Y(s)=\|G(s)\|_2^2\). Assume the resulting \(s\mapsto G(s)\) is continuous into \(L^2\), as follows from the uniform tail and local smoothness. Then:

1. If \(Y(s_0)=0\) at one phase, \(W\equiv0\).
2. Every nonzero relatively DSS profile in this class satisfies
   \[
   \boxed{\inf_{s\in\mathbb R}\|\nabla W(s)\|_2>0.}
   \tag{4}
   \]

This extends zero-slice rigidity to profiles whose velocity itself is not in \(L^2\).

## 2. Gradient equation and energy identity

Differentiating (1) gives
\[
\partial_sG-\nu\Delta G+W\cdot\nabla G+G^2
+\tfrac12 y\cdot\nabla G+G+\nabla^2q=0.
\tag{5}
\]
The \(+G\) term is the sum of the derivative of \(\tfrac12y\cdot\nabla W\) and the derivative of \(\tfrac12W\).

Pair (5) with \(G\), first using a smooth radial cutoff \(\chi_R^2\), and integrate over a finite time interval \([a,b]\). The limits \(R\to\infty\) are justified by (3), \(W\in L^\infty\), and the \(L^2\) tail of \(G\):

- The transport term is a divergence:
  \[
  \int (W\cdot\nabla G):G
  =\tfrac12\int W\cdot\nabla |G|_F^2=0.
  \]
  Its cutoff error is bounded by \(C R^{-1}\|W\|_\infty\int_{R<|y|<2R}|G|^2\).

- The drift contributes \(-\tfrac34\|G\|_2^2\), since
  \[
  \tfrac12\int (y\cdot\nabla G):G
  =-\tfrac34\|G\|_2^2
  \]
  in dimension three. The cutoff error is bounded by a constant times the \(L^2\) tail of \(G\).

- The zeroth-order term \(+G\) contributes \(+\|G\|_2^2\). Thus drift plus zeroth order contributes \(+\tfrac14Y\).

- Viscosity contributes \(+\nu\|\nabla G\|_2^2\); its cutoff cross term tends to zero by Cauchy–Schwarz and \(R^{-1}\|\nabla G\|_{L^2(A_R)}\|G\|_{L^2(A_R)}\to0\).

- Pressure vanishes distributionally. For each \(k\),
  \[
  \int \partial_k\partial_iq\,G_{ik}
  =-\int\partial_kq\,\partial_i\partial_kW_i
  =-\int\partial_kq\,\partial_k(\nabla\cdot W)=0.
  \]
  With \(\chi_R\), the only boundary term is bounded by
  \(C R^{-1}\|\nabla q\|_{L^2(A_R)}\|G\|_{L^2(A_R)}\to0\).

- The cubic term is integrable because \(G\in L^\infty_sL^2_y\cap L^2_s\dot H^1_y\), hence \(G\in L^3_{s,y}\).

Consequently, for finite \(a<b\),
\[
\frac12(Y(b)-Y(a))
+\nu\int_a^b\|\nabla G\|_2^2\,ds
+\frac14\int_a^bY(s)\,ds
+\int_a^b\!\int_{\mathbb R^3}(G^2:G)\,dy\,ds=0.
\tag{6}
\]
In particular \(Y\) is absolutely continuous.
## 3. Sharp trace-free cubic bound

Since \(\operatorname{tr}G=\nabla\cdot W=0\), every pointwise matrix \(G\) is trace-free. For a real trace-free \(3\times3\) matrix,
\[
\boxed{|G^2:G|\le \frac1{\sqrt6}|G|_F^3.}
\tag{7}
\]

For completeness, write \(G=S+\Omega\), where \(S^T=S\), \(\operatorname{tr}S=0\), and \(\Omega^T=-\Omega\). Direct expansion gives
\[
G^2:G=\operatorname{tr}(G^2G^T)
=\operatorname{tr}(S^3)-\operatorname{tr}(S\Omega^2).
\]
The eigenvalues of a trace-free symmetric \(3\times3\) matrix satisfy
\[
|\operatorname{tr}(S^3)|\le \frac1{\sqrt6}\|S\|_F^3,
\qquad
\|S\|_{\mathrm{op}}\le\sqrt{\frac23}\|S\|_F.
\]
Writing \(\Omega_{ij}=-\tfrac12\epsilon_{ijk}\omega_k\) gives
\[
\Omega^2=\tfrac14(\omega\otimes\omega-|\omega|^2I),
\qquad \|\Omega\|_F^2=\tfrac12|\omega|^2.
\]
Therefore
\[
|\operatorname{tr}(S\Omega^2)|
\le\tfrac14|\omega|^2\|S\|_{\mathrm{op}}
\le\tfrac1{\sqrt6}\|S\|_F\|\Omega\|_F^2.
\]
Adding the two bounds and using Frobenius orthogonality of \(S\) and \(\Omega\) proves (7). Equality is attained by a scalar multiple of \(\operatorname{diag}(2,-1,-1)\).

By interpolation and the homogeneous Sobolev inequality,
\[
\|G\|_3^3
\le \|G\|_2^{3/2}\|G\|_6^{3/2}
\le C_S^{3/2}Y^{3/4}\|\nabla G\|_2^{3/2}.
\]
Young's inequality therefore gives, for a constant \(C_{\nu,S}\),
\[
\left|\int_{\mathbb R^3}G^2:G\,dy\right|
\le \frac{\nu}{2}\|\nabla G\|_2^2+C_{\nu,S}Y^3.
\tag{8}
\]
Combining (6) and (8) yields, almost everywhere,
\[
Y'(s)\le 2C_{\nu,S}Y(s)^3.
\tag{9}
\]

## 4. Zero-slice uniqueness and recurrent nonvanishing

Fix any finite interval \([s_0,s_1]\). Continuity of \(G\) in \(L^2\) makes \(M=\sup_{[s_0,s_1]}Y\) finite. Equation (9) implies
\[
Y'(s)\le 2C_{\nu,S}M^2Y(s).
\]
If \(Y(s_0)=0\), Gronwall gives \(Y=0\) throughout \([s_0,s_1]\). Since \(s_1\) is arbitrary, \(G=0\) for all \(s\ge s_0\). Hence \(W(s,\cdot)\) is spatially constant there; the \(r^{-1}\) tail forces that constant to be zero.

Relative DSS transports a zero phase to every phase: differentiating (2),
\[
G(s+P,y)=QG(s,Q^{-1}y)Q^{-1}.
\]
The Frobenius \(L^2\) norm is invariant under this orthogonal conjugation. Thus a zero phase and forward uniqueness imply \(G\equiv0\) on all of \(\mathbb R\), and the decay forces \(W\equiv0\).

For a nonzero profile, \(Y(s)>0\) at every phase. Since \(Y\) is continuous and \(P\)-periodic, compactness of one period gives (4).

## 5. Consequence for physical \(\dot H^1\) tracking

Suppose a separate stability theorem constructs a classical unforced solution with similarity representation \(U=W+E\), and
\[
\|\nabla E(s)\|_2\longrightarrow0.
\]
Let \(c_*=\inf_s\|\nabla W(s)\|_2>0\), supplied by (4). Then for all sufficiently large \(s\),
\[
\|\nabla U(s)\|_2\ge c_*/2.
\]
The exact three-dimensional similarity scaling
\[
\|\nabla_xu(t)\|_2=(T-t)^{-1/4}\|\nabla_yU(s)\|_2
\]
therefore gives
\[
\boxed{\|\nabla_xu(t)\|_2\ge
\tfrac12c_*(T-t)^{-1/4}}
\]
for every sufficiently late \(t<T\), not merely along a recurrent sequence.

This closes only the nonvanishing sub-obligation in the conditional tracking route. It does not construct the profile, establish its tail hypotheses, prove the stability theorem, or verify the numerical certificate.

## 6. Scope and proof obligations

- The velocity \(W\) need not belong to \(L^2\); only \(G=\nabla W\) must be in \(L^2\).
- The \(L^2\) Laplacian and canonical pressure-gradient bounds must be established. The cited subleading-tail lemma supplies them only under its stated whole-space tail assumptions.
- Smoothness, uniform tail control, and \(L^2\)-continuity of \(G(s)\) are required to justify the time-endpoint limits.
- The proof is for \(\mathbb R^3\). On a torus, a zero-gradient phase may be a nonzero constant velocity; impose a zero-mean or fixed-mean condition before concluding \(W=0\).
- This argument does not turn weak-solution nonuniqueness, forced blow-up, or a numerical profile into smooth-data unforced blow-up.

**Conclusion:** the gradient-energy identity supplies a zero-slice uniqueness principle for a non-\(L^2\) velocity profile with finite \(L^2\) gradient and Laplacian. Combined with relative DSS, it upgrades nontriviality to a uniform positive \(\dot H^1\) profile norm.
