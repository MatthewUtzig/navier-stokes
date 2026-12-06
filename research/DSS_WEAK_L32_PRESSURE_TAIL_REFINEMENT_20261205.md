# DSS far-pressure refinement: exact Frobenius kernel and weak-L^{3/2} stress receipt

Date: 2026-12-05

Status: R1 conditional analytic lemma. This refines the far-pressure step in PR #735 and the time-integrated weighted-stress transfer in PR #762. It does not establish the required stress receipt for an actual Navier–Stokes trajectory.

## 1. Setup and conventions

Let
\[
K_{ij}(z)=\frac{3z_i z_j-|z|^2\delta_{ij}}{4\pi |z|^5},\qquad z\ne0,
\]
be the off-origin pressure Hessian kernel for the convention
\(-\Delta p=\partial_i\partial_j F_{ij}\). The distributional delta
term in the full Hessian is supported at \(z=0\) and is absent from this
far-field region because \(|x-y|\ge2R>0\). Let
\(F(s,y)\) be a matrix-valued stress, with Frobenius norm
\(|F|_F=(\sum_{i,j}|F_{ij}|^2)^{1/2}\). For a radius \(R>0\), define
\[
\Pi_{\rm far}(s,x)=\int_{|y|>4R}K(x-y):F(s,y)\,dy,
\qquad x\in B_{2R}.
\]
For a time interval \(I_n\), define the weighted tail
\[
\mathfrak T_{n,R}=\int_{I_n}\int_{|y|>4R}|y|^{-3}|F(s,y)|_F\,dy\,ds.
\]
Let \(A_\phi\subset B_{2R}\) and
\(e_n=\operatorname*{ess,sup}_{s\in I_n}\|E(s)\|_{L^6(B_{4R})}\).

The Lorentz weak norm used below is explicitly
\[
\|G\|_{L^{3/2,\infty}(\Omega)}
=\sup_{\lambda>0}\lambda
\big|\{y\in\Omega:|G(y)|_F>\lambda\}\big|^{2/3}.
\]
No normalization factors are hidden in this definition.
## 2. Exact Frobenius contraction

The matrix \(3\widehat z\widehat z^{\mathsf T}-I\) has eigenvalues
\(2,-1,-1\), hence
\[
|K(z)|_F=\frac{\sqrt6}{4\pi}|z|^{-3}.
\]
For \(|x|\le2R\) and \(|y|>4R\),
\(|x-y|\ge |y|-2R\ge |y|/2\). Frobenius Cauchy–Schwarz therefore gives
\[
|K(x-y):F(s,y)|
\le \frac{2\sqrt6}{\pi}|y|^{-3}|F(s,y)|_F.
\tag{2.1}
\]
This replaces the componentwise estimate \(3/(2\pi)|x-y|^{-3}|F|_F\)
used in the earlier pressure receipt.

Integrating (2.1), then applying Hölder on \(A_\phi\), yields
\[
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|
\le \frac{2\sqrt6}{\pi}|B_{2R}|^{5/6}e_n\mathfrak T_{n,R}.
\]
Since \(|B_{2R}|=(32\pi/3)R^3<64R^3\), we retain the sharper power
\(|B_{2R}|^{5/6}<32R^{5/2}\), rather than replacing it by \(32R^3\).
Thus
\[
\boxed{
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|
\le \frac{64\sqrt6}{\pi}R^{5/2}e_n\mathfrak T_{n,R}.
}
\tag{2.2}
\]
For \(R\ge1\), the coefficient in (2.2) is less than half the earlier
\(128R^3e_n\mathfrak T_{n,R}\) coefficient:
\[
\frac{(64\sqrt6/\pi)R^{5/2}}{128R^3}
=\frac{\sqrt6}{2\pi\sqrt R}<\frac5{12}<\frac12.
\]

## 3. A scale-critical weak-L^{3/2} receipt

Define the time-integrated exterior stress norm
\[
\mathcal K_{n,R}
=\int_{I_n}
\big\|\mathbf1_{\{|y|>4R\}}F(s,\cdot)\big\|_{L^{3/2,\infty}(\mathbb R^3)}
\,ds.
\]
This is a scale-critical stress receipt. For a single quadratic stress
\(F=W\otimes W\), the chosen norm satisfies the exact identity
\[
\|W\otimes W\|_{L^{3/2,\infty}}
=\|W\|_{L^{3,\infty}}^2,
\]
because \(|W\otimes W|_F=|W|^2\). For the difference stress
\(F=U\otimes U-W\otimes W=E\otimes U+W\otimes E\), an optional
sufficient receipt follows if \(E,U,W\in L^{3,\infty}\). The distribution
function estimate
\[
\|fg\|_{L^{3/2,\infty}}
\le 2^{2/3}\|f\|_{L^{3,\infty}}\|g\|_{L^{3,\infty}}.
\]
For the product, split \(\{|fg|>\lambda\}\) into
\(\{|f|>a\}\cup\{|g|>\lambda/a\}\) and optimize at
\(a=(\lambda\|f\|_{3,\infty}/\|g\|_{3,\infty})^{1/2}\).
For the sum, use
\(\{|G+H|>\lambda\}\subset
\{|G|>\lambda/2\}\cup\{|H|>\lambda/2\}\), which gives the
weak-\(L^{3/2}\) quasi-triangle bound
\(\|G+H\|_{L^{3/2,\infty}}\le2(\|G\|+\|H\|)\). These estimates give
\[
\|F\|_{L^{3/2,\infty}}
\le 2^{5/3}\|E\|_{L^{3,\infty}}
\left(\|U\|_{L^{3,\infty}}+\|W\|_{L^{3,\infty}}\right).
\]
This is a sufficient bridge, not a consequence of local \(L^6\)
tracking. The direct stress receipt remains the least-assumptive statement.

Set \(w_R(y)=|y|^{-3}\mathbf1_{\{|y|>4R\}}\). Its decreasing
rearrangement is
\[
w_R^*(t)=\left((4R)^3+\frac{3t}{4\pi}\right)^{-1}.
\]
Consequently, using \(B(1/3,2/3)=2\pi/\sqrt3\),
\[
\begin{aligned}
\|w_R\|_{L^{3,1}}
&=\int_0^\infty t^{-2/3}w_R^*(t)\,dt\\
&=\frac{\pi}{8\sqrt3}\left(\frac{4\pi}{3}\right)^{1/3}R^{-2}
=:C_LR^{-2}.
\end{aligned}
\]
Lorentz Hölder, with the weak norm convention fixed in §1, has constant one:
\[
\int_{|y|>4R}|F(s,y)|_F|y|^{-3}\,dy
\le C_LR^{-2}
\big\|\mathbf1_{\{|y|>4R\}}F(s,\cdot)\big\|_{L^{3/2,\infty}}.
\]
After time integration,
\[
\boxed{\mathfrak T_{n,R}\le C_LR^{-2}\mathcal K_{n,R}.}
\tag{3.1}
\]
Combining (2.1) with Lorentz Hölder also gives the pointwise pressure receipt
\[
\|\Pi_{\rm far}(s,\cdot)\|_{L^\infty(B_{2R})}
\le C_{\rm weak,pressure}R^{-2}
\big\|\mathbf1_{\{|y|>4R\}}F(s,\cdot)\big\|_{L^{3/2,\infty}},
\]
where
\[
C_{\rm weak,pressure}=\frac{2\sqrt6}{\pi}C_L
=\frac{1}{2\sqrt2}\left(\frac{4\pi}{3}\right)^{1/3}<\frac35.
\]
Combining with \(|B_{2R}|^{5/6}<32R^{5/2}\) gives the main alternative flux receipt:
\[
\boxed{
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|
\le C_{\rm weak,flux}R^{1/2}e_n\mathcal K_{n,R},
\quad
C_{\rm weak,flux}=32C_{\rm weak,pressure}
=8\sqrt2\left(\frac{4\pi}{3}\right)^{1/3}<19.
}
\tag{3.2}
\]
