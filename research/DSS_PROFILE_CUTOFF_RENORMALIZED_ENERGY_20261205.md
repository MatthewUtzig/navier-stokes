# Cutoff renormalized energy identity for backward DSS profiles

Date: 2026-12-05

Status: conditional profile identity with explicit boundary terms and a precise tail requirement. This is not a profile-existence or blow-up theorem.

## 1. Why the unweighted identity does not automatically apply

Consider a smooth backward discretely self-similar profile satisfying
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
The proposed profile class has the natural far-field bounds
\[
|W(s,y)|\lesssim (1+|y|)^{-1},
\qquad
|\nabla W(s,y)|\lesssim (1+|y|)^{-2}.
\]
The second bound is compatible with \(\nabla W\in L^2(\mathbb R^3)\). The first does not imply \(W\in L^2\): a nonzero \(1/|y|\) leading tail gives
\[
\int_{|y|\le R}|W|^2\,dy\sim C R.
\]
Therefore the ordinary \(L^2\) profile-energy identity cannot be applied without an additional integrability or renormalization argument.

## 2. Exact cutoff identity

Let \(\chi\in C_c^1([0,\infty))\) be radial, with \(\chi=1\) on \([0,1]\) and \(\chi=0\) on \([2,\infty)\), and set
\[
\chi_R(y)=\chi(|y|/R).
\]
Define
\[
E_R(s)=\int_{\mathbb R^3}\chi_R^2|W|^2\,dy,
\qquad
D_R(s)=\int_{\mathbb R^3}\chi_R^2|\nabla W|^2\,dy,
\]
\[
I_R(s)=\int_{\mathbb R^3}\chi_R(y\cdot\nabla\chi_R)|W|^2\,dy.
\]
Also define the three boundary terms
\[
B_R^{\rm diff}
=2\int \chi_R\sum_{j=1}^3
(\partial_j\chi_R)\,W\cdot\partial_jW\,dy,
\]
\[
B_R^{\rm conv}
=-\int\chi_R(W\cdot\nabla\chi_R)|W|^2\,dy,
\qquad
B_R^{\rm press}
=-2\int\chi_R q\,W\cdot\nabla\chi_R\,dy,
\]
and \(B_R=B_R^{\rm diff}+B_R^{\rm conv}+B_R^{\rm press}\).

Multiplying the profile equation by \(\chi_R^2W\), integrating by parts, and using incompressibility gives the exact identity
\[
\frac12E_R'(s)+D_R(s)-\frac14E_R(s)-\frac12I_R(s)+B_R(s)=0. \tag{1}
\]
If the profile is \(S\)-periodic in \(s\), then \(E_R(S)=E_R(0)\). The same holds for relative periodicity by an orthogonal spatial rotation because \(\chi_R\) is radial. Integrating (1) over one period yields
\[
\int_0^S D_R(s)\,ds
=
\frac14\int_0^S E_R(s)\,ds
+\frac12\int_0^S I_R(s)\,ds
-\int_0^S B_R(s)\,ds. \tag{2}
\]

## 3. Cancellation of the leading \(1/r\) divergence

Suppose, in addition, that the profile has a uniform asymptotic expansion
\[
W(s,r\theta)=\frac{A(s,\theta)}r+O(r^{-1-\varepsilon}),
\qquad \varepsilon>1,
\]
with enough uniformity in \(s,\theta\) to pass to the radial integrals. Assume also
\[
\nabla W=O(r^{-2}),\qquad q=O(r^{-2})
\]
uniformly at infinity, and \(\nabla W\in L^2\).

The leading contribution to \(E_R\) is proportional to
\[
R\int_0^\infty\chi(\rho)^2\,d\rho
\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta.
\]
The leading contribution to \(I_R\) is proportional to
\[
R\int_0^\infty\chi(\rho)\rho\chi'(\rho)\,d\rho
\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta.
\]
Integration by parts gives
\[
\int_0^\infty\chi(\rho)\rho\chi'(\rho)\,d\rho
=-\frac12\int_0^\infty\chi(\rho)^2\,d\rho.
\]
Consequently the order-\(R\) terms cancel in
\[
\frac14E_R+\frac12I_R.
\]

The \(O(r^{-1-\varepsilon})\) remainder contributes a radial integrand \(O(r^{-\varepsilon})\), which is integrable precisely under the stated \(\varepsilon>1\) condition. The cutoff-shell remainder is \(O(R^{1-\varepsilon})\) and tends to zero. Thus the finite part
\[
\mathcal E_{\rm ren}(s)
=
\lim_{R\to\infty}
\left[\frac14E_R(s)+\frac12I_R(s)\right]
\]
exists under these stronger tail assumptions. The limit is independent of the particular admissible radial cutoff: the difference between two choices is supported in the escaping shell, where the remainder contributes (O(R^{1-\varepsilon})\to0).

The three boundary terms in (1) are \(O(R^{-1})\): on the cutoff shell, \(W=O(R^{-1})\), \(\nabla W=O(R^{-2})\), \(\nabla\chi_R=O(R^{-1})\), \(q=O(R^{-2})\), and the shell volume is \(O(R^3)\). Dominated convergence gives \(D_R\to\|\nabla W\|_2^2\). Therefore (2) yields the conditional renormalized identity
\[
\int_0^S\|\nabla W(s)\|_2^2\,ds
=
\int_0^S\mathcal E_{\rm ren}(s)\,ds. \tag{3}
\]
The finite part is not manifestly positive term-by-term; (3) constrains it to equal the nonnegative dissipation.

## 4. What the currently stated decay bounds do not prove

The bounds \(|W|\lesssim r^{-1}\) and \(|\nabla W|\lesssim r^{-2}\) alone do not imply the asymptotic expansion with \(\varepsilon>1\). A remainder \(O(r^{-1-\varepsilon})\) with \(0<\varepsilon\le1\) can leave a divergent finite-part integral. Nor do those two bounds alone provide the pressure-tail estimate needed to show \(B_R^{\rm press}\to0\).

Accordingly, equation (3) is a conditional tool. Before applying it to the Alpöge–Buckmaster candidate, one must establish the stronger leading-tail expansion and pressure control from the actual profile equations or certificate. The ordinary \(L^2\) identity is valid under \(W\in L^2\), but that is a stronger and generally different profile class.

## 5. Recovery of the ordinary \(L^2\) identity

If \(W\in L^2\), then \(E_R\to\|W\|_2^2\), while \(I_R\to0\) because it is supported on the escaping shell and \(|y\cdot\nabla\chi_R|\) is uniformly bounded. If the boundary terms vanish, (2) reduces to
\[
\int_0^S\|\nabla W\|_2^2\,ds
=\frac14\int_0^S\|W\|_2^2\,ds.
\]
This is the usual unweighted identity under its actual integrability hypotheses.

## 6. Exact-rational cutoff check

The accompanying checker uses the piecewise polynomial
\[
\chi(\rho)=
\begin{cases}
1,&0\le\rho\le1,\\
1-3(\rho-1)^2+2(\rho-1)^3,&1\le\rho\le2,\\
0,&\rho\ge2.
\end{cases}
\]
It verifies exactly, using rational arithmetic, that
\[
\int_0^\infty\chi^2\,d\rho=\frac{48}{35},
\qquad
\int_0^\infty\chi\rho\chi'\,d\rho=-\frac{24}{35},
\]
and hence
\[
\frac14\int\chi^2+\frac12\int\chi\rho\chi'=0.
\]
The piecewise polynomial is \(C^1\), which suffices for this integration-by-parts check; smooth approximations obey the same identity.

Run:
    python3 -B research/check_dss_cutoff_energy_cancellation.py

This verifies only the cutoff cancellation algebra, not the profile asymptotics or the PDE boundary estimates.
