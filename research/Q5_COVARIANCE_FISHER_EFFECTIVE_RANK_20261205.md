# Q5 covariance clock: exact q^4 lift and effective-rank Fisher absorption

- **Task:** NS-26, child of NS-11
- **Base:** 7c51cfb867adbb444b07e741a5ec0e86ae4ab966
- **Evidence level:** R1 — analytic derivation with exact-rational coefficient checks
- **Status:** Supporting estimate only; not a blow-up theorem.

This note supplements Q5_COVARIANCE_EVOLUTION_IDENTITY_R5_20261205.md. It closes the bookkeeping condition for the standard axisymmetric swirl lift and adds a covariance-weighted Fisher lower bound for the gradient-sink contribution to the log-determinant clock. It does not close the strain source or non-affine transport terms.

## 1. Exact five-dimensional lift

Let \(u=u^r e_r+u^\theta e_\theta+u^z e_z\) be a smooth axisymmetric solution of the unforced three-dimensional incompressible Navier–Stokes equations on \(\mathbb R^3\), with viscosity \(\nu>0\). Put
\[
q(r,z,t)=\frac{u^\theta(r,z,t)}{r},\qquad A(r,z,t)=\frac{u^r(r,z,t)}{r}.
\]
Lift \((r,z)\) to \(Y=(y,z)\in\mathbb R^4\times\mathbb R=\mathbb R^5\), with \(r=|y|\), and define
\[
U(Y,t)=\left(u^r(r,z,t)\frac{y}{r},\,u^z(r,z,t)\right).
\]
For radial-in-\(y\) functions,
\[
\operatorname{div}_5 U
=\partial_r u^r+\frac{3u^r}{r}+\partial_z u^z
=2A,\qquad
\Delta_5 q=q_{rr}+\frac3r q_r+q_{zz}.
\]
The divergence equality uses three-dimensional incompressibility:
\(\partial_r u^r+u^r/r+\partial_z u^z=0\).

The azimuthal Navier–Stokes equation is
\[
u^\theta_t+u^r u^\theta_r+u^z u^\theta_z
+\frac{u^r}{r}u^\theta
=\nu\left(u^\theta_{rr}+\frac1r u^\theta_r
+u^\theta_{zz}-\frac{u^\theta}{r^2}\right).
\]
Substituting \(u^\theta=rq\) and dividing by \(r\) gives the exact lifted equation
\[
\boxed{q_t+U\cdot\nabla_5q=\nu\Delta_5q-2Aq.}
\tag{1}
\]
Thus the reaction coefficient in the notation
\(q_t+U\cdot\nabla q=\nu\Delta q+\alpha q\) is \(\alpha=-2A\), not an independent parameter.

## 2. Exact conservative equation for \(f=q^4\)

For real smooth \(q\), set \(f=q^4\). The chain rule gives
\[
\partial_t f+\operatorname{div}_5(Uf)
=\nu\Delta_5 f+(\operatorname{div}_5U+4\alpha)f
-12\nu q^2|\nabla_5q|^2.
\]
Using \(\operatorname{div}_5U=2A\) and \(\alpha=-2A\),
\[
\boxed{
f_t+\operatorname{div}_5(Uf)
=\nu\Delta_5 f-6Af-12\nu q^2|\nabla_5q|^2.
}
\tag{2}
\]
Since \(|\nabla f|^2/f=16q^2|\nabla q|^2\) wherever \(q\ne0\), with the continuous zero extension for \(f=q^4\), this is
\[
f_t+\operatorname{div}_5(Uf)
=\nu\Delta_5 f-6Af-\frac{3\nu}{4}\frac{|\nabla_5 f|^2}{f}.
\tag{3}
\]
All integrals below are over \(\mathbb R^5\), with sufficient decay and regularity for the integrations by parts and finite moments. For sign-changing \(q\), \(f=q^4\) remains nonnegative and the identity is unchanged.

Integrating (2) yields the exact mass identity
\[
M_4'+6\int_{\mathbb R^5}Aq^4\,dY
+12\nu\int_{\mathbb R^5}q^2|\nabla_5q|^2\,dY=0,
\qquad M_4=\int_{\mathbb R^5}q^4\,dY.
\tag{4}
\]
This verifies the coefficient match \(\operatorname{div}_5U+4\alpha=-6A\) in the existing Q5 covariance note directly from the swirl equation.

## 3. Covariance and determinant clock

Let
\[
M=\int f>0,\qquad
\mu=M^{-1}\int Yf,\qquad x=Y-\mu,\qquad
S=\int xx^T f.
\]
Assume \(S\) is positive definite. Define
\[
\bar U=M^{-1}\int Uf,\quad
C=\int (U-\bar U)x^T f,\quad
W=\int xx^T\frac{|\nabla f|^2}{f}.
\]
The zero extension at \(f=0\) is understood. From (3) and the general unnormalized covariance identity,
\[
S'=C+C^T+2\nu M I_5
-6\int xx^T A f-\frac{3\nu}{4}W.
\tag{5}
\]
Consequently,
\[
\begin{aligned}
(\log\det S)'={}&2\operatorname{tr}(S^{-1}C)
-6\int (x^TS^{-1}x)A f\\
&+2\nu M\operatorname{tr}(S^{-1})
-\frac{3\nu}{4}J_S,
\end{aligned}
\tag{6}
\]
where
\[
J_S=\operatorname{tr}(S^{-1}W)
=\int (x^TS^{-1}x)\frac{|\nabla f|^2}{f}.
\tag{7}
\]
No affine-drift assumption is used in (5)–(7). The matrix \(C\) is the full non-affine transport covariance.

## 4. Covariance-weighted Fisher inequality

**Lemma.** If \(f\ge0\) is smooth, has mass \(M>0\), finite second moments, positive-definite unnormalized covariance \(S\), and the displayed weighted Fisher integral is finite, then
\[
\boxed{J_S\ge M\left(\operatorname{tr}S^{-1/2}\right)^2.}
\tag{8}
\]

**Proof.** Since \(\int xf=0\), integration by parts with the constant matrix \(S^{-1/2}\) gives
\[
0=\int\operatorname{div}(S^{-1/2}xf)
=M\operatorname{tr}(S^{-1/2})
+\int (S^{-1/2}x)\cdot\nabla f.
\]
Apply Cauchy–Schwarz in the form
\[
\begin{aligned}
\left|\int (S^{-1/2}x)\cdot\nabla f\right|^2
&\le
\left(\int (x^TS^{-1}x)\frac{|\nabla f|^2}{f}\right)
\left(\int f\frac{|S^{-1/2}x|^2}{x^TS^{-1}x}\right)\\
&=J_S M,
\end{aligned}
\]
because \(|S^{-1/2}x|^2=x^TS^{-1}x\). Combining the two identities proves (8). The same argument applies to \(f=q^4\) using the continuous extension of \(|\nabla f|^2/f=16q^2|\nabla q|^2\) at its zero set. \(\square\)

A useful matrix consequence is
\[
\boxed{W\succeq M I_5.}
\tag{9}
\]
Indeed, for any \(v\in\mathbb R^5\), integration by parts gives
\[
M|v|^2=\left|\int(v\cdot x)(v\cdot\nabla f)\right|.
\]
Cauchy–Schwarz and \(|v\cdot\nabla f|\le |v||\nabla f|\) imply
\[
(M|v|^2)^2
\le (v^TWv)\int f\frac{(v\cdot\nabla f)^2}{|\nabla f|^2}
\le (v^TWv)M|v|^2.
\]
Thus \(v^TWv\ge M|v|^2\). The gradient-sink covariance is negative semidefinite in every direction, not just after taking a trace.

## 5. Effective-rank criterion for viscous absorption

Define the inverse-square-root covariance effective rank
\[
r_{\mathrm{eff}}(S)
=\frac{(\operatorname{tr}S^{-1/2})^2}
{\operatorname{tr}S^{-1}}.
\tag{10}
\]
If \(\lambda_i>0\) are the eigenvalues of \(S^{-1/2}\), then
\[
r_{\mathrm{eff}}=\frac{(\sum_{i=1}^5\lambda_i)^2}
{\sum_{i=1}^5\lambda_i^2},
\qquad 1\le r_{\mathrm{eff}}\le5.
\]
Using (8), the viscous part alone of (6) obeys
\[
\begin{aligned}
V_\nu
&=2\nu M\operatorname{tr}(S^{-1})-\frac{3\nu}{4}J_S\\
&\le \nu M\left[
2\operatorname{tr}(S^{-1})
-\frac34(\operatorname{tr}S^{-1/2})^2\right]\\
&=\boxed{\nu M\left(2-\frac34r_{\mathrm{eff}}(S)\right)
\operatorname{tr}(S^{-1}).}
\end{aligned}
\tag{11}
\]
Therefore \(V_\nu\le0\) whenever
\[
\boxed{r_{\mathrm{eff}}(S)\ge\frac83.}
\tag{12}
\]
For isotropic covariance, \(r_{\mathrm{eff}}=5\), and (11) gives
\(V_\nu\le-\frac74\nu M\operatorname{tr}(S^{-1})\).
For highly anisotropic covariance, \(r_{\mathrm{eff}}\) can approach \(1\), and this argument gives no nonpositive-sign conclusion. The condition measures shape; it is not a universal contraction statement.

The matrix estimate (9) also gives the weaker but shape-independent bound
\[
2\nu M I_5-\frac{3\nu}{4}W
\preceq \frac54\nu M I_5.
\tag{13}
\]

## 6. Exact-rational coefficient checks

For diagonal \(S\), write \(\lambda_i\) for the positive eigenvalues of \(S^{-1/2}\). The exact factor in (11) is
\(2-\frac34(\sum_i\lambda_i)^2/\sum_i\lambda_i^2\).

- Isotropic \((1,1,1,1,1)\): \(r_{\mathrm{eff}}=5\), factor \(-7/4\).
- Just above the absorption threshold, \((1,1,1/9,1/9,1/9)\):
  \(r_{\mathrm{eff}}=147/55>8/3\), factor \(-1/220\).
- Just below the threshold, \((1,1,1/10,1/10,1/10)\):
  \(r_{\mathrm{eff}}=529/203<8/3\), factor \(37/812>0\).

These examples show that the threshold and the change of sign in (11) are not artifacts of floating-point rounding.

## 7. What remains open

Equation (11) only bounds the diffusion-plus-gradient-sink contribution to the determinant clock. The full right-hand side of (6) still contains
\[
2\operatorname{tr}(S^{-1}C)
-6\int(x^TS^{-1}x)A f,
\]
whose signs and magnitudes are not controlled here. In particular:

1. No bound is proved for the non-affine transport covariance \(C\) on an actual Navier–Stokes trajectory.
2. No favorable sign or sufficient upper bound is proved for the \(Aq^4\) covariance source.
3. The effective-rank condition \(r_{\mathrm{eff}}\ge8/3\) is not shown to persist in time.
4. No pressure feedback, moving-core capture, profile existence, stable manifold, or finite-time breakdown follows from this lemma.

**Next mathematical obligation:** combine (11) with a trajectory-valid bound for the \(Aq^4\) source and the non-affine covariance \(C\), or prove a persistence estimate for the effective-rank condition. Without that, the covariance clock remains a conditional diagnostic, not a closed Riccati/Fisher blow-up mechanism.

## 8. Reproducibility

Run the following commands from the repository root:

~~~bash
python3 -B research/check_q5_covariance_fisher_effective_rank.py
python3 -B research/check_q5_covariance_evolution_identity.py
~~~

The first checker verifies the rational effective-rank threshold examples and Gaussian normalization; it does not prove the functional Fisher inequality, which is proved analytically above. The second is the existing affine covariance-clock regression.
