# Interior pressure matching for finite-energy cutoffs of a \(1/r\) DSS tail

**Date:** 2026-12-05

**Classification:** conditional analytic lemma with exact kernel constants for pressure and pressure-gradient matching. It complements the finite-energy cutoff analysis; it does not establish the required cutoff construction or the blow-up theorem.

## 1. Setup

Let \(U\) be a smooth divergence-free field on \(\mathbb R^3\setminus B_1\), and let \(U_R\) be another smooth divergence-free field such that
\[
U_R(x)=U(x)\quad (|x|<R),
\]
and
\[
|U(x)|\leq A|x|^{-1},\qquad
|U_R(x)|\leq A_R|x|^{-1}\quad (|x|\geq R).
\]
The second field may be compactly supported. Define
\[
B=A^2+A_R^2,\qquad
\delta T=U_R\otimes U_R-U\otimes U.
\]
Then \(\delta T=0\) in \(B_R\), and
\[
|\delta T(x)|_F\leq B|x|^{-2}\quad (|x|\geq R).
\]

For a divergence-free velocity \(v\), use the pressure normalization
\[
-\Delta p_v=\partial_i\partial_j(v_iv_j),\qquad
p_v=G*\partial_i\partial_j(v_iv_j)
=\partial_i\partial_jG*(v_iv_j),
\quad G(x)=\frac1{4\pi|x|}.
\]
Consequently
\[
\delta p_R:=p_{U_R}-p_U
=\partial_i\partial_jG*\delta T_{ij}.
\]
Since \(\delta T\) is supported outside \(B_R\), \(\delta p_R\) is harmonic throughout \(B_R\).

## 2. Exact kernel constants

The Newtonian kernel satisfies
\[
\partial_{ij}G(x)=
\frac{3x_ix_j-|x|^2\delta_{ij}}{4\pi|x|^5}.
\]
Its Hessian eigenvalues are \(2,-1,-1\), divided by \(4\pi|x|^3\), hence
\[
\|D^2G(x)\|_F=\frac{\sqrt6}{4\pi}|x|^{-3}.
\]
The third derivative is
\[
\partial_{ijk}G(x)=
\frac{3(\delta_{ij}x_k+\delta_{ik}x_j+\delta_{jk}x_i)}{4\pi|x|^5}
-\frac{15x_ix_jx_k}{4\pi|x|^7}.
\]
At \(x=e_3\), its nonzero entries are \(-6\) in the \(333\) slot and \(3\) in the six permutations of \(113\) and \(223\). Rotational invariance therefore gives
\[
\|D^3G(x)\|_F=\frac{3\sqrt{10}}{4\pi}|x|^{-4}.
\]

## 3. Pressure and gradient matching

Fix \(0\leq\theta<1\). If \(|x|\leq\theta R\) and \(|y|\geq R\), then
\[
|x-y|\geq(1-\theta)|y|.
\]
Using the exact Hessian constant,
\[
\begin{aligned}
|\delta p_R(x)|
&\leq \frac{\sqrt6}{4\pi}B(1-\theta)^{-3}
\int_{|y|\geq R}|y|^{-5}\,dy\\
&=\boxed{\frac{\sqrt6}{2}B(1-\theta)^{-3}R^{-2}}.
\end{aligned}
\]
Similarly, using the exact third-derivative constant,
\[
\begin{aligned}
|\nabla\delta p_R(x)|
&\leq \frac{3\sqrt{10}}{4\pi}B(1-\theta)^{-4}
\int_{|y|\geq R}|y|^{-6}\,dy\\
&=\boxed{\sqrt{10}B(1-\theta)^{-4}R^{-3}}.
\end{aligned}
\]
Thus, for every fixed interior fraction \(\theta<1\),
\[
\|\delta p_R\|_{L^\infty(B_{\theta R})}=O(R^{-2}),
\qquad
\|\nabla\delta p_R\|_{L^\infty(B_{\theta R})}=O(R^{-3}).
\]
The pressure bound uses the decaying Newtonian-potential normalization; the gradient bound is gauge invariant. The \(R^{-2}\) constant mode can be changed by the usual time-dependent pressure gauge.

More generally, define
\[
K_k=4\pi\sup_{|x|=1}\|D^{k+2}G(x)\|_F.
\]
For each fixed integer \(k\geq0\),
\[
\boxed{
\|D^k\delta p_R\|_{L^\infty(B_{\theta R})}
\leq
\frac{K_k}{k+2}B(1-\theta)^{-k-3}R^{-k-2}.
}
\]
In particular \(K_0=\sqrt6\) and \(K_1=3\sqrt{10}\).

## 4. Harmonic multipole interpretation

Because \(\delta p_R\) is harmonic in \(B_R\), it has a regular solid-harmonic expansion there:
\[
\delta p_R(r,\omega)=
\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}
c_{\ell m}(R)r^\ell Y_{\ell m}(\omega).
\]
The derivative estimate at the origin implies, for every fixed \(\ell,m\),
\[
|c_{\ell m}(R)|\leq C_{\ell m}B R^{-\ell-2}.
\]
The \(\ell=0\) term is a pressure gauge constant. The first nonconstant multipole, \(\ell=1\), produces a uniform pressure-gradient correction of order \(R^{-3}\); higher multipoles decay faster in the interior.

## 5. Relation to finite-energy localization

A \(1/r\) velocity tail need not be small in \(L^2\) when cut off; its \(L^2\) tail is generally divergent. Nevertheless, if the divergence-free cutoff also satisfies
\[
|\nabla(U_R-U)(x)|\leq C A|x|^{-2}\quad (|x|\geq R),
\]
then
\[
\|\nabla(U_R-U)\|_2\leq 2\sqrt\pi\,CA\,R^{-1/2}.
\]
The pressure gradient in any fixed interior fraction is smaller, \(O(R^{-3})\), under the stated velocity-envelope assumptions. This separates the local pressure-matching obligation from the global \(L^2\) size of the discarded tail.

For a time-periodic DSS profile, the estimates are uniform over the similarity period whenever \(A\) and \(A_R\) are uniformly bounded there.

## 6. Remaining obligations

The exact profile-to-blow-up argument must still provide a divergence-free compactly supported cutoff \(U_R\) that equals \(U\) on \(B_R\), together with a uniform \(A_R/r\) envelope for the corrected field. This lemma then controls the induced pressure multipoles in the interior. It does not prove that the full nonlinear stability argument closes.
