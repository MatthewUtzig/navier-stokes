# Nonvanishing of the gradient norm for a smooth periodic similarity profile

**Date:** 2026-12-05  
**Status:** conditional lemma for the smooth-profile branch; not a profile-existence theorem and not yet Lean-formalized.

## 1. Hypotheses

Let (W,q) be a smooth, divergence-free solution of the unforced three-dimensional backward-similarity Navier-Stokes profile equation, with fixed viscosity nu > 0. Assume:

1. W is not identically zero.
2. There is a period P > 0 and a fixed orthogonal map Q such that
   W(s+P,y) = Q W(s,Q^{-1}y).
3. Uniformly in s and y,
   |W(s,y)| <= C(1+|y|)^-1,
   |nabla W(s,y)| <= C(1+|y|)^-2,
   |nabla^2 W(s,y)| <= C(1+|y|)^-3,
   |nabla q(s,y)| <= C(1+|y|)^-3.

These are the smooth-profile decay assumptions used in the profile scaling audit. The argument below does not apply automatically to the weaker distributional profile alone.

## 2. Pressure normalization

For each fixed s, the bound on nabla q implies that q(s,r theta) has a limit as r tends to infinity along every ray, because
\[
\int_r^\infty (1+\rho)^{-3}\,d\rho
\le \frac{1}{2}(1+r)^{-2}.
\]
The limits along two directions agree: join the points R theta and R omega by a great-circle arc of length at most pi R and use
\[
|q(s,R\theta)-q(s,R\omega)|
\le C\pi R(1+R)^{-3}\longrightarrow0.
\]
Thus there is a direction-independent q_infinity(s). Subtract this time-dependent constant from q. It does not change the profile equation, and gives
\[
|q(s,y)|\le C'(1+|y|)^{-2}.
\]

## 3. A cutoff uniqueness lemma

Transform the profile to physical variables:
\[
\tau=T-t,\quad s=-\log\tau,\quad y=x/\sqrt{\tau},
\]
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad
p(t,x)=\tau^{-1}q(s,y).
\]
On every compact interval [t_0,t_1] contained in (-infinity,T), the similarity factors are bounded above and below. The decay assumptions therefore imply, with a constant depending on the interval,
\[
|u(t,x)|\le C_I(1+|x|)^{-1},\quad
|\nabla u(t,x)|\le C_I(1+|x|)^{-2},\quad
|p(t,x)|\le C_I(1+|x|)^{-2}.
\]

Suppose u(t_0,x)=0. Choose a smooth radial cutoff eta_R that equals one on B_R, vanishes outside B_{2R}, and satisfies |nabla eta_R| <= C/R. Multiplying the unforced Navier-Stokes equation by u eta_R^2 and integrating gives
\[
\begin{aligned}
\frac12\frac{d}{dt}\int |u|^2\eta_R^2
+\nu\int |\nabla u|^2\eta_R^2
={}&\frac12\int |u|^2u\cdot\nabla(\eta_R^2)
+\int p u\cdot\nabla(\eta_R^2)\\
&-2\nu\int \eta_R\,u_i\,\partial_j u_i\,\partial_j\eta_R .
\end{aligned}
\]
All right-hand terms are supported in R <= |x| <= 2R. The stated decay bounds and the shell volume O(R^3) give
\[
\left|\text{right-hand side}\right|\le C_I R^{-1}.
\]
Integrating from t_0 to t and using u(t_0)=0 yields
\[
\frac12\int |u(t)|^2\eta_R^2
+\nu\int_{t_0}^t\int |\nabla u|^2\eta_R^2
\le C_I(t-t_0)R^{-1}.
\]
Letting R tend to infinity and applying Fatou's lemma shows u(t)=0. This proves forward uniqueness from zero data in this particular smooth, decaying class without assuming u is globally in L^2.

## 4. No time slice of a nonzero profile can vanish

Suppose W(s_0,.)=0. Choose t_0 so that s_0=-log(T-t_0). The physical profile-generated solution has u(t_0,.)=0. The cutoff uniqueness lemma gives u(t,.)=0 for every t<T with t>=t_0, hence W(s,.)=0 for all s>=s_0.

For any earlier s, choose an integer n large enough that s+nP>=s_0. Iterating the periodicity-up-to-isometry relation gives
\[
W(s+nP,y)=Q^n W(s,Q^{-n}y).
\]
The left side is zero, so W(s,.) is zero as well. This contradicts W not identically zero. Therefore
\[
W(s,.)\not\equiv0\qquad\text{for every }s.
\]

If ||nabla W(s)||_2 were zero, smoothness would force W(s,.) to be spatially constant. Its O(|y|^-1) decay forces that constant to be zero, which was just ruled out. Hence
\[
\boxed{\|\nabla W(s)\|_2>0\quad\text{for every }s.}
\]

## 5. Positive uniform lower bound and scaling rate

The envelope
\[
|\nabla W(s,y)|^2\le C^2(1+|y|)^{-4}
\]
is integrable in three dimensions:
\[
4\pi\int_0^\infty\frac{r^2}{(1+r)^4}\,dr=\frac{4\pi}{3}.
\]
Smoothness and dominated convergence show that s -> ||nabla W(s)||_2 is continuous. Orthogonality of Q and change of variables show that this norm is P-periodic. It is strictly positive at every s, so compactness of one period gives constants 0 < m <= M < infinity with
\[
m\le\|\nabla W(s)\|_2\le M.
\]

For the exact profile-generated physical solution,
\[
\|\nabla_x u(t)\|_2
=(T-t)^{-1/4}\|\nabla_y W(s)\|_2.
\]
Consequently,
\[
\boxed{
m(T-t)^{-1/4}
\le\|\nabla u(t)\|_2
\le M(T-t)^{-1/4}.
}
\]
This closes the nonvanishing step needed for a two-sided H^1-seminorm scaling statement for the smooth exact profile solution.

## 6. Limitations and next obligation

- This is conditional on existence of the smooth profile and its uniform decay bounds.
- It does not produce the missing unforced profile or its numerical certificate.
- The exact profile-generated solution may not itself have finite L^2 energy when its far-field tail is O(1/r). If the Clay construction obtains finite-energy compactly supported data by localization, a separate stability/localization theorem is still required to transfer this rate to that solution.
- The present Lean development's weak-profile breakdown theorem does not formalize this smooth uniqueness argument or the two-sided rate.

**Conclusion:** under the smooth-profile hypotheses, a nonzero periodic profile cannot have a zero time slice. Its gradient L^2 norm therefore has a strictly positive period-wide lower bound, and the exact similarity transform has the claimed (T-t)^(-1/4) gradient blowup rate.
