# Quantitative Mellin resolvent bounds for nonresonant DSS pressure modes

**Date:** 2026-12-05

**Status:** exact uniform \(L^2\)-to-spectral-\(H^2\) estimate for pressure harmonics \(\ell\ge2\); the degree-one core dipole remains separately normalized.

## 1. Nonresonant pressure multiplier

For a periodic source \(f_{\ell m}(\xi)\) in the \(r^{-4}\) pressure equation,
\[
P_{\ell m}''-3P_{\ell m}'
+\left(2-\ell(\ell+1)\right)P_{\ell m}=f_{\ell m},
\]
the unique periodic solution for \(\ell\ge2\) has Fourier multiplier
\[
\widehat P_{\ell m}(k)
=-\frac{\widehat f_{\ell m}(k)}
 {(\ell-1+ik)(\ell+2-ik)}.
\tag{1}
\]
Set
\[
a_\ell=\ell-1,\qquad b_\ell=\ell+2,\qquad
\lambda_\ell=\ell(\ell+1)=a_\ell b_\ell+2.
\]
The denominator modulus is
\[
D_\ell(k)=
\sqrt{(a_\ell^2+k^2)(b_\ell^2+k^2)}.
\]
The elementary identity
\[
(a_\ell^2+k^2)(b_\ell^2+k^2)
-(a_\ell b_\ell+k^2)^2
=k^2(a_\ell-b_\ell)^2\ge0
\tag{2}
\]
implies
\[
D_\ell(k)\ge a_\ell b_\ell+k^2.
\tag{3}
\]
Since \(a_\ell b_\ell=\ell(\ell+1)-2\ge4\), all following estimates are uniform over every \(\ell\ge2\) and every real Floquet frequency.
## 2. Sharp componentwise estimates

From (1)–(3) and Parseval,
\[
\boxed{\|P_{\ge2}\|_{L^2}
\le\frac14\|f_{\ge2}\|_{L^2}.}
\tag{4}
\]
The logarithmic derivative multiplier satisfies
\[
\sup_{k\in\mathbb R}
\frac{|k|}{D_\ell(k)}
=\frac1{a_\ell+b_\ell}
=\frac1{2\ell+1}\le\frac15,
\]
so
\[
\boxed{\|\partial_\xi P_{\ge2}\|_{L^2}
\le\frac15\|f_{\ge2}\|_{L^2}.}
\tag{5}
\]
Also,
\[
\frac{k^2}{D_\ell(k)}\le1,
\qquad
\frac{\lambda_\ell}{D_\ell(k)}
\le\frac{\lambda_\ell}{\lambda_\ell-2}
\le\frac32,
\]
which gives
\[
\boxed{
\|\partial_\xi^2P_{\ge2}\|_{L^2}\le\|f_{\ge2}\|_{L^2},
\qquad
\|\Delta_{S^2}P_{\ge2}\|_{L^2}
\le\frac32\|f_{\ge2}\|_{L^2}.
}
\tag{6}
\]
Finally,
\[
\frac{\sqrt{\lambda_\ell}}{D_\ell(k)}
\le\frac{\sqrt{\lambda_\ell}}{\lambda_\ell-2}
\le\frac{\sqrt6}{4},
\]
so
\[
\|\nabla_{S^2}P_{\ge2}\|_{L^2}
\le\frac{\sqrt6}{4}\|f_{\ge2}\|_{L^2}.
\tag{7}
\]
## 3. Uniform spectral \(H^2\) estimate

Define the cylinder spectral norm
\[
\|P\|_{\mathcal H^2_{\rm cyl}}^2
=\sum_{\ell\ge2,m,k}
(1+k^2+\lambda_\ell)^2
|\widehat P_{\ell m}(k)|^2.
\]
Using \(\lambda_\ell=a_\ell b_\ell+2\), (3) gives
\[
\frac{1+k^2+\lambda_\ell}{D_\ell(k)}
\le
\frac{a_\ell b_\ell+k^2+3}
     {a_\ell b_\ell+k^2}
\le 1+\frac34=\frac74.
\]
Therefore
\[
\boxed{
\|P_{\ge2}\|_{\mathcal H^2_{\rm cyl}}
\le\frac74\|f_{\ge2}\|_{L^2}.
}
\tag{8}
\]
The constant \(7/4\) is attained by the \(\ell=2,k=0\) multiplier in this spectral norm, so it is sharp for the stated norm.

## 4. Degree-one exception

For \(\ell=1\), the source multiplier has a zero-frequency pole. In the nonlinear flux setting \(f_{1,k}=-c\,\partial_\xi H_k\), the derivative cancels that pole and the nonzero-mode pressure response is
\[
\widehat p_{1,k}(k)=\frac{c}{3-ik}\widehat H_k(k),
\qquad c=\frac{3}{4\pi}.
\]
This is bounded from \(L^2\) to cylinder \(H^1\), but the zero mode still contains the globally matched core dipole \(-\mathfrak m_k/3\). It must not be included in the nonresonant estimate (8).

The separation is useful: all \(\ell\ge2\) pressure modes have a uniform two-derivative resolvent bound; only the degree-one zero mode needs global core matching.
## 5. Consequence for validated profile analysis

The estimates give explicit a priori bounds for a computer-assisted profile verification:
- high angular pressure modes can be enclosed with a uniform \(7/4\) spectral \(H^2\) resolvent constant;
- logarithmic and angular derivatives have the separate constants in (5)–(7);
- the degree-one dipole is isolated and checked using the renormalized moment;
- no high-mode pressure constant may be treated as an unconstrained free parameter.

These estimates are exact consequences of the Mellin multiplier. They do not use a numerical approximation and do not establish existence of a Navier–Stokes profile.

**Scope:** a quantitative pressure resolvent lemma, not a blow-up proof.
