# Weak radial energy-flux closure for relative-periodic Navier–Stokes profiles

**Date:** 2026-12-05

**Status:** Conditional theorem from the local energy identity; not a profile-existence or blow-up theorem.

## 1. Local energy identity

Let \(W,q\) solve the unforced three-dimensional backward self-similar profile equation
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume relative periodicity
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad P>0.
\]
Dotting the equation with \(W\), using incompressibility, and writing the drift contribution in divergence form gives
\[
\partial_s\frac{|W|^2}{2}
+\nabla\cdot\left(
\frac12|W|^2W+qW-\nu(\nabla W)^TW+\frac14y|W|^2
\right)
+\nu|\nabla W|^2-\frac14|W|^2=0.
\tag{1}
\]
The coefficient \(-1/4\) is specific to dimension three.

Assume uniformly over one similarity period that
\[
W=O(r^{-1}),\qquad \nabla W=O(r^{-2}),\qquad q=O(r^{-2}).
\tag{2}
\]
No pointwise bound on \(\nabla^2W\) or \(\nabla q\) is assumed below.

## 2. Radial shell mass equation

Write \(r=|y|\), \(\theta=y/r\), \(\tau=\log r\), and define
\[
M(s,\tau)=r^2\int_{\mathbb S^2}|W(s,r\theta)|^2\,d\theta.
\]
Let the non-drift radial flux be
\[
K(s,r)=r^2\int_{\mathbb S^2}
\left[
\frac12|W|^2(W\cdot\theta)
+q(W\cdot\theta)
-\nu\,W\cdot\partial_rW
\right]d\theta.
\]
Integrating (1) over a sphere of radius \(r\), the angular divergence integrates to zero. The radial drift flux is
\(\frac14rM(s,\log r)\). Its derivative contributes
\(\frac14M+\frac14\partial_\tau M\), and the \(\frac14M\) term cancels the explicit \(-\frac14|W|^2\) term in (1). The resulting exact shell identity is
\[
\boxed{
\partial_sM+\frac12\partial_\tau M
=-2\partial_rK
-2\nu r^2\int_{\mathbb S^2}|\nabla W|^2\,d\theta.
}
\tag{3}
\]
The bounds (2) imply
\[
K(s,r)=O(r^{-1}),\qquad
r^2\int_{\mathbb S^2}|\nabla W|^2\,d\theta=O(r^{-2}).
\tag{4}
\]
The first estimate uses only \(W,\nabla W,q\), not second derivatives.

## 3. Similarity-period average has a finite far-field limit

Relative periodicity and orthogonality of \(Q\) imply
\(M(s+P,\tau)=M(s,\tau)\). Define
\[
N(\tau)=\frac1P\int_{s_0}^{s_0+P}M(s,\tau)\,ds,\qquad
\overline K(\tau)=\frac1P\int_{s_0}^{s_0+P}K(s,e^\tau)\,ds.
\]
Averaging (3) in \(s\) gives
\[
N'(\tau)
=-4e^{-\tau}\overline K'(\tau)+O(e^{-2\tau}),
\qquad \overline K(\tau)=O(e^{-\tau}).
\tag{5}
\]
For \(0\leq h\leq1\), integrate (5) from \(\tau\) to \(\tau+h\). Integration by parts yields
\[
\begin{aligned}
\int_\tau^{\tau+h}e^{-\sigma}\overline K'(\sigma)\,d\sigma
={}&e^{-(\tau+h)}\overline K(\tau+h)
-e^{-\tau}\overline K(\tau)\\
&+\int_\tau^{\tau+h}e^{-\sigma}\overline K(\sigma)\,d\sigma
=O(e^{-2\tau}).
\end{aligned}
\]
Therefore
\[
|N(\tau+h)-N(\tau)|\leq Ce^{-2\tau}
\qquad(0\leq h\leq1).
\]
Summing over unit intervals proves that a finite constant \(M_\infty\) exists with
\[
\boxed{N(\tau)=M_\infty+O(e^{-2\tau}).}
\tag{6}
\]
Equivalently, the similarity-time averaged angular mass satisfies
\[
\frac1P\int_{s_0}^{s_0+P}
\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds
=M_\infty+O(r^{-2}).
\]
This conclusion follows from the local energy flux and relative-periodic closure; it does not require a static angular tail coefficient or a pointwise second-derivative estimate.

## 4. Cutoff-independent renormalized energy

For a radial cutoff \(\chi_R(y)=\chi(|y|/R)\), define
\[
E_R(s)=\int\chi_R^2|W|^2\,dy,\qquad
D_R(s)=\int|W|^2y\cdot\nabla(\chi_R^2)\,dy,
\]
\[
\Phi_\chi(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho).
\]
Spherical coordinates give
\[
\overline{E_R+D_R}
=\int_0^\infty N(\log r)\Phi_\chi(r/R)\,dr.
\]
Since \(\int_0^\infty\Phi_\chi(\rho)\,d\rho=0\), the constant \(M_\infty\) cancels. By (6),
\(N(\log r)-M_\infty=O(r^{-2})\) at infinity; smoothness controls the finite-radius part. Dominated convergence gives the cutoff-independent limit
\[
\lim_{R\to\infty}\overline{E_R+D_R}
=\int_0^\infty\big(N(\log r)-M_\infty\big)\,dr.
\]
To identify this cutoff-independent limit, let
\[
E(R)=\overline{\int_{|y|<R}|W|^2\,dy}
=\int_0^R N(\log r)\,dr.
\]
Then \(E'(R)=N(\log R)\), and the sharp-cutoff version of
\(E_R+D_R\) is
\[
E(R)-R N(\log R).
\]
Since \(N(\log R)=L+O(R^{-2})\), we have
\(R(N(\log R)-L)=O(R^{-1})\). The corrected finite-part identity
(9) gives
\[
E(R)-R N(\log R)
=E(R)-LR-R(N(\log R)-L)
\longrightarrow 4\nu G_\infty.
\]
The dominated-convergence limit above is the same
\(\int_0^\infty(N-L)\,dr\), so
\[
\boxed{\lim_{R\to\infty}\overline{E_R+D_R}=4\nu G_\infty.}
\]
This identification is included here and does not rely on a separate
`PROFILE_RENORMALIZED_ENERGY_IDENTITY.md` file.
Thus the averaged renormalized-energy closure can be obtained using only the first-derivative velocity decay and pressure decay in (2). In particular, the stronger pointwise \(\nabla^2W=O(r^{-3})\) and \(\nabla q=O(r^{-3})\) assumptions used for the vector log-radius transport equation are not needed for this scalar energy conclusion.

## 5. Scope and next check

The pressure decay \(q=O(r^{-2})\) remains essential to the stated radial-flux bound and must be verified for the candidate DSS profile. The argument also assumes smoothness sufficient for the local energy identity and the radial integrations. It does not establish the profile's existence, a nontrivial log-periodic vector tail, or finite-time blow-up.

The accompanying exact-rational regression checks the three-dimensional drift coefficient and the scaling of the radial flux terms. It does not verify the PDE hypotheses.


## Period-normalization convention

This note uses period averages:
[
E_{\rm av}(R)=\frac1P\int_0^P\int_{B_R}|W|^2,
\qquad
G_{\rm av,\infty}=\frac1P\int_0^P\int_{\mathbb R^3}|\nabla W|^2,
\qquad
N(\rho)=\frac1P\int_0^P\int_{S^2}|Z|^2.
]
The main critical-tail energy identity uses the corresponding period-integrated
quantities (E_{\rm int}=P E_{\rm av}),
(G_{\rm int,\infty}=P G_{\rm av,\infty}), and
(S_{\rm int}=P N). Hence its unnormalized trace coefficient satisfies
(L_{\rm int}=P L_{\rm av}). The cutoff finite-part identity in this note,
[
E_{\rm av}(R)-R N(\log R)=4\nu G_{\rm av,\infty}+o(1),
]
is exactly the period-integrated identity divided by (P). No additional
factor of (P) is to be applied to (N) or (L_{\rm av}).
