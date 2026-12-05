# Rational finite-patch certificate for a critical DSS tail

**Status:** conditional lemma; exact rational arithmetic checks only the finite certificate inputs. It does not establish that a Navier–Stokes profile with these inputs exists.

Assume
\[
W(s,r\theta)=r^{-1}P(\xi,\theta)+E(s,r,\theta),\qquad
\xi=\log r-s/2,
\]
where \(P:\mathbb T_\lambda\times S^2\to\mathbb R^3\) is continuously differentiable and periodic in \(\xi\) with period \(\lambda>0\). Suppose, uniformly for \(s\in[0,S]\), \(r\ge R_0\), and \(\theta\in S^2\),
\[
r|E(s,r,\theta)|\le a_0/4.
\tag{1}
\]
A finite certificate supplies a point \((\xi_0,\theta_0)\), a lower bound \(|P(\xi_0,\theta_0)|\ge a_0>0\), and a global product-metric Lipschitz bound \(\|DP\|\le M\). Choose rational \(\delta,\sigma\) such that
\[
0<2\delta<\lambda,\quad 0<\sigma\le1,\quad
M^2(\delta^2+\sigma^2)\le a_0^2/4.
\tag{2}
\]
The last condition is automatic if \(M=0\).

For circular distance at most \(\delta\) from \(\xi_0\) and spherical geodesic distance at most \(\sigma\) from \(\theta_0\), the product distance is at most \(\sqrt{\delta^2+\sigma^2}\). Thus (2) and the Lipschitz bound give \(|P|\ge a_0/2\). Combining with (1),
\[
|W(s,r\theta)|\ge \frac{a_0}{4r}
\]
on that product patch whenever \(r\ge R_0\).

For each sufficiently large integer \(k\), the corresponding radial shell is
\[
e^{s/2+\xi_0-\delta+k\lambda}
<r<
e^{s/2+\xi_0+\delta+k\lambda}.
\]
These shells are disjoint because \(2\delta<\lambda\), and each has logarithmic radial width \(2\delta\). The spherical cap has area \(2\pi(1-\cos\sigma)\). Since \(0<\sigma\le1\), the alternating Taylor bound gives
\[
1-\cos\sigma\ge \sigma^2/2-\sigma^4/24.
\]
Using the rational lower bound \(\pi>333/106\), each shell contributes at least
\[
\boxed{
\int_{\text{shell}}|W(s,y)|^3\,dy
\ge
\frac{333}{3392}\,
a_0^3\delta\sigma^2
\left(1-\frac{\sigma^2}{12}\right)>0.
}
\tag{3}
\]
The right-hand side is independent of \(k\) and \(s\). Summing over infinitely many shells proves \(W(s,\cdot)\notin L^3(\mathbb R^3)\) for every \(s\in[0,S]\).

This is a finite, rationally checkable *sufficient certificate* for the conditional tail hypothesis. It does not verify (1), the global derivative bound, the nonzero point value, or existence/tracking of a profile. For a localized inner profile, an additional physical annulus-tracking argument is indispensable.
