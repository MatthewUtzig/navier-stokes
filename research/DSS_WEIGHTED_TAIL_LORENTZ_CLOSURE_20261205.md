# Lorentz closure for the DSS weighted far-stress tail

**Date:** 2026-12-05
**Task:** NS-24
**Related results:** PR #762 (weighted far-pressure tail), PR #758 (Lorentz tensor Riesz bound), PR #750 (weak-profile/Lorentz pressure route)
**Classification:** R1 conditional weighted-tail closure.

## 1. Result

Let
\[
E=U-W,\qquad F=U\otimes U-W\otimes W
=E\otimes U+W\otimes E.
\]
Use the standard rearrangement Lorentz norms on \(\mathbb R^3\). If
\[
E(s)\in L^{3,2},\qquad U(s),W(s)\in L^{3,\infty},
\]
then the time-integrated weighted tail in PR #762 satisfies
\[
\boxed{
\mathfrak T_{n,R}
\leq \frac{3}{4R^2}
\int_{I_n}
\|E(s)\|_{L^{3,2}}
\left(\|U(s)\|_{L^{3,\infty}}+
      \|W(s)\|_{L^{3,\infty}}\right)ds.
}
\tag{1.1}
\]
Thus the PR #762 tail hypothesis is automatically finite under these critical Lorentz receipts. In particular, if the weak-\(L^3\) norms are uniformly bounded and \(E\in L^1(I_n;L^{3,2})\), then \(\mathfrak T_{n,R}<\infty\), with an explicit \(R^{-2}\) decay.

## 2. Lorentz product and dual estimates

For the standard rearrangement convention,
\[
\|f\|_{L^{p,q}}=
\left(\int_0^\infty
[t^{1/p}f^*(t)]^q\,\frac{dt}{t}\right)^{1/q},
\qquad
\|f\|_{L^{p,\infty}}=\sup_{t>0}t^{1/p}f^*(t).
\]
The rearrangement inequality
\[
(fg)^*(t)\leq f^*(t/2)g^*(t/2)
\]
gives
\[
\|fg\|_{L^{3/2,2}}
\leq 2^{2/3}
\|f\|_{L^{3,2}}\|g\|_{L^{3,\infty}}.
\tag{2.1}
\]
Also, monotonicity of \(f^*\) gives
\[
\|h\|_{L^{3/2,\infty}}
\leq \frac{2}{\sqrt3}\|h\|_{L^{3/2,2}}.
\tag{2.2}
\]
Finally, rearrangement Hölder gives
\[
\int |ab|
\leq \|a\|_{L^{3,1}}\|b\|_{L^{3/2,\infty}}.
\tag{2.3}
\]

## 3. Exact weight norm

Set
\[
w_R(y)=|y|^{-3}\mathbf1_{\{|y|>4R\}}.
\]
Writing \(a=4R\), \(c=4\pi/3\), its distribution function is
\[
d_{w_R}(\lambda)=c(\lambda^{-1}-a^3),
\quad 0<\lambda<a^{-3},
\]
and its decreasing rearrangement is
\[
w_R^*(t)=\frac{c}{ca^3+t}.
\]
Therefore
\[
\begin{aligned}
\|w_R\|_{L^{3,1}}
&=\int_0^\infty t^{-2/3}w_R^*(t)\,dt\\
&=c^{1/3}a^{-2}
\int_0^\infty\frac{z^{-2/3}}{1+z}\,dz\\
&=\left(\frac{4\pi}{3}\right)^{1/3}
\frac{2\pi}{\sqrt3}\,(4R)^{-2}\\
&=\frac{\pi}{8\sqrt3}
\left(\frac{4\pi}{3}\right)^{1/3}R^{-2}.
\end{aligned}
\tag{3.1}
\]
Using \(\pi<22/7\), \(\sqrt3>5/3\), and
\((4\pi/3)^{1/3}<13/8\),
\[
\|w_R\|_{L^{3,1}}
<\frac{429}{1120R^2}.
\tag{3.2}
\]
## 4. Tensor tail estimate

Pointwise,
\[
|F|_{\rm F}\leq |E|(|U|+|W|).
\]
Apply (2.1) to each product, (2.2) to embed into weak \(L^{3/2}\), and (2.3) with \(w_R\). The resulting constant is bounded by
\[
\frac{429}{1120R^2}
\cdot 2^{2/3}\cdot\frac{2}{\sqrt3}
<
\frac{429}{1120R^2}
\cdot\frac85\cdot\frac76
=
\frac{1001}{1400R^2}
<
\frac{3}{4R^2}.
\]
Consequently,
\[
\int_{|y|>4R}|y|^{-3}|F(s,y)|_{\rm F}\,dy
\leq
\frac{3}{4R^2}\|E(s)\|_{L^{3,2}}
\left(\|U(s)\|_{L^{3,\infty}}+
      \|W(s)\|_{L^{3,\infty}}\right).
\]
Integrating over \(I_n\) proves (1.1).

## 5. Consequence for the pressure debt

The PR #762 off-diagonal kernel estimate gives
\[
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|
\leq128R^3e_n\mathfrak T_{n,R}.
\]
Using (1.1),
\[
\boxed{
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|
\leq
96R e_n
\int_{I_n}\|E(s)\|_{L^{3,2}}
\left(\|U(s)\|_{L^{3,\infty}}+
      \|W(s)\|_{L^{3,\infty}}\right)ds.
}
\tag{5.1}
\]
This supplies a Lorentz-space sufficient condition for the far-pressure debt to vanish: it is enough that the final time integral multiplied by \(e_n\) tends to zero. If the three Lorentz receipts are uniformly bounded on periods of length \(P\), then
\[
\mathfrak T_{n,R}
\leq \frac{3P}{4R^2}M_E(M_U+M_W).
\]

This tail estimate is distinct from the pressure-operator bound \(C_T\) in PR #758. It uses Lorentz product/duality and the explicit exterior weight; it does not reuse or alter the tensor Riesz operator constant.

## 6. Limitations

- The estimate requires global-in-space \(L^{3,2}\) control of \(E\) and weak-\(L^3\) control of \(U,W\) at almost every similarity time.
- Local \(L^6\) tracking alone does not imply these global Lorentz bounds.
- The estimate bounds the weighted stress tail; it does not prove that the actual Navier–Stokes trajectory satisfies the required Lorentz receipts.
- Nonzero exact DSS profile existence, finite-energy reconstruction, and finite-time blow-up remain open.

**Classification:** R1 — exact Lorentz weighted-tail closure under explicit critical-space hypotheses.


## 7. Physical-time interpretation

Let \(w(t,x)=\tau^{-1/2}W(s,x/\sqrt\tau)\) and \(e=u-w\), so
\[
E(s,y)=\sqrt\tau\,e(t,\sqrt\tau y),\qquad
F(s,y)=\tau\,[e\otimes u+w\otimes e](t,\sqrt\tau y).
\]
Since \(|y|^{-3}=\tau^{3/2}|x|^{-3}\), \(dy=\tau^{-3/2}dx\), and \(ds=dt/\tau\), the weighted tail has the exact physical-space representation
\[
\mathfrak T_{n,R}
=\int_{t_n}^{t_{n+1}}\int_{|x|>4R\sqrt{T-t}}
|x|^{-3}|e\otimes u+w\otimes e|_{\rm F}\,dx\,dt.
\]
Critical Lorentz norms are invariant under the Navier–Stokes scaling, so (1.1) is equivalently
\[
\mathfrak T_{n,R}
\leq \frac{3}{4R^2}
\int_{t_n}^{t_{n+1}}\frac{
\|e(t)\|_{L^{3,2}}
(\|u(t)\|_{L^{3,\infty}}+\|w(t)\|_{L^{3,\infty}})
}{T-t}\,dt.
\]
The time weight \((T-t)^{-1}\) is essential. The finite-energy inequality alone does not control this critical weighted integral; no such implication is used here. The Lorentz receipts are an additional, explicit hypothesis on the actual trajectory and comparison profile.
