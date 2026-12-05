# Erratum: outward dilation limit for the Riesz pressure trace

**Date:** 2026-12-05
**Status:** corrected summation direction, conditional on the previously established uniform increment estimate.

## 1. The exact point requiring correction

Keep the convention of the pressure-trace construction:
\[
\lambda=e^L>1,\qquad
|F(\lambda r,\theta)-F(r,\theta)|\le\frac{C}{r},
\quad r\ge R_0,
\tag{1}
\]
uniformly in \(\theta\). Here \(F(r,\theta)=r^2Q_0(r\theta)\) is the
renormalized degree-one pressure trace used in
RESONANT_R3_RIESZ_PRESSURE_TRACE_EXISTENCE.md.

The sequence \(r_n=\lambda^{-n}\rho\) does **not** tend to infinity
when \(\lambda>1\); it tends to zero. It therefore cannot be used with
the far-field increment estimate (1). The correct outward sequence is
\[
\boxed{r_n=\lambda^n\rho\longrightarrow\infty.}
\tag{2}
\]
This correction changes only the direction of the discrete iteration.
It does not re-prove the Riesz-kernel estimate (1).

## 2. Uniform Cauchy limit

Fix \(\rho\ge R_0\), and define
\[
F_n(\rho,\theta)=F(\lambda^n\rho,\theta).
\]
Applying (1) at \(r_n=\lambda^n\rho\),
\[
|F_{n+1}(\rho,\theta)-F_n(\rho,\theta)|
\le\frac{C}{\lambda^n\rho}.
\tag{3}
\]
For every \(N>n\),
\[
\begin{aligned}
|F_N-F_n|
&\le\frac{C}{\rho}\sum_{j=n}^{N-1}\lambda^{-j}\\
&\le\frac{C}{\rho\lambda^n}
       \frac{1}{1-\lambda^{-1}}\\
&=\frac{C\lambda}{\lambda-1}\frac{1}{r_n}.
\end{aligned}
\tag{4}
\]
The bound is uniform in \(\theta\), and tends to zero as \(n\to\infty\).
Thus \(F_n(\rho,\cdot)\) converges uniformly on \(S^2\). Define
\[
\Pi(\log\rho-s/2,\theta)
=\lim_{n\to\infty}F(\lambda^n\rho,\theta).
\tag{5}
\]
Uniformity of (1) on each compact fundamental annulus gives
continuity of the resulting trace in its phase and angular variables.
## 3. Periodicity and the \(O(r^{-1})\) trace error

Because \(\lambda=e^L\),
\[
\begin{aligned}
\Pi(\log(\lambda\rho)-s/2,\theta)
&=\lim_{n\to\infty}F(\lambda^n\lambda\rho,\theta)\\
&=\lim_{n\to\infty}F(\lambda^{n+1}\rho,\theta)\\
&=\Pi(\log\rho-s/2,\theta).
\end{aligned}
\]
Therefore the trace is \(L\)-periodic in the logarithmic radial phase.

For a given \(r\ge R_0\), choose \(n\ge0\) and
\(\rho\in[R_0,\lambda R_0)\) such that \(r=\lambda^n\rho\).
Taking \(N\to\infty\) in (4) gives
\[
\boxed{
|F(r,\theta)-\Pi(\log r-s/2,\theta)|
\le\frac{C\lambda}{\lambda-1}\frac1r.
}
\tag{6}
\]
The estimate is uniform in \(\theta\). This is the claimed
\(O(r^{-1})\) convergence rate.

The same construction works componentwise for vector-valued pressure
traces. It also shows exactly where the constant
\(\lambda/(\lambda-1)\) enters: it is the sum of the outward geometric
tail, not a sum along radii tending to zero.

## 4. Exact-arithmetic regression

For rational \(\lambda>1\) and rational \(\rho>0\), the companion
checker verifies:

- \(r_n=\lambda^n\rho\) is strictly increasing;
- the inverse sequence \(\lambda^{-n}\rho\) is decreasing;
- every finite partial tail is bounded by
  \[
  \frac{1}{\rho\lambda^n(1-\lambda^{-1})};
  \]
- this bound equals \(\lambda/((\lambda-1)r_n)\);
- shifting \(\rho\) to \(\lambda\rho\) shifts the sequence index by
  one, as required for logarithmic periodicity.

These checks are exact rational arithmetic. They validate the
geometric iteration, not the analytic increment estimate (1).

## 5. Scope

The corrected trace theorem remains conditional on the Riesz-kernel
decomposition and the uniform \(O(r^{-1})\) increment estimate in the
original construction. The correction removes the divergent/inward
iteration error; it does not by itself settle global pressure matching,
determine the resonant mean dipole, or prove Navier–Stokes blow-up.

The original inverse-radius sequence and its associated summation
should be treated as superseded by equations (2)–(6) here.
