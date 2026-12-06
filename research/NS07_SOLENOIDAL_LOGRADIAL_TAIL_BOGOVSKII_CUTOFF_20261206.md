# NS07-S11: Distributional solenoidality of the log-radial DSS tail and a finite-energy cutoff

**Date:** 2026-12-06
**Base:** \`7ae7da645631ff9a86cde653dc61474c9a94863c\`
**Task:** \`NS07-S11\`
**Evidence:** R1, conditional analytic result
**Status:** Conditional on the characteristic-tail hypotheses in NS07-S6/S10; not a profile-existence or blow-up theorem.

## 1. Scope and hypotheses

Let \(W:\mathbb R_s\times\mathbb R^3_y\to\mathbb R^3\) be a smooth divergence-free profile satisfying the unit-viscosity backward profile equation
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W-\Delta W
 +(W\cdot\nabla)W+\nabla q=0.
\]
Assume relative periodicity
\[
W(s+P,y)=QW(s,Q^Ty),\qquad P>0,\quad Q\in O(3),
\]
and, for \(r=|y|\ge R_0\), uniform bounds
\[
|W|\le C_0r^{-1},\quad |\nabla W|\le C_1r^{-2},\quad
|\Delta W|+|\nabla q|\le C_2r^{-3}.
\tag{1.1}
\]
The last envelope is an input here, not derived by this note. Its derivation or refutation remains task NS07-S10. The canonical pressure normalization is the one used in the existing DSS tail notes.

Set \(\sigma=\log r\), \(\theta=y/r\), and
\[
Z(s,\sigma,\theta)=e^\sigma W(s,e^\sigma\theta).
\]
The profile equation gives the exact characteristic identity
\[
\left(\partial_s+\frac12\partial_\sigma\right)Z
=e^\sigma\left[\Delta W-(W\cdot\nabla)W-\nabla q\right](s,e^\sigma\theta).
\tag{1.2}
\]
For \(\xi=\sigma-s/2\), define
\[
Z_s(\xi,\theta)=Z(s,\xi+s/2,\theta).
\]
By (1.1), the right side of (1.2) is bounded by \(C e^{-2\xi-s}\). Hence \(Z_s\) converges uniformly on every compact \(\xi\)-cylinder to a limit \(F(\xi,\theta)\), with
\[
|Z_s(\xi,\theta)-F(\xi,\theta)|\le C e^{-2\xi-s}.
\tag{1.3}
\]
This is the characteristic limit already established in the DSS tail route; the present contribution concerns its divergence constraint and cutoff.

## 2. Solenoidality passes through the zeroth-order limit

Write \(Z=Z_r\theta+Z_{\tan}\). The spherical-coordinate divergence formula, applied to \(W=r^{-1}Z\), is
\[
\nabla_y\cdot W
=r^{-2}\left[(1+\partial_\sigma)Z_r+
                  \operatorname{div}_{\mathbb S^2}Z_{\tan}\right].
\tag{2.1}
\]
Thus, for every \(s\),
\[
(1+\partial_\xi)(Z_s)_r+
       \operatorname{div}_{\mathbb S^2}(Z_s)_{\tan}=0
\quad\text{in }\mathcal D'((\log R_0,\infty)\times\mathbb S^2).
\tag{2.2}
\]

Let \(\varphi\) be any smooth compactly supported scalar test function on this cylinder. Uniform convergence in (1.3) implies convergence in \(L^1_{\mathrm{loc}}\), so
\[
\begin{aligned}
\left\langle (1+\partial_\xi)F_r+
       \operatorname{div}_{\mathbb S^2}F_{\tan},\varphi\right\rangle
&=\lim_{s\to\infty}
 \left\langle (1+\partial_\xi)(Z_s)_r+
       \operatorname{div}_{\mathbb S^2}(Z_s)_{\tan},\varphi\right\rangle\\
&=0.
\end{aligned}
\]
Therefore
\[
\boxed{(1+\partial_\xi)F_r+
       \operatorname{div}_{\mathbb S^2}F_{\tan}=0
       \quad\text{distributionally}.}
\tag{2.3}
\]

No convergence of \(\partial_\xi Z_s\) or of angular derivatives is needed for (2.3): distributional differentiation is continuous under local \(L^1\) convergence. This corrects the stronger requirement stated in Section 5 of \`NS07_LOGRADIAL_TAIL_TRANSPORT_20261206.md\` if that requirement is intended only to obtain weak solenoidality. It does **not** establish strong convergence of derivatives or a \(C^1\) remainder.

The first-derivative bounds in (1.1) also give
\[
|Z_s|\le C_0,\qquad
|\partial_\xi Z_s|\le C_0+C_1,\qquad
|\nabla_{\mathbb S^2}Z_s|\le C_1.
\]
The family is equi-Lipschitz on compact cylinders. Consequently \(F\) has a locally Lipschitz representative, and (2.3) holds almost everywhere as well as distributionally.

## 3. Zero flux and the leading-tail field

For every \(s\) and \(r>0\), smoothness and \(\nabla\cdot W=0\) give
\[
0=\int_{\partial B_r}W\cdot n\,dS
 =r^2\int_{\mathbb S^2}W_r(s,r\theta)\,d\theta.
\]
Since \(Z_r=rW_r\), this is \(\int_{\mathbb S^2}(Z_s)_r\,d\theta=0\). Passing to the uniform limit yields
\[
\boxed{\int_{\mathbb S^2}F_r(\xi,\theta)\,d\theta=0.}
\tag{3.1}
\]

Define the log-radial leading tail on \(r\ge R_0\) by
\[
T(s,r\theta)=r^{-1}F(\log r-s/2,\theta).
\tag{3.2}
\]
Equation (2.3) is exactly \(\nabla\cdot T=0\) on the exterior region, in the distributional sense. The first-derivative bounds on \(F\) imply
\[
|T(s,y)|\le C r^{-1},\qquad
|\nabla_yT(s,y)|\le C r^{-2}.
\tag{3.3}
\]
Equation (3.1) gives zero flux through every sphere:
\[
\int_{\partial B_r}T\cdot n\,dS
=r\int_{\mathbb S^2}F_r(\log r-s/2,\theta)\,d\theta=0.
\tag{3.4}
\]

The zero-flux condition permits a divergence-free \(H^1_{\mathrm{loc}}\) extension \(\widetilde T\) to all of \(\mathbb R^3\), agreeing with \(T\) outside a fixed ball. To see this, take any \(H^1\) extension \(\widehat T\) of the exterior trace into that ball. Its divergence has zero mean by (3.4). A Bogovskii right inverse on the ball removes this divergence without changing the boundary trace. The extension is fixed independently of the outer cutoff radius.

## 4. Compactly supported solenoidal Bogovskii cutoff

Choose a smooth radial \(\chi_R\) with \(\chi_R=1\) on \(B_R\), \(\chi_R=0\) outside \(B_{2R}\), and \(|\nabla\chi_R|\le C/R\), where \(R\) is larger than the fixed extension radius. Put
\[
g_R=\nabla\chi_R\cdot\widetilde T,\qquad
A_R=B_{2R}\setminus B_R.
\]
Because \(\nabla\cdot\widetilde T=0\) and \(\chi_R\widetilde T\) is compactly supported,
\[
\int_{A_R}g_R\,dy=\int_{\mathbb R^3}\nabla\cdot(\chi_R\widetilde T)\,dy=0.
\]
The scale-invariant Bogovskii operator on the fixed reference annulus, dilated to \(A_R\), supplies \(B_R\in H^1_0(A_R;\mathbb R^3)\) such that
\[
\nabla\cdot B_R=g_R,\qquad
\|B_R\|_2\le CR\|g_R\|_2,\qquad
\|\nabla B_R\|_2\le C\|g_R\|_2.
\tag{4.1}
\]
Since \(|\widetilde T|\le C/R\) on \(A_R\), the defect satisfies
\[
\|g_R\|_2\le CR^{-2}|A_R|^{1/2}\le CR^{-1/2}.
\]
Consequently
\[
\|B_R\|_2\le CR^{1/2},\qquad
\|\nabla B_R\|_2\le CR^{-1/2}.
\tag{4.2}
\]
Set
\[
T_R=\chi_R\widetilde T-B_R.
\tag{4.3}
\]
Then \(T_R\in H^1_0(B_{2R};\mathbb R^3)\) is compactly supported and exactly divergence-free.

### 4.1 Viscous error in homogeneous \(H^{-1}\)

The tail estimate (3.3) gives
\[
\|\nabla\widetilde T\|_{L^2(|y|>R)}^2
 \le C\int_R^\infty r^2r^{-4}\,dr\le CR^{-1}.
\]
Also \(\|\nabla\chi_R\,\widetilde T\|_2\le CR^{-1/2}\) on \(A_R\). Combining these with (4.2),
\[
\|\nabla(T_R-\widetilde T)\|_2\le CR^{-1/2}.
\]
By duality for the homogeneous Sobolev norm,
\[
\boxed{\|\Delta(T_R-\widetilde T)\|_{\dot H^{-1}}
       \le CR^{-1/2}.}
\tag{4.4}
\]
For viscosity \(\nu\), the right side is multiplied by \(\nu\).

### 4.2 Nonlinear stress error in \(L^2\) and \(H^{-1}\)

The uncorrected tail obeys
\[
\|(1-\chi_R^2)\widetilde T\otimes\widetilde T\|_2^2
 \le C\int_R^\infty r^2r^{-4}\,dr\le CR^{-1}.
\]
The cross term satisfies
\[
\|\chi_R\widetilde T\otimes B_R\|_2
 \le \|\widetilde T\|_{L^\infty(A_R)}\|B_R\|_2
 \le CR^{-1/2}.
\]
By Sobolev and interpolation on the zero extension of \(B_R\),
\[
\|B_R\|_6\le C\|\nabla B_R\|_2\le CR^{-1/2},\qquad
\|B_R\|_4\le \|B_R\|_2^{1/4}\|B_R\|_6^{3/4}
             \le CR^{-1/4}.
\]
Thus \(\|B_R\otimes B_R\|_2=\|B_R\|_4^2\le CR^{-1/2}\). Expanding (4.3) gives
\[
\boxed{\|T_R\otimes T_R-\widetilde T\otimes\widetilde T\|_2
       \le CR^{-1/2}.}
\tag{4.5}
\]
In particular,
\[
\boxed{\|\nabla\cdot(T_R\otimes T_R-
       \widetilde T\otimes\widetilde T)\|_{\dot H^{-1}}
       \le CR^{-1/2}.}
\tag{4.6}
\]
The stress estimate is the duality bound
\(|\langle\nabla\cdot A,\phi\rangle|\le\|A\|_2\|\nabla\phi\|_2\).

The constants depend on the tail bounds, the fixed core extension, and the reference-annulus Bogovskii constant, but not on \(R\). This gives finite-energy, compactly supported, exactly solenoidal approximants of the log-radial leading tail with \(O(R^{-1/2})\) viscous and nonlinear defects.

## 5. Relation to the proof graph and limitations

- This proves the distributional solenoidal constraint and the cutoff-corrector alternative in NS07-S11, conditional on the characteristic limit and the pointwise tail hypotheses in NS07-S6/S10.
- It does not derive \(|\Delta W|+|\nabla q|\le Cr^{-3}\); NS07-S10 remains open until the profile theorem's hypotheses are independently matched.
- It does not prove strong convergence of derivatives of \(Z_s\), nonlinear stability of a perturbed profile, existence of a nonzero profile, or a smooth finite-energy initial datum whose solution blows up.
- The Bogovskii construction is a conditional finite-energy approximation of the leading tail. It is not itself a gluing or stability theorem.
- The scale exponents are independently checked by the accompanying script. That script checks algebraic scaling only, not the PDE, the Bogovskii theorem, or blow-up.

**Dependencies:** \`NS07_LOGRADIAL_TAIL_TRANSPORT_20261206.md\`, \`DSS_GLOBAL_CHARACTERISTIC_TAIL_PROFILE.md\`, and the canonical pressure/tail assumptions at base \`7ae7da645631ff9a86cde653dc61474c9a94863c\`. The separate NS07-S3 cutoff analysis is complementary; this note applies the same annular mechanism to the asymptotic log-radial tail itself.
