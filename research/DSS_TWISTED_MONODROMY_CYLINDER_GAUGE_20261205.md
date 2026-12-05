# Twisted-monodromy cylinder gauge for rotational DSS tails

**Date:** 2026-12-05  
**Classification:** exact bounded inverse and vector-potential construction for \(Q\in SO(3)\).  
**Relation:** extends the untwisted log-periodic cylinder gauge and fixed-physical cutoff from the preceding DSS research note to rotationally twisted DSS monodromy.

## 1. Rotational monodromy as a unitary boundary condition

Let \(Q\in SO(3)\), let \(L>0\) be the logarithmic-radius period, and suppose the leading DSS coefficient obeys
\[
G(\xi-L,\omega)=QG(\xi,Q^{-1}\omega).
\]
Equivalently,
\[
G(\xi+L,\omega)=\mathcal M_Q^{(1)}G(\xi,\omega).
\tag{1}
\]
Use the scalar and vector representations
\[
(\mathcal M_Q^{(0)}h)(\omega)=h(Q\omega),\qquad
(\mathcal M_Q^{(1)}f)(\omega)=Q^{-1}f(Q\omega).
\]
Both are isometries on angular \(L^2\) and \(L^\infty\); the vector representation preserves tangent fields. For \(Q\in SO(3)\),
\[
\mathcal M_Q^{(1)}(\omega\times f)=\omega\times\mathcal M_Q^{(1)}f,
\quad
\operatorname{div}_{S^2}(\mathcal M_Q^{(1)}f)
=\mathcal M_Q^{(0)}\operatorname{div}_{S^2}f,
\]
and the analogous intertwining holds for surface curl. This distinction matters because divergence maps tangent vector fields to scalars.
The same monodromy condition is imposed on each coefficient \(F_n\) in the odd-power tail hierarchy.

## 2. Inverting \(c+\partial_\xi\) with twisted monodromy

For \(c\ne0\), define
\[
\boxed{
(\mathcal T_{c,L,Q}f)(\xi)=
(\mathcal M_Q-e^{-cL}I)^{-1}
\int_\xi^{\xi+L}e^{-c(\xi+L-\eta)}f(\eta)\,d\eta.
}
\tag{3}
\]
The inverse exists: \(\mathcal M_Q\) is unitary, whereas \(e^{-cL}\) is positive real with modulus different from one. In particular,
\[
\|(\mathcal M_Q-e^{-cL}I)^{-1}\|
\leq |1-e^{-cL}|^{-1}.
\]
Differentiating the integral \(I(\xi)\) in (3), using
\(f(\xi+L)=\mathcal Mf(\xi)\), gives
\[
I'=(\mathcal M-e^{-cL}I)f-cI.
\]
It follows that
\[
(c+\partial_\xi)\mathcal T_{c,L,Q}f=f,\qquad
(\mathcal T_{c,L,\mathcal M}f)(\xi+L)
=\mathcal M(\mathcal T_{c,L,\mathcal M}f)(\xi).
\tag{4}
\]
The integral kernel has absolute mass
\[
\int_0^L e^{-c(L-t)}\,dt
=\frac{|1-e^{-cL}|}{|c|}.
\]
Combining this with the resolvent bound yields the sharp scalar-kernel estimate
\[
\boxed{\|\mathcal T_{c,L,\mathcal M}f\|_\infty
\leq |c|^{-1}\|f\|_\infty.}
\tag{5}
\]
The same estimate holds in angular \(L^2\). In a monodromy eigenspace with eigenvalue \(e^{i\varphi}\), the allowed frequencies satisfy \(e^{ikL}=e^{i\varphi}\), and the multiplier is \((c+ik)^{-1}\).

## 3. Twisted radial-gauge potential for every odd-power coefficient

Let
\[
W_n(s,y)=r^{-1-2n}F_n(s,\xi,\omega),\qquad
c_n=1-2n.
\]
The divergence-free condition is
\[
(c_n+\partial_\xi)F_{n,r}
+\operatorname{div}_{S^2}F_{n,T}=0.
\tag{6}
\]
Since \(c_n\ne0\) for every integer \(n\geq0\), define a tangential field
\[
B_{n,r}=0,\qquad
\boxed{B_{n,T}
=-\mathcal T_{c_n,L,Q}(\omega\times F_{n,T}),\qquad
A_n=r^{-2n}B_n.}
\tag{7}
\]
The twisted inverse commutes with the angular operators by (2). The spherical curl identities give
\[
(\nabla\times A_n)_T
=r^{-1-2n}F_{n,T},
\]
and
\[
(\nabla\times A_n)_r
=-r^{-1-2n}\mathcal T_{c_n,L,\mathcal M_Q^{(0)}}
  \operatorname{div}_{S^2}F_{n,T}
=r^{-1-2n}F_{n,r},
\]
where (6) was used. Therefore
\[
\boxed{\nabla\times A_n=W_n.}
\tag{8}
\]
The potential has the same twisted monodromy as its coefficient and obeys
\[
\|B_{n,T}\|_\infty
\leq(2n-1)^{-1}\|F_{n,T}\|_\infty
\quad(n\geq1).
\]
It is unique in the twisted radial gauge \(B_{n,r}=0\): a curl-free difference would solve
\((c_n+\partial_\xi)B_T=0\), and its monodromy would require an eigenvalue of \(\mathcal M_Q\) to have modulus \(e^{-c_nL}\ne1\).
## 4. Exact transport cancellation survives the twist

Use
\[
\xi=\log r-s/2,\qquad
\mathscr S V=\partial_sV+\tfrac12(y\cdot\nabla V+V),\qquad
\mathscr T A=\partial_sA+\tfrac12y\cdot\nabla A.
\]
For \(F_n,B_n\) expressed at fixed \(\xi\), the chain rule gives
\[
\mathscr S W_n=r^{-1-2n}(\partial_s-n)F_n,\qquad
\mathscr T A_n=r^{-2n}(\partial_s-n)B_n.
\tag{9}
\]
The leading coefficient \(F_0=G(\xi,\omega)\), with no separate \(s\)-dependence, therefore satisfies
\[
\mathscr S W_0=0,\qquad \mathscr T A_0=0.
\]
The twist is a boundary condition in \(\xi\); it does not alter these local transport identities.

For a fixed physical radius \(L_{\rm phys}\), set
\[
R(s)=L_{\rm phys}e^{s/2},\qquad
\chi_R(y,s)=\chi(r/R(s)).
\]
Then \(\mathscr T\chi_R=0\). With \(A_0\) from (7),
\[
U_{0,R}=\nabla\times(\chi_R A_0)
\]
is divergence-free, equals \(W_0\) for \(r\leq R\), vanishes for \(r\geq2R\), and obeys
\[
\boxed{\mathscr S U_{0,R}=0.}
\tag{10}
\]
Thus rotational monodromy does not reintroduce a leading cutoff-drift defect.

For a bounded first subleading coefficient \(F_1(s,\xi,\omega)\), (9) gives
\(\mathscr S W_1=O(r^{-3})\) and \(\mathscr T A_1=O(r^{-2})\). The exact product identity
\[
\mathscr S U_R-\mathscr S W
=(\chi_R-1)\mathscr S W+\nabla\chi_R\times\mathscr T A
\tag{11}
\]
then gives the same \(O(R^{-3/2})\) \(L^2\) drift defect as in the untwisted case. Rotation preserves the angular norms, so the constants do not acquire a monodromy-condition-number loss.

## 5. Consequence for the cutoff residual

The twisted potential has the same bounds as the untwisted potential:
\[
|A_0|=O(1),\quad |\nabla A_0|=O(r^{-1}),\quad
|W_0|=O(r^{-1}),\quad|\nabla W_0|=O(r^{-2}).
\]
The pressure-gradient estimate from PR #745 therefore applies unchanged. With the corresponding higher-derivative bounds and a full profile satisfying the same Leray-normalized similarity equation, the pressure, diffusion, nonlinear, and first-subleading drift defects each have \(L^2\) size \(O(R^{-3/2})\). This extends the conditional full-profile residual construction to rotationally twisted DSS tails with \(Q\in SO(3)\).

## 6. Exact finite-dimensional regression

For a quarter-turn \(Q\) about the third axis, the induced action on constant vector fields is the rational orthogonal matrix \(M=Q^{-1}\). The matrices \(M-qI\) are exactly invertible for \(q=1/2\) and \(q=2\), representing \(q=e^{-cL}\) on either side of one. Their inverse norms attain the bound \(1/|1-q|\). A separate rational cross-product identity checks (2). These are finite-dimensional regressions of the unitary-resolvent and rotation-covariance steps; the proof for the full angular function space is given above.

## 7. Scope and remaining obligations

- This covers proper rotations \(Q\in SO(3)\). Orientation-reversing orthogonal monodromy would require an orientation-line adjustment and is not claimed.
- The coefficient hierarchy, smoothness, bounded derivatives, and full profile equation remain hypotheses. The construction does not prove they hold for a candidate profile.
- No inner-core regularization, stability theorem, smooth finite-energy initial-data construction, or blow-up theorem is supplied.
- The result removes the \(Q=I\) restriction from the periodic cylinder-gauge cutoff at the level of vector-potential and transport identities.

## 8. Reproducibility

Run:

    python3 -B research/check_dss_twisted_monodromy_cylinder_gauge.py
    python3 -B research/test_dss_twisted_monodromy_cylinder_gauge.py

The exact-rational tests verify the quarter-turn monodromy resolvent, its norm bound, rotation/cross-product covariance, and the twisted cutoff's transport scaling. The infinite-dimensional inverse and curl identities are proved analytically above.
