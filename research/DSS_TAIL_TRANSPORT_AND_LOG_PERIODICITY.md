# DSS tail transport and asymptotic log-periodicity

**Date:** 2026-12-05  
**Status:** conditional asymptotic theorem; the transport calculation is rigorous under the stated tail and derivative hypotheses.  
**Parent research:** pressure dipole cancellation and finite-radius pressure-flux defect analysis.

## 1. Profile equation and hypotheses

Use backward similarity variables in which the profile satisfies
\[
\partial_sW+\frac12 y\cdot\nabla W+\frac12W
-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume a discrete self-similarity relation
\[
W(s+S_0,y)=Q\,W(s,Q^{-1}y),
\]
where \(S_0>0\) and \(Q\in SO(3)\) is fixed (the untwisted case is \(Q=I\)).

Write \(r=|y|\), \(\theta=y/r\), \(\rho=\log r\), and assume a uniform tail expansion
\[
W(s,r\theta)=r^{-1}A(s,\rho,\theta)+E(s,r,\theta).
\]
For some \(\delta>0\), suppose, uniformly in \(s\) over one period and in \(\theta\),
\[
|\partial_s^a\nabla_y^m E(s,y)|
\le C_{a,m}r^{-1-\delta-m},
\quad a=0,1,\quad m=0,1,2.
\]
Assume also that \(A\) and its required \(s,\rho,\theta\) derivatives are bounded, and that
\[
|\nabla W|\lesssim r^{-2},\qquad
|\Delta W|\lesssim r^{-3}.
\]
These are substantive tail hypotheses; they do not follow from \(W=O(r^{-1})\) alone.

## 2. The generic critical pressure estimate (before cancellation)

The pressure equation is
\[
-\Delta q=f,\qquad
f=\partial_iW_j\,\partial_jW_i
=\partial_i\partial_j(W_iW_j).
\]
Set \(T=W\otimes W\) and \(G_i=\partial_jT_{ij}\). The tail assumptions give
\[
T=O(r^{-2}),\qquad G=O(r^{-3}),\qquad f=\nabla\cdot G=O(r^{-4}).
\]
For a globally smooth profile and the whole-space Newtonian normalization of pressure, these bounds imply the deliberately weak endpoint estimate
\[
q=O(r^{-2}\log r),\qquad
\nabla q=O(r^{-3}\log r).
\]

For completeness, the multipole estimate is as follows. Since \(G=O(r^{-3})\),
\[
\int_{B_R}f\,dy=\int_{\partial B_R}G\cdot n\,dS=O(R^{-1}),
\]
so the total mass of \(f\) is zero. Its truncated first moment obeys
\[
\int_{B_R}y_kf\,dy
=\int_{\partial B_R}y_kG\cdot n\,dS-\int_{B_R}G_k\,dy
=O(\log R).
\]
In the Newtonian potential, split the integral into \(|y|\le R/2\) and \(|y|>R/2\). On the near region, subtract the zero monopole and retain the first-moment term; its size is \(O(R^{-2}\log R)\). The quadratic Taylor remainder is \(O(R^{-2})\), because
\[
\int_{|y|\le R/2}|y|^2|f(y)|\,dy=O(R).
\]
The far region contributes \(O(R^{-2})\). Differentiating the kernel gives the corresponding gradient estimate \(O(R^{-3}\log R)\).

This weak estimate is used only to derive the leading transport law. It does not assume the later no-log pressure cancellation, so the argument is not circular.

## 3. Leading-order transport in logarithmic radius

For \(W_0=r^{-1}A(s,\rho,\theta)\),
\[
\partial_sW_0+\frac12y\cdot\nabla W_0+\frac12W_0
=r^{-1}\left(\partial_sA+\frac12\partial_\rho A\right).
\]
The contribution of \(E\) to the same expression is \(O(r^{-1-\delta})\). The nonlinear and viscous terms are \(O(r^{-3})\), while the generic pressure estimate above gives \(\nabla q=O(r^{-3}\log r)\). Substitution into the profile equation therefore yields
\[
D(s,\rho,\theta):=
\partial_sA+\frac12\partial_\rho A
=O(r^{-\delta})+O(r^{-2}\log r).
\]
For every
\[
0<\eta<\min\{\delta,2\},
\]
we have the uniform estimate \(D=O(e^{-\eta\rho})\).

Integrating along the characteristics \((s+\tau,\rho+\tau/2)\) over one profile period gives, with \(L=S_0/2\),
\[
A(s+S_0,\rho+L,\theta)
=A(s,\rho,\theta)+O(e^{-\eta\rho}).
\]
The exact DSS relation and the tail expansion also imply
\[
A(s+S_0,\rho,\theta)
=Q\,A(s,\rho,Q^{-1}\theta)+O(e^{-\delta\rho}).
\]
Combining these relations (and decreasing \(\eta\) if needed) gives the asymptotic twisted log-periodicity law
\[
\boxed{
A(s,\rho+L,\theta)
=Q^{-1}A(s,\rho,Q\theta)+O(e^{-\eta\rho}).
}
\]
For \(Q=I\), the leading velocity coefficient is asymptotically periodic in \(\rho\) with period \(L=S_0/2\).

## 4. Extracting an exact periodic leading coefficient

Suppose \(Q\) is a fixed rotation about one axis by angle \(\phi\). Let \(R_\rho\) be the rotation about that axis by angle \(-\phi\rho/L\), so \(R_L=Q^{-1}\), and define the co-rotating coefficient
\[
\widetilde A(s,\rho,\theta)
=R_\rho^{-1}A(s,\rho,R_\rho\theta).
\]
The twisted shift law becomes
\[
\widetilde A(s,\rho+L,\theta)
=\widetilde A(s,\rho,\theta)+O(e^{-\eta\rho}).
\]
For \(\rho\) in a fixed interval of length \(L\), the sequence
\(\widetilde A(s,\rho+nL,\theta)\) is Cauchy: its successive differences are bounded by a convergent geometric series. Define
\[
A_\infty(s,\rho,\theta)
=\lim_{n\to\infty}\widetilde A(s,\rho+nL,\theta).
\]
Then \(A_\infty\) is exactly \(L\)-periodic and
\[
\widetilde A(s,\rho,\theta)-A_\infty(s,\rho,\theta)
=O(e^{-\eta\rho}).
\]
More precisely, if the shift defect is bounded by \(C_k e^{-\eta\rho}\) in \(C^k\), summing the geometric series gives
\[
\|\widetilde A-A_\infty\|_{C^k}
\leq \frac{C_k}{1-e^{-\eta L}}e^{-\eta\rho}.
\]
If the same shift-defect bounds hold for the required derivatives, convergence holds in the corresponding \(C^2\) or Sobolev topology. Transforming back gives an exact fixed-axis twisted DSS leading coefficient plus an \(O(r^{-\eta})\) correction.

If the convergence includes first derivatives, passing the vanishing transport defect to the limit shows that \(A_\infty\) satisfies \(\partial_sA_\infty+\tfrac12\partial_\rho A_\infty=0\). In the untwisted case this gives \(A_\infty(s,\rho,\theta)=\mathcal A(\rho-s/2,\theta)\).

Thus, under the stated expansion and derivative assumptions, the profile equation and its DSS symmetry do more than suggest a log-periodic tail: they produce one as the asymptotic leading coefficient. The transport equation is the mechanism; the period \(S_0/2\) is fixed by the drift coefficient \(1/2\).
