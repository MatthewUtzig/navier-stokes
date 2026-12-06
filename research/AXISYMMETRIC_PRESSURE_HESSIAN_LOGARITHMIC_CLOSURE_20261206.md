# Axisymmetric pressure Hessian: a logarithmic closure route and its missing hypotheses

Date: 2026-12-06 UTC
Status: rigorous conditional singular-integral estimate; not a Navier--Stokes blow-up result.

## 1. Exact object

For a smooth axisymmetric incompressible velocity, let
\[
S=\operatorname{tr}((\nabla u)^2),\qquad -\Delta p=S.
\]
Away from the symmetry axis, the radial-strain equation contains
\[
\frac{p_r}{r}=e_\theta^T D^2p\,e_\theta.
\]
Each Cartesian Hessian component of \(p=(-\Delta)^{-1}S\) is a Calderón--Zygmund transform of \(S\). Its kernel has size \(C|x|^{-3}\), cancellation on spheres, and first derivative bounded by \(C|x|^{-4}\). Consequently an \(L^\infty\)-only estimate is unavailable; a logarithmic estimate needs a modulus of continuity and a controlled far field.

## 2. A conditional pointwise logarithmic estimate

Fix a point \(x\), a radius \(R>0\), and a scalar CZ kernel \(K\) satisfying
\[
|K(z)|\le C_0|z|^{-3},\quad
|\nabla K(z)|\le C_1|z|^{-4},\quad
\int_{|z|=r}K(z)\,d\sigma(z)=0.
\]
Suppose \(S\in L^\infty(\mathbb R^3)\), and on \(B_R(x)\),
\[
|S(y)-S(x)|\le H|x-y|^\alpha,\qquad 0<\alpha\le1.
\]
The far-field condition is automatic whenever \(S\in L^1(\mathbb R^3)\). Indeed, the kernel size bound gives the quantitative estimate
\[
F_R(x)\le C_0R^{-3}\int_{|x-y|\ge R}|S(y)|\,dy
\le C_0R^{-3}\|S\|_{L^1}.
\tag{F}
\]
For the Navier--Stokes pressure source \(S=\operatorname{tr}((\nabla u)^2)\),
\[
|S(x)|\le |\nabla u(x)|_F^2,
\]
so finite enstrophy \(\nabla u\in L^2\) implies \(S\in L^1\) and hence (F) at almost every time for an energy-class solution. The bound is quantitative but not uniformly bounded in time without a corresponding uniform or time-integrable enstrophy estimate. For an unforced Leray--Hopf solution, the energy inequality supplies precisely the latter:
\[
\int_0^T F_R(x(t),t)\,dt
\le C_0R^{-3}\int_0^T\|\nabla u(t)\|_2^2\,dt
\le \frac{C_0R^{-3}}{2\nu}\|u_0\|_2^2,
\tag{F-time}
\]
for every measurable path \(x(t)\), since the pointwise envelope is uniform in the center. Thus the exterior pressure-kernel debt is time-integrable along any candidate material trajectory, even though it need not be pointwise uniformly bounded near a singular time. This does not control the local logarithmic terms \(M(t)\) and \(H(t)\), nor does it make the pressure contribution sign-definite. For sources not known to be in \(L^1\), retain the explicit far-field hypothesis above.

For \(0<\rho\le R\), cancellation and a near/far split give
\[
|TS(x)|\le C\left(
H\rho^\alpha
+M\log\frac R\rho
+M
\right)+F_R(x),\qquad M=\|S\|_\infty.
\]
The first term follows by integrating
\(H r^\alpha r^{-3}r^2dr\) from \(0\) to \(\rho\).
The annular term follows by integrating \(M r^{-1}dr\) from \(\rho\) to \(R\). The constant \(CM\) includes the local distributional/delta contribution of the Hessian operator, when present.

If \(H\ge M/R^\alpha\), choose
\[
\rho=R(M/(H R^\alpha))^{1/\alpha}.
\]
Then
\[
|TS(x)|\le C_\alpha M\left[
1+\log\left(\frac{H R^\alpha}{M}\right)
\right]+F_R(x).
\]
If \(H<M/R^\alpha\), simply take \(\rho=R\) and obtain
\[
|TS(x)|\le C(M+F_R(x)).
\]
This is a local logarithmic closure with an explicit far-field debt, not a global bound from \(M\) alone.

## 3. Application to the radial pressure term

Apply the estimate componentwise to
\(T_{ij}=\partial_i\partial_j(-\Delta)^{-1}\), then contract with the unit vector \(e_\theta(x)\). Since \(|e_\theta|=1\),
\[
|p_r(x)/r|\le C_\alpha M
\left[1+\log_+\left(HR^\alpha/M\right)\right]
+ C F_R(x),
\]
provided the same local Hölder bound and far-field control hold for the full pressure source \(S\). The constants are uniform in the angle; the estimate does not replace the nonlocal term by a signed damping term.

In particular, a candidate radial Riccati argument
\[
D_ta=-a^2+\xi^2-p_r/r+\nu\Delta_5a
\]
could use this only if it also supplies, on the same material tube:
1. a bound for \(M=\|S(t)\|_\infty\);
2. a Hölder seminorm \(H(t)\) for \(S(t)\) on the pressure ball;
3. a uniform far-field debt \(F_R(x(t),t)\);
4. a diffusion bound for \(\Delta_5a\);
5. a swirl bound for \(\xi^2\);
6. persistence of all these bounds up to the proposed singular time.

The source \(S\) is quadratic in velocity gradients, so controlling \(M\) or \(H\) may itself be at least as difficult as the original regularity problem. This estimate therefore identifies a precise closure obligation rather than solving it.

## 4. Why this does not prove blowup

The logarithmic estimate is useful only when its right-hand side can be dominated by the negative Riccati term on a common trajectory. If \(M,H,F_R\) grow at the same rate as \(a^2\), the estimate gives no favorable comparison. Nor does a local pressure estimate automatically control pressure generated outside the candidate core.

**Classification:** CONDITIONAL_THEOREM (singular-integral estimate under stated local Hölder and far-field hypotheses); OPEN_PROOF_OBLIGATION (derive those hypotheses from the unforced Navier--Stokes dynamics).
