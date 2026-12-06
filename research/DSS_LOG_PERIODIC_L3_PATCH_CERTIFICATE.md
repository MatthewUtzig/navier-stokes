# Certified log-periodic critical-tail patch implies strong-L3 divergence

**Status:** conditional lemma with a finite certificate interface. This does not establish that the Alpöge–Buckmaster profile has the required tail.

## Hypotheses

Fix a similarity phase \(s\). For \(r\ge R_0\), write
\[
W(s,r\theta)=r^{-1}P(\xi,\theta)+E(s,r,\theta),
\qquad \xi=\log r-s/2 \pmod\lambda,
\]
where \(P:\mathbb T_\lambda\times S^2\to\mathbb R^3\) is \(C^1\), \(\lambda\)-periodic in its first variable, and
\[
\|DP\|_{\mathrm{op}}\le M.
\]
Suppose an interval certificate supplies \((\xi_0,\theta_0)\), \(a_0>0\), \(0<\delta<\lambda/2\), and \(0<\sigma\le1\) such that
\[
|P(\xi_0,\theta_0)|\ge a_0,\qquad
M\sqrt{\delta^2+\sigma^2}\le a_0/2,
\]
and the uniform remainder certificate
\[
r|E(s,r,\theta)|\le a_0/4\quad(r\ge R_0,\ \theta\in S^2).
\]
For \(M=0\), the derivative condition is automatic.

## Pointwise patch lower bound

On the product patch
\[
d_{\mathbb T_\lambda}(\xi,\xi_0)\le\delta,\qquad
d_{S^2}(\theta,\theta_0)\le\sigma,
\]
the product-metric distance is at most \(\sqrt{\delta^2+\sigma^2}\). The mean-value inequality therefore gives
\[
|P(\xi,\theta)|\ge a_0-M\sqrt{\delta^2+\sigma^2}\ge a_0/2.
\]
The remainder bound and reverse triangle inequality imply
\[
|W(s,r\theta)|\ge \frac{a_0}{4r}
\]
whenever \(\xi\) lies in the certified phase interval and \(\theta\) lies in the certified spherical cap.

## Disjoint logarithmic shells and explicit lower bound

Let \(L=\log(R/R_0)\). The interval of log-radii corresponding to \(R_0\le r\le R\) has length \(L\). The phase windows
\[
[\xi_0+k\lambda-\delta,\ \xi_0+k\lambda+\delta]
\]
are disjoint because \(2\delta<\lambda\). At least
\[
N(R)=\max\left(0,\left\lfloor\frac{L-2\delta}{\lambda}\right\rfloor\right)
\]
complete windows fit in any log-radius interval of length \(L\). On each window,
\[
\int r^{-3}\,r^2\,dr=\int\frac{dr}{r}=2\delta.
\]
The spherical cap has area \(2\pi(1-\cos\sigma)\). For \(0<\sigma\le1\), Taylor's alternating-series bound gives
\[
2\pi(1-\cos\sigma)\ge
2\pi\left(\frac{\sigma^2}{2}-\frac{\sigma^4}{24}\right)
=\pi\sigma^2\left(1-\frac{\sigma^2}{12}\right).
\]
Consequently,
\[
\boxed{
\int_{R_0\le |y|\le R}|W(s,y)|^3\,dy
\ge
N(R)\,
\frac{\pi a_0^3\delta\sigma^2}{32}
\left(1-\frac{\sigma^2}{12}\right).
}
\]
The coefficient is strictly positive, and \(N(R)\to\infty\). Thus \(W(s,\cdot)\notin L^3(\mathbb R^3)\).

## Certificate payload

A finite checker needs only:
- rational \(\lambda,\delta,\sigma,a_0,M,R_0\);
- a certified lower enclosure for \(|P(\xi_0,\theta_0)|\);
- a certified global derivative upper bound \(M\);
- a certified uniform remainder bound \(r|E|\le a_0/4\);
- a verified angular metric convention and phase period.

The rational lower bound for cap area avoids evaluating cosine in the proof checker. The radial count is integer arithmetic. The interval computation that certifies the profile value, derivative bound, and remainder remains a separate trusted numerical obligation.

## Scope and connection to the physical endpoint

This proves non-membership in strong \(L^3\) for the fixed profile phase under the stated certificates. It does not by itself establish the full solution's \(L^\infty_tL^3_x\) divergence. That transfer additionally needs the DSS orbit/physical rescaling map, a quantitative transfer-error bound, and phase persistence (for example, weak lower semicontinuity on a positive-width similarity-time interval). Those hypotheses are stated separately in LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md.

No upper decay estimate alone proves this result: the crucial input is the certified nonzero leading coefficient and the uniform remainder smallness.
