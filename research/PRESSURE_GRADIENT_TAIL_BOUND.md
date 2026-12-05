# Pressure-gradient decay from algebraic velocity tails

**Date:** 2026-12-05  
**Status:** conditional whole-space Calderón–Zygmund estimate; not a profile-existence or blow-up theorem.  
**Purpose:** derive the pressure-gradient lower-order condition used by relative-periodic tail-rigidity arguments from the standard whole-space Navier–Stokes pressure representation.

## 1. Pressure representation and hypotheses

Let \(W:\mathbb R^3\to\mathbb R^3\) be smooth and divergence-free, and set
\[
f_{ij}(y)=W_i(y)W_j(y).
\]
Use the standard normalized whole-space pressure
\[
q=\sum_{i,j=1}^3 T_{ij}f_{ij},
\qquad
T_{ij}=\partial_i\partial_j(-\Delta)^{-1},
\]
with no added harmonic pressure whose gradient is nonzero. The same estimate applies at each similarity time \(s\), uniformly in \(s\), if the constants below are uniform over one profile period.

Assume for some \(\alpha>0\) that
\[
|\nabla^m W(y)|\le C_m\langle y\rangle^{-\alpha-m},
\qquad m=0,1,2,
\]
where \(\langle y\rangle=(1+|y|^2)^{1/2}\). These global bounds encode smoothness near the origin and the indicated algebraic tail at infinity.

Then
\[
|f(y)|\lesssim\langle y\rangle^{-2\alpha},\quad
|\nabla f(y)|\lesssim\langle y\rangle^{-2\alpha-1},\quad
|\nabla^2 f(y)|\lesssim\langle y\rangle^{-2\alpha-2}.
\]
Since \(T_{ij}\) commutes with derivatives,
\[
\partial_k q=\sum_{i,j}T_{ij}g_{ijk},
\qquad g_{ijk}=\partial_k f_{ij},
\]
and therefore
\[
|g(y)|\lesssim\langle y\rangle^{-2\alpha-1},
\qquad
|\nabla g(y)|\lesssim\langle y\rangle^{-2\alpha-2}.
\]
## 2. Kernel facts

Away from the origin, the kernel of \(T_{ij}\) is a constant multiple of
\[
K_{ij}(z)=\frac{3z_i z_j-\delta_{ij}|z|^2}{|z|^5}.
\]
It is homogeneous of degree \(-3\), satisfies
\[
|K(z)|\lesssim |z|^{-3},\qquad
|\nabla K(z)|\lesssim |z|^{-4},
\]
and has zero spherical mean:
\[
\int_{S^2}K_{ij}(\theta)\,d\theta=0.
\]
The distributional kernel also has a local delta contribution. That term contributes only \(O(|g(x)|)=O(|x|^{-2\alpha-1})\) to \(\nabla q(x)\).

Fix \(x\) with \(R=|x|\gg1\), and split the principal-value integral into
\[
I=\{|y|<R/2\},\qquad
N=\{|x-y|<R/2\},\qquad
F=\mathbb R^3\setminus(I\cup N).
\]
The two balls are disjoint. All estimates below are componentwise.

## 3. Interior region: use the divergence structure

On \(I\), expand the kernel around \(x\):
\[
K(x-y)=K(x)+\bigl(K(x-y)-K(x)\bigr).
\]
For \(|y|<R/2\), the mean-value theorem gives
\[
|K(x-y)-K(x)|\lesssim |y|R^{-4}.
\]
The constant-kernel term is controlled by the divergence theorem, since \(g=\partial_k f\):
\[
\left|\int_I g(y)\,dy\right|
=\left|\int_{|y|=R/2} n_k f(y)\,dS(y)\right|
\lesssim R^{2-2\alpha}.
\]
Thus
\[
\left|K(x)\int_I g\right|\lesssim R^{-2\alpha-1}.
\]
For the variation term,
\[
\begin{aligned}
\left|\int_I (K(x-y)-K(x))g(y)\,dy\right|
&\lesssim R^{-4}\int_{|y|<R/2}|y|\,|g(y)|\,dy\\
&\lesssim R^{-4}\left(1+\int_1^{R/2}\rho^{2-2\alpha}\,d\rho\right).
\end{aligned}
\]
The last expression is
\[
\begin{cases}
O(R^{-2\alpha-1}),&0<\alpha<3/2,\\
O(R^{-4}\log R),&\alpha=3/2,\\
O(R^{-4}),&\alpha>3/2.
\end{cases}
\]

## 4. Near region: exploit kernel cancellation

Write \(z=x-y\) on \(N\). The zero spherical mean implies
\[
\operatorname{p.v.}\int_{|z|<R/2}K(z)\,dz=0.
\]
Therefore
\[
\int_N K(x-y)g(y)\,dy
=\int_{|z|<R/2}K(z)\bigl(g(x-z)-g(x)\bigr)\,dz.
\]
Throughout this ball, \(|x-z|\simeq R\), so
\[
|g(x-z)-g(x)|
\lesssim |z|R^{-2\alpha-2}.
\]
It follows that
\[
\begin{aligned}
\left|\int_N K(x-y)g(y)\,dy\right|
&\lesssim R^{-2\alpha-2}
\int_0^{R/2}\rho^{-3}\rho\,\rho^2\,d\rho\\
&\lesssim R^{-2\alpha-1}.
\end{aligned}
\]

## 5. Remaining region

On the part of \(F\) with \(R/2<|y|\le2R\), one has \(|x-y|\ge R/2\). Hence
\[
\int_{F\cap\{|y|\le2R\}}|K(x-y)||g(y)|\,dy
\lesssim R^{-3}R^{-2\alpha-1}R^3
=R^{-2\alpha-1}.
\]
For \(|y|>2R\), \(|x-y|\simeq|y|\), and
\[
\int_{|y|>2R}|K(x-y)||g(y)|\,dy
\lesssim\int_{2R}^{\infty}\rho^{-3}\rho^{-2\alpha-1}\rho^2\,d\rho
\lesssim R^{-2\alpha-1}.
\]
The local delta term has the same or better bound.
## 6. Pressure-gradient estimate

Combining the three regions gives
\[
\boxed{
|\nabla q(x)|\lesssim
\begin{cases}
R^{-2\alpha-1},&0<\alpha<3/2,\\
R^{-4}\log(2+R),&\alpha=3/2,\\
R^{-4},&\alpha>3/2,
\end{cases}
\qquad R=|x|\gg1.
}
\]
In particular,
\[
|\nabla q(x)|=o(R^{-\alpha})
\qquad\text{for every }0<\alpha<4.
\]
At the critical velocity-tail exponent \(\alpha=1\), this yields
\[
\boxed{|\nabla q(x)|\lesssim |x|^{-3}.}
\]

## 7. Consequence for relative-periodic tail rigidity

The leading-exponent argument for the unforced similarity profile equation only needs
\[
\nabla q=o(r^{-\alpha}).
\]
Thus, for a standard normalized pressure and the stated two-derivative velocity bounds, the pressure term is lower order for every algebraic leading exponent \(0<\alpha<4\). The leading coefficient equation
\[
\partial_s A+\frac{1-\alpha}{2}A=0
\]
and the norm-preserving relative-periodic monodromy then force \(\alpha=1\) whenever \(A\ne0\).

For a critical \(r^{-1}\) leading tail, the same estimate gives \(\nabla q=O(r^{-3})\), which is precisely the pressure bound needed in the no-intermediate-correction argument for \(1<\beta<3\).

The \(r^{-3}\) coefficient-matching statement still requires an asymptotic expansion of the pressure itself, not just this upper bound.
## 8. Scope and limitations

- The result uses the standard whole-space Riesz pressure representation. An arbitrary added harmonic pressure gradient is not controlled.
- The pointwise bounds on \(W,\nabla W,\nabla^2W\) are hypotheses; smoothness and a size bound on \(W\) alone do not imply them.
- The estimate is for \(\nabla q\), not a full asymptotic expansion of \(q\).
- At \(\alpha=3/2\), the logarithm is retained; it is still lower order than \(r^{-\alpha}\).
- For \(\alpha\ge4\), this estimate alone does not show that the pressure gradient is lower order than the velocity tail.
- The argument is a pressure estimate for a candidate profile. It does not prove profile existence, verify the numerical certificate, or establish finite-time blow-up.
