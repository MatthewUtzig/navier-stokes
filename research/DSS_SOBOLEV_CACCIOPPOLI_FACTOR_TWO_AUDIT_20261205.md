# Factor-of-two correction to Sobolev-absorbed DSS Caccioppoli

**Date:** 2026-12-05
**Task:** NS-18
**Source audited:** PR #750, head \`775a0bf0c8ff15f12b6241df0f7d3c1ffb11c106\`
**Classification:** R1 algebraic correction under the stated localized energy identity; not a blow-up theorem.

## 1. Scope

PR #750 replaces local \(L^\infty\) bounds on a DSS comparison profile \(W\) and its gradient by global \(L^6\) and \(L^2\)-gradient receipts, using Sobolev absorption. The Hölder/Sobolev estimates in its Sections 3–4 are consistent at the level of the displayed norms. The periodwise energy step in Section 5, however, carries a factor-of-two mismatch.

Write
\[
E_{0,n}:=\|\phi E(s_n)\|_2^2,\qquad
G_n^2:=\int_{I_n}\int_{\mathbb R^3}\phi^2|\nabla E|^2.
\]
The quantity \(G_n^2\) is the full weighted gradient integral, not half that integral.

## 2. Coefficient forced by the localized identity

The exact localized identity has the diffusion term \(+\int\phi^2|\nabla E|^2\) on its left. The cutoff cross term is bounded in the cited relative-energy note by
\[
2\left|\int\phi E_j\,\partial_iE_j\,\partial_i\phi\right|
\leq \frac12\int\phi^2|\nabla E|^2
+2\int|\nabla\phi|^2|E|^2.
\]
After this estimate, the remaining gradient coefficient on the left is \(1/2\), not \(1\). The \(2C_\phi^2\) contribution in the base budget is precisely the corresponding cutoff-debt term.

Let \(B_{0,n}\) denote the other integrated terms in equation (5.1) of PR #750, and retain its Sobolev-absorption receipts
\[
a=2S_3\sqrt{3PC_G},\qquad
b=4S_3C_\phi |B_{2R}|^{1/6}P\sqrt{3C_G}.
\]
The energy inequality justified by the preceding identity is
\[
\frac12\|\phi E(s_{n+1})\|_2^2+\frac12G_n^2
\leq \frac12E_{0,n}+B_{0,n}+a e_nG_n+b e_n^2.
\]
## 3. Correct Young absorption

Use the exact scalar inequality
\[
a e_nG_n\leq \frac14G_n^2+a^2e_n^2,
\]
which follows from \((G_n/2-ae_n)^2\geq0\). Drop the nonnegative terminal energy and move the \(G_n^2/4\) term to the left:
\[
\frac14G_n^2\leq \frac12E_{0,n}+B_{0,n}+(a^2+b)e_n^2.
\]
Therefore the corrected periodwise estimate is
\[
\boxed{G_n^2\leq 2E_{0,n}+4B_{0,n}+4(a^2+b)e_n^2.}
\tag{3.1}
\]

By contrast, PR #750's displayed equation (5.2) is
\[
G_n^2\leq E_{0,n}+2B_{0,n}+(a^2+2b)e_n^2,
\]
which would follow from an energy inequality with coefficient \(1\) on \(G_n^2\). That is not the coefficient supplied by the stated cutoff estimate.

The discrepancy is substantive. In the pure absorption case \(E_{0,n}=B_{0,n}=b=0\), \(a=e_n=1\), the valid inequality is \(\tfrac12G_n^2\leq G_n\), which permits \(G_n=2\) and \(G_n^2=4\). The PR expression would give \(G_n^2\leq1\). The corrected bound gives \(4\), exactly the value required in this test.

## 4. Expanded conservative receipt

Use the same receipts as PR #750:
\[
E_{0,n}\leq4|B_{2R}|^{1/3}e_n^2,
\]
\[
\begin{aligned}
B_{0,n}={}&4P|B_{2R}|^{1/3}
 \left(\frac14+2C_\phi^2+\frac12D_\phi\right)e_n^2\\
&+4PC_\phi M_6|B_{2R}|^{1/6}e_n^2
 +8PC_\phi e_n^3\\
&+8PC_\phi C_{\mathcal T}M e_n^2
 +2|B_{2R}|^{1/6}e_n\rho_n.
\end{aligned}
\]
For integer \(R\geq1\), \(|B_{2R}|^{1/3}<4R\) and \(|B_{2R}|^{1/6}<2R\). Substituting these bounds into (3.1) gives
\[
\boxed{
G_n^2\leq \Lambda_{\rm corr}e_n^2
+32PC_\phi e_n^3+16R e_n\rho_n,
}
\tag{4.1}
\]
where
\[
\begin{aligned}
\Lambda_{\rm corr}={}&32R
+64PR\left(\frac14+2C_\phi^2+\frac12D_\phi\right)\\
&+32PC_\phi M_6R
+32PC_\phi C_{\mathcal T}M\\
&+48S_3^2PC_G
+32S_3C_\phi RP\sqrt{3C_G}.
\end{aligned}
\tag{4.2}
\]
For an exact-rational certificate, replace \(\sqrt{3C_G}\) by a supplied rational upper bound; the accompanying checker constructs one by integer arithmetic.

The coefficients of the \(e_n^2\), \(e_n^3\), and \(e_n\rho_n\) terms in (4.1) are twice the corresponding coefficients in PR #750's equation (5.3). This is the direct propagation of the missing \(1/2\) on the gradient term.

## 5. Consequence and limits

For fixed finite receipts, \(e_n\to0\) and \(e_n\rho_n\to0\) still imply \(G_n\to0\). Thus the qualitative Sobolev-absorption route is not lost; its quantitative receipt must be enlarged as above before using it in the subsequent BKM margin.

This audit does **not** supply the actual \(L^{3,2}\) trajectory-to-profile convergence, a certified tensor double-Riesz norm \(C_{\mathcal T}\), the common pressure gauge, a nonzero exact DSS profile, Floquet stability, or smooth finite-energy reconstruction. It therefore does not establish a Navier–Stokes blow-up solution.

## 6. Reproduction

Run:
\`python3 -B -m unittest research/test_dss_caccioppoli_factor_two_audit.py -v\`

The tests use only exact \`Fraction\` arithmetic and include the saturating pure-absorption check above.
