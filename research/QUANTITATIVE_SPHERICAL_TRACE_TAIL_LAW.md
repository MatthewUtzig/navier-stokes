# Quantitative spherical-trace tail law for a DSS Navier–Stokes profile

**Status:** corrected finite-part sign and exact-rational regression. This is a conditional profile estimate, not a profile-existence theorem.

## 1. Setup and tail constants

Let \(W(s,y)\) be a smooth, \(P\)-periodic or relatively periodic divergence-free similarity profile satisfying the critical first-order tails
\[
|W(s,y)|\le \frac{C_W}{1+|y|},
\qquad
|\nabla W(s,y)|\le \frac{C_\nabla}{(1+|y|)^2}.
\]
Use the canonical whole-space Leray pressure. The companion C1-pressure estimate gives, after a time-dependent additive gauge,
\[
|q(s,y)-c(s)|\le \frac{C_{q,*}}{(1+|y|)^2},
\qquad
C_{q,*}=C_W^2+\frac{41}{2}C_W C_\nabla.
\]
The pressure constant is derived from the velocity and first-derivative tails; it is not an independent pressure-decay hypothesis.

Define
\[
E(R)=\int_0^P\int_{B_R}|W|^2,
\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2,
\quad
S(R)=E'(R).
\]
Then
\[
0\le G_\infty-G(R)\le \frac{C_G}{R},
\qquad
C_G=4\pi P C_\nabla^2.
\]
For the finite-radius boundary flux \(\mathcal R(R)\), the C1 pressure-value estimate gives
\[
|\mathcal R(R)|\le \frac{C_R}{R},
\]
where one admissible constant is
\[
C_R=
8\pi P C_W^3
+16\pi P C_W C_{q,*}
+16\pi\nu P C_W C_\nabla.
\]

## 2. Correct finite-part identity

The exact period-integrated local energy identity is
\[
\boxed{E(R)=R S(R)+4\nu G(R)+\mathcal R(R).}
\]
In particular, the diffusion term has a **positive** sign on the right-hand side. Set
\[
F(R)=\frac{E(R)}R,\qquad
L=\lim_{R\to\infty}F(R).
\]
Since \(E(R)\ge0\), the limit exists under the stated flux bounds and \(L\ge0\). Differentiating,
\[
F'(R)=\frac{R E'(R)-E(R)}{R^2}
=-\frac{4\nu G(R)+\mathcal R(R)}{R^2}.
\]
Integrating from \(R\) to infinity gives
\[
F(R)-L
=4\nu\int_R^\infty\frac{G(\rho)}{\rho^2}\,d\rho
+\int_R^\infty\frac{\mathcal R(\rho)}{\rho^2}\,d\rho.
\]
Consequently,
\[
\boxed{
\left|E(R)-LR-4\nu G_\infty\right|
\le \frac{C_{\rm FP}}R,
\qquad
C_{\rm FP}=2\nu C_G+\frac{C_R}{2}.
}
\]
The sign is \(+4\nu G_\infty\). A formula with \(-4\nu G_\infty\) is incompatible with the local energy identity above.

## 3. Every-sphere trace estimate

Rearranging the exact identity,
\[
S(R)-L
=\frac{
E(R)-LR-4\nu G_\infty
+4\nu(G_\infty-G(R))-\mathcal R(R)
}{R}.
\]
Therefore
\[
\boxed{
|S(R)-L|\le \frac{C_S}{R^2},
\qquad
C_S=6\nu C_G+\frac32 C_R.
}
\]
If a separate argument establishes \(L>0\), then
\[
S(R)\ge \frac L2
\quad\text{whenever}\quad
R^2\ge \frac{2C_S}{L}.
\]
This is an every-sphere lower bound, not merely a shell-average statement.

## 4. What the finite-part identity does not prove

The corrected identity gives \(L\ge0\), but **does not by itself prove \(L>0\)**. In particular, if \(L=0\), it gives
\[
E(R)\longrightarrow 4\nu G_\infty\ge0,
\]
which is consistent with nonnegative energy and does not force \(G_\infty=0\).

Strict positivity requires a separate zero-trace exclusion argument. Any proof that obtains \(L>0\) solely by claiming that \(E(R)\to-4\nu G_\infty\) has the diffusion sign reversed.

## 5. Consequences and scope

If \(L>0\), then \(E(2R)-E(R)=LR+O(R^{-1})\), so the annular space-time \(L^2\) mass is linear in \(R\). Hölder then gives a positive annular \(L^3\) lower bound. The phase-set and physical-time transfers are separate steps and must retain their own hypotheses.

If a leading angular tail exists,
\[
W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1}),
\]
then
\[
L=\int_0^P\int_{S^2}|A(s,\theta)|^2\,d\theta\,ds.
\]
This identifies the trace coefficient with the leading homogeneous tail, but does not establish that the coefficient is nonzero.

The exact-rational checker verifies the finite-part and trace algebra for synthetic rational data. It does not certify a profile, a numerical quadrature, or finite-time blow-up.


## 6. Strict positivity from zero-trace exclusion

Under the additional annular time-modulus estimate
\[
\|Z(s,\rho,\cdot)-Z(s',\rho,\cdot)\|_\infty
\le C_t|s-s'|^{1/5}
\]
and the nonzero-profile/mild-continuation hypotheses, the shell-average rate \(N(\rho)=L+O(e^{-2\rho})\) excludes \(L=0\). The cap-time mass lemma gives \(Z=O(e^{-2\rho/9})\), hence \(W=O(r^{-11/9})\), uniform \(L^3\cap L^4\), and the \(L^3\) mild continuation contradiction. See DSS_ZERO_TRACE_EXCLUSION_FROM_SHELL_AVERAGE_AND_TIME_REGULARITY.md.

Thus, for profiles satisfying all of those hypotheses, \(L>0\). The finite-part identity alone still gives only \(L\ge0\); strict positivity comes from the separate zero-trace theorem.
