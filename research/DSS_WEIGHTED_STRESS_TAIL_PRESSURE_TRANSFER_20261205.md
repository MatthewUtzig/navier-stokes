# Time-integrated weighted stress-tail pressure transfer

**Date:** 2026-12-05
**Task:** NS-21
**Source generalized:** PR #735, head \`832edf90b7365aa0d6c967fff53674e8ee1bc5a5\`
**Classification:** R1 conditional analytic generalization; not a blow-up theorem.

## 1. Result

PR #735 controls the far pressure using the pointwise receipt
\[
|F(s,y)|_{\rm F}\leq C_F|y|^{-2},\qquad |y|>4R,
\]
where \(F=U\otimes U-W\otimes W\). This is a convenient sufficient condition, but it is stronger than the pressure estimate actually needs.

The far-field kernel estimate only needs the time-integrated weighted stress tail
\[
\mathfrak T_{n,R}:=
\int_{I_n}\int_{|y|>4R}|y|^{-3}|F(s,y)|_{\rm F}\,dy\,ds.
\tag{1.1}
\]
No pointwise-in-\(s\) or pointwise-in-\(y\) envelope is required. The resulting far-pressure flux is bounded by
\[
\boxed{
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|
\leq128R^3 e_n\mathfrak T_{n,R}.
}
\tag{1.2}
\]
Thus a uniform bound on \(\mathfrak T_{n,R}\), or more generally \(e_n\mathfrak T_{n,R}\to0\), is sufficient for the far-pressure debt to vanish as \(e_n\to0\).

## 2. Off-diagonal kernel estimate

Keep the canonical whole-space Riesz pressure gauge and
\[
F=U\otimes U-W\otimes W=E\otimes U+W\otimes E.
\]
For \(z\ne0\),
\[
K_{ij}(z)=\frac1{4\pi}
\frac{3z_i z_j-|z|^2\delta_{ij}}{|z|^5}.
\]
As in PR #735,
\[
\sum_{i,j}|K_{ij}(z)F_{ij}|
\leq\frac{3}{2\pi}|z|^{-3}|F|_{\rm F}.
\]
For \(x\in B_{2R}\) and \(|y|>4R\), \(|x-y|>|y|/2\). Hence
\[
|\Pi_{\rm far}(s,x)|
\leq\frac{12}{\pi}
\int_{|y|>4R}|y|^{-3}|F(s,y)|_{\rm F}\,dy
<4\int_{|y|>4R}|y|^{-3}|F(s,y)|_{\rm F}\,dy.
\tag{2.1}
\]
The local delta contribution of the distributional Riesz kernel does not act between these disjoint supports.
## 3. Time-integrated far-pressure flux

Let
\[
e_n=\operatorname*{ess\,sup}_{s\in I_n}
\|E(s)\|_{L^6(B_{4R})}.
\]
By (2.1), finite-volume Hölder, and \(A_\phi\subset B_{2R}\),
\[
\begin{aligned}
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|
&\leq4\int_{I_n}
\left(\int_{|y|>4R}|y|^{-3}|F|_{\rm F}\,dy\right)
\left(\int_{A_\phi}|E|\,dy\right)ds\\
&\leq4|B_{2R}|^{5/6}e_n\mathfrak T_{n,R}.
\end{aligned}
\]
For integer \(R\geq1\), \(|B_{2R}|<64R^3\), so
\[
|B_{2R}|^{5/6}<32R^{5/2}\leq32R^3.
\]
This proves (1.2). The time integral is inside \(\mathfrak T_{n,R}\); there is no additional factor \(P\) in (1.2).

## 4. Recovery of the pointwise \(r^{-2}\) receipt

If the stronger PR #735 hypothesis holds, then
\[
\begin{aligned}
\mathfrak T_{n,R}
&\leq P\,4\pi C_F\int_{4R}^{\infty}r^{-3}\,dr\\
&=\frac{\pi P C_F}{8R^2}
<\frac{11P C_F}{28R^2},
\end{aligned}
\]
using \(\pi<22/7\). Substitution into (1.2) gives
\[
128R^3e_n\mathfrak T_{n,R}
<\frac{352}{7}PC_FR e_n,
\]
which recovers the far-pressure constant in PR #735 exactly. Thus the new receipt strictly generalizes the pointwise-tail route without changing its published coefficient.

## 5. Weighted \(L^2\) and Hardy sufficient receipts

Because
\[
|F|_{\rm F}\leq |E|(|U|+|W|),
\]
Cauchy–Schwarz in space gives the sufficient estimate
\[
\mathfrak T_{n,R}
\leq\int_{I_n}
\||y|^{-3/2}E\|_{L^2(|y|>4R)}
\left(
\||y|^{-3/2}U\|_{L^2(|y|>4R)}
+\||y|^{-3/2}W\|_{L^2(|y|>4R)}
\right)ds.
\tag{5.1}
\]
If \(E,U,W\in\dot H^1(\mathbb R^3)\) for almost every \(s\), Hardy's inequality and \(|y|>4R\) imply
\[
\begin{aligned}
\int_{|y|>4R}|y|^{-3}|f|^2\,dy
&\leq\frac1{4R}\int_{\mathbb R^3}|y|^{-2}|f|^2\,dy\\
&\leq\frac1R\int_{\mathbb R^3}|\nabla f|^2\,dy.
\end{aligned}
\]
Consequently,
\[
\mathfrak T_{n,R}
\leq\frac1R\int_{I_n}
\|\nabla E(s)\|_2
\big(\|\nabla U(s)\|_2+\|\nabla W(s)\|_2\big)\,ds.
\tag{5.2}
\]
A further time Cauchy–Schwarz estimate bounds (5.2) by
\[
\frac1R
\left(\int_{I_n}\|\nabla E\|_2^2ds\right)^{1/2}
\left[
\left(\int_{I_n}\|\nabla U\|_2^2ds\right)^{1/2}
+
\left(\int_{I_n}\|\nabla W\|_2^2ds\right)^{1/2}
\right].
\tag{5.3}
\]
These are optional sufficient receipts, not consequences of local \(L^6\) tracking alone. In particular, the local Caccioppoli estimate does not itself provide the global \(\dot H^1\) norms in (5.3).

## 6. Explicit \(L^3\) near-pressure operator receipt

The near-field Calderón–Zygmund constant \(C_{P,3}\) in PR #735 can also be made explicit using the directional Riesz-transform norm identity cited in the merged PR #758. At \(p=3\), \(p^*=3\), so
\[
\|R_j\|_{L^3\to L^3}=\cot(\pi/6)=\sqrt3.
\]
Therefore
\[
\|R_iR_j\|_{L^3\to L^3}\leq3.
\]
Since \(|F_{ij}|\leq|F|_{\rm F}\), summing over the nine ordered tensor components gives
\[
\|\mathcal P(F)\|_3
\leq3\sum_{i,j}\|F_{ij}\|_3
\leq27\||F|_{\rm F}\|_3.
\]
Thus the local tensor pressure operator has the conservative explicit receipt
\[
\boxed{C_{P,3}\leq27.}
\tag{6.1}
\]
This is a coarse upper bound, not an optimal tensor norm. It uses the same published directional Riesz-transform norm input as PR #758, but it is an \(L^3\) tensor-to-scalar bound and must not be confused with PR #758's separately normalized \(L^{3/2,2}\) Lorentz bound.

Substituting (6.1) into the near-pressure estimate yields
\[
\int_{I_n}\|\Pi_{\rm near}\|_{L^{3/2}(A_\phi)}
\|E\|_{L^3(A_\phi)}\,ds
\leq162PR^2M_{6,\rm loc}e_n^2.
\]

## 7. Updated Caccioppoli and BKM budget

Retain the near-field pressure estimate and the other hypotheses of PR #735. Set
\[
A_W=\frac14+\Gamma_W+2C_\phi^2+C_\phi M_W^{\rm loc}+\frac12D_\phi.
\]
After substituting \(C_{P,3}\leq27\), the integrated relative-energy budget is
\[
\begin{aligned}
\mathcal B_n\leq{}&
16PR^2 A_W e_n^2+6PC_\phi R^2e_n^3\\
&+2C_\phi\left(
162PR^2M_{6,\rm loc}e_n^2
+128R^3e_n\mathfrak T_{n,R}
\right)
+4Re_n\rho_n.
\end{aligned}
\tag{7.1}
\]
Using the same localized energy identity gives the fully explicit receipt
\[
\boxed{
\begin{aligned}
G_n^2\leq{}&
\left(16R^2+32PR^2A_W
+648PC_\phi R^2M_{6,\rm loc}\right)e_n^2\\
&+12PC_\phi R^2e_n^3
+512C_\phi R^3e_n\mathfrak T_{n,R}
+8Re_n\rho_n.
\end{aligned}
}
\tag{7.2}
\]
For fixed \(R\) and finite profile receipts, (7.1)–(7.2) imply \(G_n\to0\) provided
\[
e_n\to0,\qquad e_n\rho_n\to0,\qquad
e_n\mathfrak T_{n,R}\to0.
\]
Uniform boundedness of \(\mathfrak T_{n,R}\) is a sufficient special case. The existing positive local enstrophy-mass BKM transfer from PR #735 then applies unchanged.

## 8. Remaining obligations

1. Prove the weighted stress-tail receipt (1.1), or one of the sufficient receipts (5.1)–(5.3), for the actual trajectory/profile pair.
2. Establish the local \(L^6\) tracking error \(e_n\to0\), local profile bounds, and residual condition \(e_n\rho_n\to0\).
3. Retain the canonical pressure gauge or separately control any harmonic pressure remainder.
4. Construct the nonzero exact DSS profile and match it to an actual smooth finite-energy unforced solution.

**Classification:** conditional weakening of the far-field stress hypothesis with an exact kernel/flux estimate. It does not prove the tail receipt, construct a profile, or establish finite-time blow-up.
