# Positive spherical trace forces phasewise strong-\(L^3\) divergence

**Date:** 2026-12-05  
**Status:** conditional analytic theorem and transfer corollary; not a profile construction or blow-up theorem.  
**Purpose:** turn a strictly positive far-field spherical \(L^2\) trace into actual strong-\(L^3\) divergence on an open interval of similarity phases, without assuming a pointwise cone lower bound or a nonzero weak-* tangent.

## 1. Setup and hypotheses

Let \(W(s,y),q(s,y)\) be a smooth unforced three-dimensional backward-similarity profile:
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\), and relative periodicity
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,\quad Q\in O(3).
\]

Assume the phase-uniform smooth-profile bounds
\[
|W|\le C_0(1+r)^{-1},\quad
|\nabla W|\le C_1(1+r)^{-2},\quad
|D^2W|\le C_2(1+r)^{-3},\quad
|\nabla q|\le C_3(1+r)^{-3},
\qquad r=|y|.
\]
No finite-energy assumption on \(W\) is made.

Define
\[
S(r)=\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds.
\]
Assume the spherical trace law
\[
\boxed{S(r)=L+O(r^{-2}),\qquad L>0.}\tag{1}
\]
The trace law and positivity of \(L\) are separate analytic inputs. This note derives their strong-\(L^3\) consequence; it does not reprove them.
## 2. Log-radius cylinder and uniform Lipschitz control

For \(x=\log r\), set
\[
Z(x,s,\theta)=e^xW(s,e^x\theta)=rW(s,r\theta),
\qquad
a(x,s)=\int_{\mathbb S^2}|Z(x,s,\theta)|^3\,d\theta.
\]
The velocity and first-derivative bounds give, for \(r\ge1\),
\[
|Z|\le C,\qquad
\partial_xZ=rW+r^2\partial_rW=O(1).
\tag{2}
\]

The profile equation gives
\[
\partial_sW
=\nu\Delta W-(W\cdot\nabla)W
-\frac12(y\cdot\nabla)W-\frac12W-\nabla q.
\]
The assumed decay rates imply
\[
|\partial_sW|\le C(1+r)^{-1},
\qquad |\partial_sZ|=r|\partial_sW|\le C.
\tag{3}
\]
Thus \(Z\) is uniformly bounded and Lipschitz in both \(x\) and \(s\) on the exterior cylinder. Differentiating under the sphere integral,
\[
|\partial_xa|\le M_x,\qquad |\partial_sa|\le M_s
\tag{4}
\]
for finite constants \(M_x,M_s\) independent of \(x\ge x_0\) and \(s\). Relative periodicity and orthogonal invariance give
\[
a(x,s+P)=a(x,s).
\tag{5}
\]
We regard \(s\) as a point of the compact circle \(\mathbb T_P=\mathbb R/P\mathbb Z\).
## 3. Quantitative phase-averaged logarithmic \(L^3\) mass

Choose \(x_0\) so large that (1) implies \(S(e^x)\ge L/2\) for \(x\ge x_0\). Hölder on the finite-measure cylinder \([0,P]\times\mathbb S^2\), whose measure is \(4\pi P\), yields
\[
\begin{aligned}
\int_0^P a(x,s)\,ds
&=\int_0^P\int_{\mathbb S^2}|Z|^3\,d\theta\,ds\\
&\ge (4\pi P)^{-1/2}
\left(\int_0^P\int_{\mathbb S^2}|Z|^2\,d\theta\,ds\right)^{3/2}\\
&\ge \frac{(L/2)^{3/2}}{\sqrt{4\pi P}}
=:c_* >0.
\end{aligned}
\tag{6}
\]

Polar coordinates and \(Z=rW\) give the exact critical scaling identity
\[
\begin{aligned}
\int_0^P\int_{R_0<|y|<R}|W(s,y)|^3\,dy\,ds
&=\int_{\log R_0}^{\log R}\int_0^P a(x,s)\,ds\,dx\\
&\ge c_*\log(R/R_0),
\end{aligned}
\tag{7}
\]
for \(R_0=e^{x_0}\) and \(R>R_0\).

Thus the phase-averaged strong-\(L^3\) tail diverges at least logarithmically. This is a lower-mass statement, unlike a non-integrable upper envelope: it proves actual divergence of the phase-space integral.
## 4. A nonempty interval of phases has infinite strong-\(L^3\) norm

Put \(m=c_*/P>0\). From (6), for every \(x\ge x_0\) there is \(s_x\in\mathbb T_P\) with
\[
a(x,s_x)\ge m.
\tag{8}
\]
Choose positive radii
\[
\delta_s=\min\left\{\frac P8,\frac{m}{4(M_s+1)}\right\},
\qquad
\delta_x=\frac{m}{4(M_x+1)},
\]
and take \(x_n=x_0+3n\delta_x\). For each \(n\), choose \(s_n\) satisfying (8). Compactness of \(\mathbb T_P\) gives a subsequence \(s_{n_j}\to s_*\).

Let
\[
I=\{s\in\mathbb T_P:\operatorname{dist}_{\mathbb T_P}(s,s_*)<\delta_s/2\}.
\]
For all sufficiently large \(j\), every \(s\in I\) satisfies
\(\operatorname{dist}_{\mathbb T_P}(s,s_{n_j})<\delta_s\). The uniform \(s\)-Lipschitz bound therefore gives
\[
a(x_{n_j},s)\ge m-M_s\delta_s\ge \frac{3m}{4}.
\]
The uniform \(x\)-Lipschitz bound then gives
\[
a(x,s)\ge \frac{m}{2}
\quad\text{whenever }s\in I,\quad |x-x_{n_j}|\le\delta_x,
\tag{9}
\]
after discarding finitely many \(j\). The intervals
\([x_{n_j}-\delta_x,x_{n_j}+\delta_x]\) are pairwise disjoint because the original centers are separated by \(3\delta_x\).

For each fixed \(s\in I\), (9) implies
\[
\int_{x_0}^{\infty}a(x,s)\,dx
\ge \sum_j 2\delta_x\frac m2=\infty.
\]
Since \(dy=r^2dr\,d\theta\) and \(W=r^{-1}Z\),
\[
\boxed{\int_{|y|>R_0}|W(s,y)|^3\,dy=\infty
\quad\text{for every }s\in I.}\tag{10}
\]
In particular, a positive-measure interval of similarity phases has profiles outside strong \(L^3(\mathbb R^3)\). The proof does not assert a uniform logarithmic rate for each individual phase; only the phase average has the explicit rate (7).
## 5. Uniform finite-radius thresholds on a compact phase interval

Choose a closed interval \(I_0\subset I\) with positive length. For every \(K>0\) and every \(s\in I_0\), (10) gives some finite radius \(R_s\) such that
\[
\|W(s)\|_{L^3(B_{R_s})}>K.
\]
For fixed \(R\), the map
\[
s\longmapsto \|W(s)\|_{L^3(B_R)}
\]
is continuous by smoothness on compact spatial sets. Hence the open sets
\[
U_R=\{s\in I_0:\|W(s)\|_{L^3(B_R)}>K\},
\]
with integer \(R\ge R_0\), form an increasing open cover of the compact set \(I_0\). A finite subcover and monotonicity in \(R\) yield one radius \(R_K<\infty\) such that
\[
\boxed{\inf_{s\in I_0}\|W(s)\|_{L^3(B_{R_K})}>K.}\tag{11}
\]
This compactness step converts phasewise non-integrability into a common finite-radius lower bound on a fixed phase interval.
## 6. Conditional transfer to the physical solution

Suppose a profile-to-solution stability theorem supplies a rescaled physical field \(V(s,y)\) such that
\[
u(t,x)=\tau^{-1/2}V\left(s,\frac{x}{\sqrt\tau}\right),
\qquad \tau=T-t=Te^{-s},
\]
and, for all sufficiently large \(s\),
\[
\|V(s)-W(s)\|_{L^6(\mathbb R^3)}\le C e^{-\kappa s},
\qquad \kappa>0.
\tag{12}
\]
This is an additional stability hypothesis, not proved here.

For each integer \(k\ge1\), use (11) with \(K=4k\) to choose \(R_k\) so that
\[
\inf_{s\in I_0}\|W(s)\|_{L^3(B_{R_k})}>4k.
\]
Hölder on \(B_{R_k}\) and (12) give
\[
\|V(s)-W(s)\|_{L^3(B_{R_k})}
\le |B_{R_k}|^{1/6}Ce^{-\kappa s}.
\]
Choose integers \(n_k\) increasing sufficiently rapidly that the right-hand side is at most \(k\) for every \(s\in I_0+n_kP\). Relative periodicity preserves the centered-ball \(L^3\) norm of \(W\), so
\[
\|V(s)\|_{L^3(B_{R_k})}\ge3k,
\qquad s\in I_0+n_kP.
\tag{13}
\]

The \(L^3\) norm is invariant under Navier–Stokes similarity scaling:
\[
\|u(t)\|_{L^3(B_{R_k\sqrt\tau})}
=\|V(s)\|_{L^3(B_{R_k})}.
\]
Each interval \(I_0+n_kP\) maps to a physical-time interval of positive measure. Taking the \(n_k\) separated makes these time intervals disjoint and accumulating at \(T\). Therefore
\[
\boxed{\operatorname*{ess\,sup}_{t<T}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty.}\tag{14}
\]

This supplies the missing non-\(L^3\) profile input to the endpoint-transfer route in LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md, and it does so without the weak-continuity assumption used there to create phase intervals. It remains conditional on the actual profile, the positive trace, and the physical profile-to-solution transfer estimate.
## 7. Relation to existing branches and proof obligations

- DSS_CRITICAL_L3_TAIL_OBSTRUCTION_20261205.md gives a sufficient upper-tail condition for strong-\(L^3\) integrability. Its non-integrable upper-envelope cases do not by themselves prove divergence. The positive-trace argument here supplies an actual lower-mass mechanism.
- NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md obtains endpoint failure from a nonzero weak-* blow-down tangent. The present result instead starts from the positive spherical trace and does not assume a nonzero tangent.
- LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md transfers a non-\(L^3\) profile phase to the physical solution. The phase-interval conclusion (10) and compactness bound (11) make its phase-persistence step quantitative and avoid a separate weak-continuity hypothesis.

The essential unresolved inputs are still substantial:

1. Verify the all-radii trace law \(S(r)=L+O(r^{-2})\) for the actual candidate profile.
2. Verify the separate argument that \(L>0\) applies to the exact profile predicate.
3. Establish the smooth-profile derivative and pressure bounds from the weak profile/certificate, if the construction initially supplies only a weak profile.
4. Obtain the actual numerical certificate and independently verify its interval enclosures.
5. Verify the profile-to-solution stability estimate (12) in the exact norms and on the exact time interval.

**Classification:** conditional analytic bridge from positive far-field trace to strong-\(L^3\) endpoint divergence. It is not a profile construction, certificate verification, or unconditional Navier–Stokes blow-up theorem.
