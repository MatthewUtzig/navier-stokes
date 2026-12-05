# A necessary amplitude threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** conditional analytic consequence of the periodic profile enstrophy identity and the 3D Gagliardo–Nirenberg inequality  
**Scope:** smooth, unforced 3D Navier–Stokes profile on R^3; not a blow-up construction.

## 1. Hypotheses and notation

Let W(s,y) solve the backward self-similar profile equation

\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W+
\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]

Assume W is smooth, periodic in s, and decays sufficiently rapidly in y for all integrations by parts below. Define

\[
X(s)=\|\nabla W(s)\|_{L^2(\mathbb R^3)},\qquad
Y(s)=\|\Delta W(s)\|_{L^2(\mathbb R^3)}.
\]

The already-derived exact enstrophy identity is

\[
\tfrac12\frac{d}{ds}X(s)^2+\nu Y(s)^2+
N(W(s))+\tfrac14X(s)^2=0,
\]

where

\[
N(W)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]

## 2. Sharp pointwise bound for a divergence-free gradient

At a fixed point set \(A=\nabla W\), with \(A_{ij}=\partial_j W_i\).
Incompressibility gives \(\operatorname{tr}A=0\), and the cubic integrand is

\[
\partial_jW_k\,\partial_kW_i\,\partial_jW_i
=\sum_{i,j}A_{ij}(A^2)_{ij}
=\operatorname{tr}(A^T A^2).
\]

Write \(A=S+K\), where \(S=(A+A^T)/2\) is symmetric and trace-free,
and \(K=(A-A^T)/2\) is skew-symmetric. In three dimensions there is a
vector \(k\in\mathbb R^3\) with \(Kx=k\times x\), so
\(K^2=kk^T-|k|^2I\) and \(\|K\|_F^2=2|k|^2\). Expanding the trace,
using cyclicity and the fact that the trace of a symmetric matrix times a
skew-symmetric matrix is zero, gives

\[
\operatorname{tr}(A^TA^2)
=\operatorname{tr}(S^3)-\operatorname{tr}(SK^2)
=\operatorname{tr}(S^3)-k^TSk.
\]

For a trace-free symmetric \(3\times3\) matrix, its eigenvalues sum to
zero. At a constrained extremum of \(\sum_i\lambda_i^3\) with fixed
\(\sum_i\lambda_i^2\), the Lagrange multiplier equations make every
\(\lambda_i\) a root of the same quadratic, so at most two distinct
eigenvalues occur. Hence two eigenvalues coincide, and the trace-free
triple is proportional to \((2,-1,-1)\). This yields

\[
|\operatorname{tr}(S^3)|\leq \frac{1}{\sqrt6}\|S\|_F^3.
\]

Also, if \(\lambda\) is any eigenvalue of \(S\), the other two sum to
\(-\lambda\), hence their squared sum is at least \(\lambda^2/2\).
Therefore
\(\|S\|_{op}\leq\sqrt{2/3}\|S\|_F\). Combining these inequalities,

\[
\begin{aligned}
|\operatorname{tr}(A^TA^2)|
&\leq \frac{1}{\sqrt6}\|S\|_F^3
  +\sqrt{\frac23}\|S\|_F|k|^2\\
&=\frac{\|S\|_F}{\sqrt6}
  \bigl(\|S\|_F^2+2|k|^2\bigr)
=\frac{\|S\|_F}{\sqrt6}\|A\|_F^2\\
&\leq \frac{1}{\sqrt6}\|A\|_F^3.
\end{aligned}
\]

The algebraic constant is sharp: equality is attained for
\(A=\operatorname{diag}(2a,-a,-a)\), \(a\ne0\). Consequently,

\[
|N(W)|\leq \frac{1}{\sqrt6}\|\nabla W\|_3^3.
\]

## 3. Gagliardo–Nirenberg estimate

The 3D Gagliardo–Nirenberg inequality gives a constant \(C_{GN}\),
independent of W and s, such that

\[
\|\nabla W\|_3
\leq C_{GN}\|\nabla W\|_2^{1/2}
\|\nabla^2 W\|_2^{1/2}.
\]

For rapidly decaying fields, the Fourier identity
\(\|\nabla^2 W\|_2=\|\Delta W\|_2\) holds (with the full Hessian
norm). Thus

\[
|N(W(s))|\leq C_{\mathrm{eff}}X(s)^{3/2}Y(s)^{3/2},
\qquad C_{\mathrm{eff}}=\frac{C_{GN}^3}{\sqrt6}.
\]

The factor \(1/\sqrt6\) is an exact sharp pointwise matrix factor. The
global profile threshold below is not claimed optimal, since equality in
the pointwise matrix inequality and in the Gagliardo–Nirenberg inequality
need not be simultaneously attainable by a decaying profile.

## 4. Evaluate at the maximum of enstrophy over one period

Since X(s)^2 is smooth and periodic, it attains a maximum at some s_*. At this point its derivative vanishes. If W is nontrivial, X_*=X(s_*)>0; the identity also forces Y_*=Y(s_*)>0. Consequently,

\[
\nu Y_*^2+\tfrac14X_*^2
=-N(W(s_*))
\leq C_{\mathrm{eff}} X_*^{3/2}Y_*^{3/2}.
\]

Put r=Y_*/X_*>0 and divide by X_*^2:

\[
\nu r^2+\tfrac14\leq C_{\mathrm{eff}} X_* r^{3/2}.
\]

Therefore

\[
X_*\geq \frac1{C_{\mathrm{eff}}}
\left(\nu r^{1/2}+\tfrac14r^{-3/2}\right).
\]

The expression in parentheses has its unique minimum at
\(r^2=3/(4\nu)\), as follows by differentiating with respect to r. Substitution yields

\[
\boxed{
\max_s\|\nabla W(s)\|_2
\geq
\frac{\sqrt6\,\nu^{3/4}}{C_{GN}^3}
\left[
\left(\frac34\right)^{1/4}
+\frac{1}{\sqrt2\,3^{3/4}}
\right].
}
\]

This is a necessary lower bound on the peak profile enstrophy amplitude, conditional on the stated profile hypotheses and the chosen Gagliardo–Nirenberg constant. Relative to the coarse pointwise estimate with matrix factor 1, the exact trace-free matrix inequality improves this lower bound by a factor of \(\sqrt6\).

## 5. Interpretation and limitations

- The identity rules out a nonzero periodic profile whose maximum \(\|\nabla W\|_2\) lies below this threshold.
- It does **not** rule out large profiles, prove that any profile exists, or establish that a profile generates a solution from smooth finite-energy initial data.
- The constant C_GN must be stated for the exact vector/Hessian norm convention used. The displayed threshold is not a numerical certified constant until a rigorous value of C_GN is supplied.
- This is a pointwise-at-maximum argument. It does not infer a pointwise estimate from the period-averaged identity.
- The result is complementary to the period-averaged negative-stretching condition: a candidate profile must both have sufficiently strong negative stretching and reach a minimum peak gradient amplitude.

## 6. Falsification/reproduction checklist

Run the standard-library regression checks:

```sh
python3 -B research/check_trace_free_gradient_stretching_bound.py
python3 -B research/check_periodic_profile_amplitude_threshold.py
```

For a candidate profile, rigorously bound X(s), Y(s), and the cubic N(W(s)) over a full period. Verify periodic closure and the exact enstrophy identity. A certified upper bound for max_s X(s) below the displayed threshold, using a certified upper bound for C_GN in the same norm convention, would contradict the assumed nontrivial profile hypotheses. A profile above the threshold is not thereby validated.
