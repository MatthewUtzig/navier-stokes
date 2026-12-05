# Homogeneous pressure resonance: exact tensor identity and higher-order obstruction

**Date:** 2026-12-05  
**Scope:** pressure sources formed from products of smooth divergence-free homogeneous velocity coefficients. The identity distinguishes the automatically cancelled degree-one resonance from genuinely nontrivial higher angular resonances.

## 1. Double-divergence structure

Let (u,v) be smooth divergence-free fields homogeneous of degrees (-\alpha) and (-\beta), and set (m=\alpha+\beta). Define
\[
T_{ij}=\frac12(u_i v_j+v_i u_j).
\]
Then
\[
\boxed{
\partial_i\partial_jT_{ij}
=\frac12\left(
\partial_i u_j\,\partial_j v_i+
\partial_i v_j\,\partial_j u_i
\right)=:S_{uv}.
}
\]
The tensor (T) is homogeneous of degree (-m), and (S_{uv}=r^{-m-2}G(n)).

## 2. Exact annular identity at a resonant harmonic

Assume (m\ge2) is an integer. The pressure term (p=r^{-m}Q(n)) satisfies
\[
-\Delta p=r^{-m-2}\left[-\Delta_{S^2}-m(m-1)\right]Q.
\]
The resonant spherical harmonics have degree (l=m-1).

Let (H_l(y)=r^lY_l(n)) be any homogeneous harmonic polynomial of degree (l=m-1). Integrating over (A_R=\{1<|y|<R\}) and integrating by parts twice gives
\[
\begin{aligned}
\int_{A_R}S_{uv}H_l\,dy
&=\int_{\partial A_R}
\left(n_i\partial_jT_{ij}H_l
-n_jT_{ij}\partial_iH_l\right)dS\\
&\quad+\int_{A_R}T_{ij}\partial_i\partial_jH_l\,dy.
\end{aligned}
\]
The two boundary fluxes cancel: each scales as (r^0) after surface integration, and the inner and outer normals have opposite orientations. Both volume integrals are logarithmic because (l=m-1). Therefore
\[
\boxed{
\int_{S^2}G(n)Y_l(n)\,dS(n)
=\int_{S^2}T_{ij}(n)\,\partial_i\partial_jH_l(n)\,dS(n),
\qquad l=m-1.
}
\]
Here (T(n)) and the Hessian of (H_l) are evaluated at (r=1).

## 3. The special leading pressure resonance is automatic

For (m=2), the resonant degree is (l=1). Every homogeneous harmonic polynomial of degree one is linear, so
\[
\partial_i\partial_jH_1=0.
\]
The tensor identity therefore gives
\[
\boxed{\int_{S^2}G(n)n_k\,dS(n)=0.}
\]
This proves that the leading degree-(-2) pressure Fredholm condition is automatic for every smooth divergence-free homogeneous degree-(-1) velocity field.

## 4. The next pressure resonance is genuinely different

For the first cross interaction of a degree-(-1) coefficient (a) and a degree-(-3) coefficient (C), one has (m=4), so the next pressure has degree (-4) and the resonant angular degree is (l=3). Cubic harmonic polynomials have nonzero Hessians. The compatibility condition is therefore
\[
\boxed{
\int_{S^2}
\frac12(a_iC_j+C_i a_j)
\,\partial_i\partial_jH_3(n)\,dS(n)=0
\quad\text{for every harmonic cubic }H_3.
}
\]
There are seven independent real degree-three harmonics. Unlike the leading dipole condition, these seven constraints are not eliminated by the double-divergence identity; the identity expresses them as tensor-Hessian moments that must be checked on the actual pair ((a,C)).

This is a concrete next-order pressure compatibility target for the asymptotic profile hierarchy.

## 5. Research consequences and limitations

1. The leading (l=1) pressure resonance is automatic.
2. The degree-(-3) velocity correction remains divergence-free automatically once its leading pressure Poisson equation is imposed.
3. At the following pressure order, the (l=3) compatibility is a nontrivial tensor-Hessian condition involving the actual leading and correction coefficients.
4. The next task is to derive (C) from the degree-(-3) vector profile equation, then evaluate the seven cubic-harmonic moments above. Pressure gauge choices and all asymptotic remainder hypotheses must be tracked.

This is a necessary-condition framework, not a constructed profile or a finite-time blow-up theorem.
