# Critical five-dimensional strain gate for the axisymmetric swirl hierarchy

Date: 2026-12-06 UTC

Status: conditional finite-p a priori estimate for smooth axisymmetric Navier--Stokes solutions; not a blow-up theorem.

## 1. Setup

Let
\[
\xi=u^\theta/r,\qquad a=u^r/r,\qquad
V(x',z)=((u^r/r)x',u^z),\quad x'\in\mathbb R^4.
\]
The five-dimensional lift obeys
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5V=2a.
\tag{1}
\]
For smooth decaying solutions and finite p-norms, multiplication by
\(|\xi|^{p-2}\xi\), followed by integration by parts, gives
\[
\frac{d}{dt}\|\xi\|_p^p+
\frac{4\nu(p-1)}p\|\nabla_5(|\xi|^{p/2})\|_2^2
=-2(p-1)\int a|\xi|^p\,dX.
\tag{2}
\]

## 2. Critical Sobolev absorption

Write \(f=|\xi|^{p/2}\), and let \(C_5\) be a valid homogeneous Sobolev constant in dimension five:
\[
\|f\|_{10/3}\le C_5\|\nabla f\|_2.
\]
Hölder with the dual exponents \(5/2\) and \(5/3\) gives
\[
\begin{aligned}
-2(p-1)\int a|\xi|^p
&\le 2(p-1)\|a_-\|_{5/2}\|\xi\|_{5p/3}^p\\
&=2(p-1)\|a_-\|_{5/2}\|f\|_{10/3}^2\\
&\le2(p-1)C_5^2\|a_-\|_{5/2}\|\nabla f\|_2^2.
\end{aligned}
\]
Consequently, if on a time interval
\[
\boxed{\quad
\|a_-(t)\|_{L^{5/2}(\mathbb R^5)}
\le \frac{\nu}{pC_5^2}
\quad}
\tag{3}
\]
then (2) yields the dissipative estimate
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p+
\frac{2\nu(p-1)}p
\|\nabla_5(|\xi|^{p/2})\|_2^2\le0.
}
\tag{4}
\]
More generally, any strict margin in (3) gives the corresponding positive fraction of the original diffusion coefficient.

## 3. Why this is a critical, but incomplete, gate

Under the three-dimensional Navier--Stokes scaling
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\qquad a_\lambda=\lambda^2a(\lambda x,\lambda^2t),
\]
the five-dimensional lifted norm \(\|a\|_{L^{5/2}(dX)}\) is invariant. Thus (3) is scale-critical, not a subcritical smallness condition that improves automatically at small scales.

The threshold deteriorates like \(1/p\). A fixed nonzero bound on \(\|a_-\|_{5/2}\) therefore controls only a finite range of p; it cannot be sent to infinity without additional information. This is an important obstruction to claiming an \(L^\infty\) bound from the finite-p hierarchy.

Most importantly, the standard three-dimensional energy inequality does not directly control this five-dimensional weighted \(L^{5/2}\) norm of \(u^r/r\). Estimate (3) is a conditional gate, not a consequence of finite energy established here.

## 4. Exact proof obligations

1. Prove or disprove propagation of the critical negative-strain norm in (3) from the coupled meridional/swirl equations.
2. Check whether pressure and the axis boundary permit a scale-invariant estimate for this norm.
3. If only a time-integrated bound is available, derive the correct time-dependent Grönwall inequality rather than substituting a pointwise-in-time smallness assumption.
4. Test concentration sequences in the O(4)-invariant lift class; do not infer a PDE trajectory from a free test function.

## 5. Conclusion

The finite-p swirl hierarchy has an explicit critical Sobolev absorption mechanism. Its exact threshold is \(\nu/(pC_5^2)\) for the negative radial strain. This identifies a concrete critical norm that would suffice to control every fixed finite-p level, while also explaining why this route alone does not yield uniform-in-p control or a blow-up result.
