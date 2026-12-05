# Sobolev closure of the principal-strain second moment

**Date:** 2026-12-05
**Status:** conditional necessary estimate for smooth unforced discretely self-similar profiles; not a profile construction or a blow-up theorem.

## 1. Setup and averaged enstrophy identity

Let \(W(s,y)\) be a smooth, divergence-free three-dimensional similarity-periodic profile with period \(S>0\), sufficient spatial decay, and uniform-in-\(s\) bounds needed for the integrations by parts and Sobolev estimates below. Write
\[
\Omega=\nabla\times W,\qquad
S_W=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\lambda=\lambda_{\max}(S_W).
\]
(The symbol \(S_W\) denotes the strain tensor; \(S\) without a subscript denotes the period.)

For a quantity \(F(s)\), let
\[
\overline{F}=\frac1S\int_0^S F(s)\,ds.
\]
Define
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2}>0,\qquad
r=\frac AB.
\]
Assume the period-averaged vorticity-enstrophy identity
\[
\overline{\int_{\mathbb R^3}\Omega\cdot S_W\Omega\,dy}
=\nu A+\tfrac14B.
\tag{1}
\]
For a nontrivial decaying profile, \(A,B>0\).

## 2. Lower bound for the principal-strain second moment

The Rayleigh quotient gives
\[
\Omega\cdot S_W\Omega\leq\lambda|\Omega|^2.
\]
Since \(S_W\) is trace-free, \(\lambda\geq0\). Thus (1) implies
\[
\overline{\int\lambda|\Omega|^2}
\geq\nu A+\tfrac14B.
\]
Cauchy--Schwarz with respect to the measure
\(S^{-1}|\Omega(s,y)|^2\,ds\,dy\) yields
\[
\boxed{
\overline{\int\lambda^2|\Omega|^2}
\geq\frac{(\nu A+B/4)^2}{B}.
}
\tag{2}
\]
This lower bound requires no global \(L^\infty\) cap on the strain.
## 3. Sharp pointwise trace-free estimate

Because \(\nabla\cdot W=0\), the strain tensor \(S_W\) is symmetric and trace-free. If its eigenvalues are \(\lambda_1,\lambda_2,\lambda_3\), with \(\lambda=\lambda_{\max}(S_W)\), then
\[
\lambda_1+\lambda_2+\lambda_3=0,\qquad
\lambda_2^2+\lambda_3^2
\geq\tfrac12(\lambda_2+\lambda_3)^2
=\tfrac12\lambda_1^2.
\]
Consequently
\[
\lambda_+^2\leq\tfrac23|S_W|_F^2.
\]
For the skew part \(K=\tfrac12(\nabla W-\nabla W^{\mathsf T})\),
\[
|K|_F^2=\tfrac12|\Omega|^2,\qquad
|\nabla W|_F^2=|S_W|_F^2+\tfrac12|\Omega|^2.
\]
Writing \(s=|S_W|_F^2\) and \(k=|\Omega|^2/2\),
\[
\lambda_+^2|\Omega|^2
\leq\tfrac43sk
\leq\tfrac13(s+k)^2
=\tfrac13|\nabla W|_F^4.
\tag{3}
\]
The last step is \(4sk\leq(s+k)^2\). This constant is sharp for the pointwise algebraic constraints.

## 4. Sobolev interpolation and period averaging

The sharp scalar Sobolev inequality in \(\mathbb R^3\), together with Kato's inequality, gives
\[
\|\nabla W\|_6
\leq C_S\|\nabla^2W\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
For a decaying vector field \(V\),
\[
\|\nabla V\|_2^2=\|\nabla\times V\|_2^2+\|\nabla\cdot V\|_2^2.
\]
Apply this to \(W\) and \(\Omega\), using \(\nabla\cdot W=\nabla\cdot\Omega=0\) and \(\nabla\times\Omega=-\Delta W\). Plancherel also gives \(\|\nabla^2W\|_2=\|\Delta W\|_2\). Hence
\[
\|\nabla W\|_2=\|\Omega\|_2,\qquad
\|\Delta W\|_2=\|\nabla\Omega\|_2.
\]
Define
\[
X(s)=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\Delta W(s)\|_2,\qquad
Y_*=\sup_{s\in[0,S]}Y(s)<\infty.
\]
Then \(\overline{X^2}=B\) and \(\overline{Y^2}=A\). Interpolation between \(L^2\) and \(L^6\) yields
\[
\|\nabla W(s)\|_4^4
\leq\|\nabla W(s)\|_2\|\nabla W(s)\|_6^3
\leq C_S^3X(s)Y(s)^3.
\]
A time Cauchy--Schwarz estimate is stronger than taking separate time maxima:
\[
\begin{aligned}
\overline{XY^3}
&\leq(\overline{X^2})^{1/2}
       (\overline{Y^6})^{1/2}\\
&\leq \sqrt B\,Y_*^2\sqrt A
=Y_*^2\sqrt{AB},
\end{aligned}
\]
because \(Y^6\leq Y_*^4Y^2\). Combining with (3),
\[
\boxed{
\overline{\int\lambda_+^2|\Omega|^2}
\leq\frac{C_S^3}{3}Y_*^2\sqrt{AB}.
}
\tag{4}
\]
## 5. Main necessary condition

Combining (2) and (4) gives
\[
\frac{(\nu A+B/4)^2}{B}
\leq\frac{C_S^3}{3}Y_*^2\sqrt{AB}.
\]
With \(r=A/B\) and \(C_S^3=4/(3\sqrt3\,\pi^2)\), this is
\[
\boxed{
Y_*^2\geq
\frac{9\sqrt3\,\pi^2}{4}
\frac{(1/4+\nu r)^2}{\sqrt r}.
}
\tag{5}
\]
The scalar minimum is
\[
\inf_{r>0}\frac{(1/4+\nu r)^2}{\sqrt r}
=\frac{2\sqrt{3\nu}}9.
\]
Indeed, set \(x=12\nu r\). Then the expression is
\[
\frac{\sqrt{3\nu}}{72}\frac{(x+3)^2}{\sqrt x},
\]
and AM--GM gives \(x+3\geq4x^{1/4}\), with equality at \(x=1\). Therefore every profile in the stated class must satisfy
\[
\boxed{
\sup_{s\in[0,S]}\|\Delta W(s)\|_2^2
\geq\frac{3\pi^2}{2}\sqrt\nu.
}
\tag{6}
\]
For the usual normalization \(\nu=1\), the right side is \(3\pi^2/2\).

## 6. Relation to the strain-excess moment

The same averaged identity also gives, for every \(s\geq0\),
\[
\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\geq\nu A-sB.
\]
Integrate over \(0\leq s\leq\delta\). Since
\[
\int_0^\delta(y-s)_+\,ds\leq\tfrac12y_+^2,
\]
Tonelli's theorem implies
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\geq2\nu A\delta-B\delta^2.
\]
Choosing \(\delta=\nu A/B\) yields
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\geq\frac{\nu^2A^2}{B}.
\]
No global strain cap is needed. This excess-moment constraint is useful for distributional diagnostics, although (5), based on the unshifted second moment, gives the stronger peak-\(Y\) obstruction.

## 7. Interpretation and limitations

- A validated upper bound for \(Y_*=\sup_s\|\Delta W(s)\|_2\) below (6) excludes the candidate from this smooth periodic profile class.
- Passing (5) or (6) does not establish existence of a profile, stability, or finite-time blow-up.
- The profile must satisfy the actual whole-space decay, pressure, divergence-free, and period conditions; finite-grid checks alone are insufficient.
- The estimate assumes \(Y_*<\infty\), as supplied by a sufficiently strong smooth-profile and uniform-decay hypothesis.
- The result is a necessary analytical filter for the certificate audit, not a substitute for the missing numerical certificate.

## 8. Exact-rational companion

Run python3 -B research/check_sobolev_strain_moment_closure.py. It checks the algebraic matrix bounds, interpolation exponents, finite-period Cauchy estimate, cutoff optimization, and scalar minimization on exact rational test inputs. It does not verify the analytic profile hypotheses or a computer-assisted certificate.
