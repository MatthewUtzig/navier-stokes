# Weak radial energy-flux closure for relative-periodic Navier–Stokes profiles

**Date:** 2026-12-05

**Status:** Conditional theorem from the local energy identity; not a profile-existence or blow-up theorem.

## 1. Profile equation and assumptions

Let \(W,q\) solve the unforced three-dimensional backward self-similar profile equation
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\tag{1}
\]
Assume relative periodicity
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad P>0.
\tag{2}
\]
Uniformly over one similarity period, assume
\[
W=O(r^{-1}),\qquad \nabla W=O(r^{-2}),\qquad r=|y|\to\infty.
\tag{3}
\]

Fix the usual whole-space pressure gauge by taking \(q\) to be the canonical \(L^2\) pressure representative. The Riesz pressure-tail theorem in PRESSURE_RIESZ_TAIL_BOUND.md (merged PR #158) then gives
\[
q=O(r^{-2}).
\tag{4}
\]
The harmonic-mode qualification is essential: a nonconstant harmonic pressure addition is not covered. Under the canonical \(L^2\) normalization, (4) follows from (3) without a pointwise bound on \(\nabla^2W\) or \(\nabla q\).

For the target class of a smooth finite-energy physical solution, this pressure normalization is natural. At each \(t<T\), a classical solution has \(u(t)\in H^1(\mathbb R^3)\cap L^2(\mathbb R^3)\). Sobolev and interpolation give
\[
\|u(t)\|_4\leq \|u(t)\|_2^{1/4}\|u(t)\|_6^{3/4}<\infty,
\]
so \(u\otimes u\in L^2\) and the physical pressure \(p=R_iR_j(u_i u_j)\) is in \(L^2\). Under the similarity change \(q(s,y)=\tau p(t,\sqrt{\tau}\,y)\), \(\tau=T-t\),
\[
\|q(s)\|_{L^2_y}^2=\tau^{1/2}\|p(t)\|_{L^2_x}^2<\infty.
\]
Thus the \(L^2\) pressure representative excludes nonconstant entire harmonic additions for any such smooth finite-energy candidate, after fixing the spatially constant pressure gauge. This observation does not establish the critical velocity tail (3).

## 2. Local energy identity

Dot (1) with \(W\). Incompressibility gives
\[
W\cdot(W\cdot\nabla W)=\nabla\cdot\left(\frac12|W|^2W\right),
\qquad
W\cdot\nabla q=\nabla\cdot(qW),
\]
and
\[
-\nu W\cdot\Delta W
=-\nu\nabla\cdot((\nabla W)^TW)+\nu|\nabla W|^2.
\]
In dimension three,
\[
\frac12(y\cdot\nabla W)\cdot W+\frac12|W|^2
=\nabla\cdot\left(\frac14y|W|^2\right)-\frac14|W|^2.
\]
Therefore
\[
\partial_s\frac{|W|^2}{2}
+\nabla\cdot\left(
\frac12|W|^2W+qW-\nu(\nabla W)^TW+\frac14y|W|^2
\right)
+\nu|\nabla W|^2-\frac14|W|^2=0.
\tag{5}
\]
The coefficient \(-1/4\) is specific to dimension three.

## 3. Exact radial shell mass equation

Write \(r=|y|\), \(\theta=y/r\), \(\tau=\log r\), and define
\[
M(s,\tau)=r^2\int_{\mathbb S^2}|W(s,r\theta)|^2\,d\theta.
\tag{6}
\]
Define the non-drift radial flux
\[
K(s,r)=r^2\int_{\mathbb S^2}
\left[
\frac12|W|^2(W\cdot\theta)
+q(W\cdot\theta)
-\nu W\cdot\partial_rW
\right]d\theta.
\tag{7}
\]
The angular divergence integrates to zero on each sphere. The radial drift flux is \(rM/4\), so the sphere-integrated identity is
\[
\partial_s\left(\frac12\int_{\mathbb S^2}|W|^2\,d\theta\right)
+\frac1{r^2}\partial_r\left(K+\frac14rM\right)
+\nu\int_{\mathbb S^2}|\nabla W|^2\,d\theta
-\frac14\int_{\mathbb S^2}|W|^2\,d\theta=0.
\]
Multiplying by \(2r^2\) gives
\[
\partial_sM+2\partial_rK+\frac12\partial_r(rM)
+2\nu r^2\int_{\mathbb S^2}|\nabla W|^2\,d\theta-\frac12M=0.
\]
Since
\[
\frac12\partial_r(rM)=\frac12M+\frac12\partial_\tau M,
\]
the resulting \(M/2\) cancels the explicit \(-M/2\) term. Thus the exact shell equation is
\[
\boxed{
\partial_sM+\frac12\partial_\tau M
=-2\partial_rK
-2\nu r^2\int_{\mathbb S^2}|\nabla W|^2\,d\theta.
}
\tag{8}
\]
The bounds (3)–(4) imply
\[
K(s,r)=O(r^{-1}),\qquad
r^2\int_{\mathbb S^2}|\nabla W|^2\,d\theta=O(r^{-2}).
\tag{9}
\]
No second derivatives or pressure gradients occur in these estimates.

## 4. Period-averaged angular mass converges

Relative periodicity and orthogonality of \(Q\) imply
\[
M(s+P,\tau)=M(s,\tau).
\]
Define
\[
N(\tau)=\frac1P\int_{s_0}^{s_0+P}M(s,\tau)\,ds,\qquad
\overline K(\tau)=\frac1P\int_{s_0}^{s_0+P}K(s,e^\tau)\,ds.
\tag{10}
\]
Averaging (8) in \(s\) gives
\[
N'(\tau)
=-4e^{-\tau}\overline K'(\tau)+O(e^{-2\tau}),
\qquad \overline K(\tau)=O(e^{-\tau}).
\tag{11}
\]
For \(0\leq h\leq1\), integration by parts yields
\[
\begin{aligned}
\int_\tau^{\tau+h}e^{-\sigma}\overline K'(\sigma)\,d\sigma
={}&e^{-(\tau+h)}\overline K(\tau+h)
-e^{-\tau}\overline K(\tau)\\
&+\int_\tau^{\tau+h}e^{-\sigma}\overline K(\sigma)\,d\sigma
=O(e^{-2\tau}).
\end{aligned}
\]
Consequently,
\[
|N(\tau+h)-N(\tau)|\leq Ce^{-2\tau}
\qquad(0\leq h\leq1).
\]
Summing over unit intervals proves that a finite constant \(M_\infty\) exists such that
\[
\boxed{N(\tau)=M_\infty+O(e^{-2\tau}).}
\tag{12}
\]
Equivalently,
\[
\frac1P\int_{s_0}^{s_0+P}
\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds
=M_\infty+O(r^{-2}).
\tag{13}
\]
This is a period-averaged angular-mass limit; it does not assert a pointwise-in-\(s\) angular tail coefficient.

## 5. Cutoff-independent renormalized energy

Let \(\chi\in C_c^\infty([0,\infty))\) satisfy \(\chi=1\) on \([0,1]\) and \(\chi=0\) on \([2,\infty)\), and set \(\chi_R(y)=\chi(|y|/R)\). Define
\[
E_R(s)=\int\chi_R^2|W|^2\,dy,\qquad
D_R(s)=\int|W|^2y\cdot\nabla(\chi_R^2)\,dy,
\]
\[
\Phi_\chi(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho).
\tag{14}
\]
Spherical coordinates give
\[
\overline{E_R+D_R}
=\int_0^\infty N(\log r)\Phi_\chi(r/R)\,dr.
\tag{15}
\]
Moreover,
\[
\int_0^\infty\Phi_\chi(\rho)\,d\rho
=[\rho\chi(\rho)^2]_{0}^{\infty}=0.
\tag{16}
\]
By (12), \(N(\log r)-M_\infty=O(r^{-2})\) at infinity. Near zero, smoothness of \(W\) gives \(N(\log r)=O(r^2)\), so \(N(\log r)-M_\infty\) is integrable on \((0,\infty)\). Since \(\Phi_\chi(r/R)\) is uniformly bounded and tends to \(1\) for each fixed \(r\), dominated convergence and (16) imply
\[
\lim_{R\to\infty}\overline{E_R+D_R}
=\int_0^\infty\big(N(\log r)-M_\infty\big)\,dr.
\tag{17}
\]

The same limit is identified directly from (5). Set
\[
G=\frac12|W|^2W+qW-\nu(\nabla W)^TW.
\]
Multiply (5) by \(\chi_R^2\), integrate over space, and average over one similarity period. The average of the time derivative vanishes because \(Q\) is orthogonal and \(\chi_R\) is radial. Integration by parts gives
\[
\overline{E_R+D_R}
=4\nu\,\overline{\int\chi_R^2|\nabla W|^2\,dy}
-4\,\overline{\int G\cdot\nabla(\chi_R^2)\,dy}.
\tag{18}
\]
On the annulus \(R\leq |y|\leq2R\), (3)–(4) imply \(G=O(R^{-3})\) and \(\nabla(\chi_R^2)=O(R^{-1})\). The annulus has volume \(O(R^3)\), so the last term in (18) is \(O(R^{-1})\). Also \(\nabla W\in L^2\) by (3) and smoothness near the origin, so dominated convergence applies to the dissipation term. Therefore
\[
\boxed{
\lim_{R\to\infty}\overline{E_R+D_R}
=4\nu\,\overline{\|\nabla W\|_2^2}.
}
\tag{19}
\]
Combining (17) and (19) gives a cutoff-independent renormalized-energy identity using only the first-derivative velocity tail and the canonical pressure tail.

## 6. Phase-averaged core-energy asymptotic

For fixed \(\rho>0\) and \(\tau\downarrow0\), define the profile-phase-averaged kinetic energy in a physical ball of radius \(\rho\) by
\[
\mathcal E_{\rm ph}(\rho,\tau)
=\frac{\sqrt{\tau}}{P}
\int_{s_0}^{s_0+P}\int_{|y|<\rho/\sqrt{\tau}}|W(s,y)|^2\,dy\,ds.
\tag{20}
\]
This is a phase average over one relative-periodic profile cycle at fixed \(\tau\); it is not asserted to be the instantaneous energy of a particular phase.

By spherical coordinates and (10),
\[
\mathcal E_{\rm ph}(\rho,\tau)
=\sqrt{\tau}\int_0^{\rho/\sqrt{\tau}}N(\log r)\,dr.
\]
Let
\[
C_*=\int_0^\infty\big(N(\log r)-M_\infty\big)\,dr
=4\nu\,\overline{\|\nabla W\|_2^2},
\]
where the equality follows from (17)–(19). Since \(N(\log r)-M_\infty=O(r^{-2})\),
\[
\left|\int_{\rho/\sqrt{\tau}}^\infty
\big(N(\log r)-M_\infty\big)\,dr\right|
\leq C\frac{\sqrt{\tau}}{\rho}.
\]
Therefore
\[
\boxed{
\mathcal E_{\rm ph}(\rho,\tau)
=M_\infty\rho
+4\nu\sqrt{\tau}\,\overline{\|\nabla W\|_2^2}
+O\!\left(\frac{\tau}{\rho}\right).
}
\tag{21}
\]
The leading linear-in-\(\rho\) term is consistent with the physical \(1/|x|\) velocity tail associated with the critical profile decay. The next coefficient is nonnegative and is strictly positive for a nonzero profile with nonzero spatial gradient. This is a conditional phase-averaged energy asymptotic, not a claim of a nonzero energy defect or a blow-up proof.

## 7. Scope and next obstruction

The canonical pressure-tail estimate in PRESSURE_RIESZ_TAIL_BOUND.md discharges the separate \(q=O(r^{-2})\) hypothesis under the \(L^2\) pressure normalization. The remaining major hypothesis is the critical velocity tail \(W=O(r^{-1})\), \(\nabla W=O(r^{-2})\), together with existence and relative periodicity of the profile.

This argument proves neither those profile bounds nor profile existence, nonlinear stability, or finite-time blow-up. It is a scalar averaged energy-flux closure, not a vector log-radius transport theorem.

## 9. Reproducibility

Run python3 -B research/check_radial_energy_flux_closure.py. The checker validates the exact dimension-dependent drift coefficient, radial flux exponents, dissipation exponent, and cutoff boundary cancellation. It does not verify the PDE hypotheses or replace the analytic proof above.
