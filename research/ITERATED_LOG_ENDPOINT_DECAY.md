# Iterated-log refinement of the critical profile-decay endpoint

**Date:** 2026-12-05
**Status:** conditional extension of the absolute-convergence cutoff argument. This is not a profile construction or a blow-up theorem.

## 1. Endpoint class

For the period-averaged enstrophy identity in dimension \(d\ge2\), the critical power is
\[
\alpha=\frac{d-2}{2}.
\]
At this power, the enstrophy radial tail is logarithmic. The preceding logarithmic audit allowed
\[
|\nabla^j W(y)|\le C |y|^{-\alpha-j}(\log |y|)^{-\beta},
\qquad j=0,1,2.
\]
A further endpoint is obtained by adding an iterated logarithm:
\[
|\nabla^j W(y)|\le C |y|^{-\alpha-j}
(\log |y|)^{-1/2}(\log\log |y|)^{-\gamma},
\qquad j=0,1,2,\quad |y|\ge e^2,
\]
where \(\gamma>1/2\). Assume a compatible pressure-gradient estimate
\[
|\nabla q(y)|\le C |y|^{-2\alpha-1}
(\log |y|)^{-1}(\log\log |y|)^{-2\gamma},
\]
together with the same smoothness, similarity-periodicity, pressure normalization, and uniform-in-time bounds required by the polynomial-tail cutoff identity.

## 2. Enstrophy tail

At the critical power,
\[
\int_{|y|\ge R}|\nabla W|^2\,dy
\lesssim
\int_R^\infty \frac{dr}{r\log r\,(\log\log r)^{2\gamma}}.
\]
With \(z=\log\log r\), this equals
\[
\int_{\log\log R}^\infty z^{-2\gamma}\,dz
=\frac{(\log\log R)^{1-2\gamma}}{2\gamma-1},
\]
which is finite exactly when \(\gamma>1/2\). At \(\gamma=1/2\) it diverges like \(\log\log\log R\).

## 3. Cutoff errors

The leading annular errors in the time, dilation, amplitude, and dilation-divergence terms have the critical power \(R^0\), and therefore are bounded by
\[
O\!\left((\log R)^{-1}(\log\log R)^{-2\gamma}\right)\to0.
\]
The nonlinear and pressure annular terms retain the additional spatial factor
\[
R^{-d/2}(\log R)^{-3/2}(\log\log R)^{-3\gamma},
\]
up to constants, and also vanish. The viscous bulk term is controlled by the finite enstrophy tail. Under the stated uniform-in-s hypotheses, the same uniform-tail argument used in the logarithmic cutoff audit gives convergence of the cutoff enstrophy and its differentiated identity, hence the pointwise identity and \(C^1\)-in-time enstrophy conclusion.

More generally, for a two-log profile with factors \((\log r)^{-\beta}(\log\log r)^{-\gamma}\), the enstrophy integral converges iff
\[
\beta>\tfrac12,\qquad\text{or}\qquad
\beta=\tfrac12\ \text{and}\ \gamma>\tfrac12.
\]
If \(\beta<1/2\), no finite iterated-log exponent \(\gamma\) repairs the divergence. If \(\beta=1/2,\gamma=1/2\), the divergence is logarithmic in \(\log\log\log R\).

## 4. Three-dimensional consequence and limitations

In \(d=3\), \(\alpha=1/2\). Thus the class
\[
|\nabla^j W(y)|\lesssim |y|^{-1/2-j}
(\log |y|)^{-1/2}(\log\log |y|)^{-\gamma},
\qquad \gamma>\tfrac12,
\]
is admitted by this particular absolute-convergence/cutoff proof.

This strictly enlarges the previously recorded \(\beta>1/2\) logarithmic class at its boundary. It remains a sufficient condition for this proof method, not a necessary condition for every renormalized formulation. It neither constructs a profile nor implies blow-up. In particular, it must not be presented as evidence that the Alpöge–Buckmaster profile has this slower tail; its actual hypotheses must be checked independently.

## 5. Reproducibility

Run python3 research/check_iterated_log_endpoint.py. The companion checks the exact-rational threshold logic and the dimension-dependent cutoff powers. It does not verify the analytic estimates or their uniformity hypotheses.
