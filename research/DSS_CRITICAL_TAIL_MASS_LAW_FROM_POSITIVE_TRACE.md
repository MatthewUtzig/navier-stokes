# Critical tail mass law forced by a positive DSS shell trace

**Status:** conditional quantitative consequence of the positive trace \(N(\rho)\to L>0\). This is a critical-tail certificate, not a finite-energy construction.

Let
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),\qquad
N(\rho)=\frac1P\int_0^P\int_{S^2}|Z(s,\rho,\theta)|^2\,d\theta\,ds
=L+O(e^{-2\rho}),\quad L>0.
\]
Choose \(\rho_0\) large enough that \(N(\rho)\ge L/2\) for \(\rho\ge\rho_0\), and put \(R_0=e^{\rho_0}\).

## 1. Space-time \(L^2\) mass grows linearly

Since \(W=r^{-1}Z\) and \(dy=r^3\,d\rho\,d\theta\),
\[
\begin{aligned}
\int_0^P\int_{R_0<|y|<R}|W(s,y)|^2\,dy\,ds
&=\int_{\rho_0}^{\log R}e^\rho
  \left(\int_0^P\int_{S^2}|Z|^2\,d\theta\,ds\right)d\rho\\
&=P\int_{\rho_0}^{\log R}e^\rho N(\rho)\,d\rho\\
&=PL(R-R_0)+O(1).
\end{aligned}
\]
The remainder is bounded independently of \(R\): if
\(|N(\rho)-L|\le C e^{-2\rho}\), then
\[
\left|P\int_{\rho_0}^{\log R}e^\rho(N(\rho)-L)\,d\rho\right|
\le PC\int_{\rho_0}^{\log R}e^{-\rho}\,d\rho
=PC\left(\frac1{R_0}-\frac1R\right)
\le \frac{PC}{R_0}.
\]
In particular the period-averaged space-time profile is not in
\(L^2([0,P]\times\mathbb R^3)\). This conclusion is for the similarity-period average; it does not assert that every fixed-time slice separately fails to be in \(L^2(\mathbb R^3)\).

## 2. Space-time \(L^3\) mass grows at least logarithmically

On the finite measure space \([0,P]\times S^2\), Hölder gives
\[
\int_0^P\int_{S^2}|Z|^3\,d\theta\,ds
\ge
\frac{\left(\int_0^P\int_{S^2}|Z|^2\,d\theta\,ds\right)^{3/2}}
{\sqrt{4\pi P}}
=
\frac{P\,N(\rho)^{3/2}}{\sqrt{4\pi}}.
\]
For \(\rho\ge\rho_0\), \(N(\rho)\ge L/2\), hence
\[
\int_0^P\int_{S^2}|Z|^3\,d\theta\,ds
\ge
\frac{P L^{3/2}}{4\sqrt{2\pi}}
>
\frac{P L^{3/2}}{11},
\]
using \(\pi<22/7\). Since \(|W|^3dy=|Z|^3d\rho\,d\theta\),
\[
\boxed{
\int_0^P\int_{R_0<|y|<R}|W(s,y)|^3\,dy\,ds
\ge
\frac{P L^{3/2}}{11}\log\frac{R}{R_0}.
}
\]
Thus the global DSS profile has a logarithmically divergent critical \(L^3\) tail. This is consistent with a blow-up tangent; it does not imply that the original finite-energy solution has this global tail.

## 3. The extracted tangent has a sharper shell bound

For the nonzero tangent \(Z_\infty\) from the preceding compactness theorem,
\[
\frac1P\int_0^P\int_{S^2}|Z_\infty(s,\sigma,\theta)|^2\,d\theta\,ds=L
\]
for every \(\sigma\). The same Hölder estimate gives
\[
\int_0^P\int_{S^2}|Z_\infty(s,\sigma,\theta)|^3\,d\theta\,ds
\ge \frac{P L^{3/2}}{\sqrt{4\pi}}
> \frac{P L^{3/2}}4.
\]
Consequently its \(L^3\) mass over a log-annular interval of length \(A\) is at least \(A P L^{3/2}/4\).

## 4. Interpretation

The positive trace forces a genuinely critical \(r^{-1}\) tail in the DSS profile: quadratic mass is linear in radius, while critical cubic mass is logarithmic in radius. The zero-trace exclusion therefore does not produce a finite-energy global profile; it forces the only remaining nonzero branch into the critical, non-\(L^3\) tail class.

This is a compatibility result for a blow-up tangent/profile. It does not by itself construct such a profile or transfer it to smooth finite-energy initial data.
