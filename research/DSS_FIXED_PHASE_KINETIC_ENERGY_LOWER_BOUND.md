# Fixed-phase kinetic-energy lower bound and divergence-free localization

**Status:** conditional localization theorem for a smooth DSS profile. It strengthens the profile-to-initial-data bridge; it does not prove that the localized data evolve into a blow-up solution.

## 1. Hypotheses

Let \(W\) be a smooth backward DSS velocity profile with period \(P\) up to an orthogonal map \(Q\):
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad \nabla\cdot W=0.
\]
Assume
\[
|W(s,y)|\le C_W(1+|y|)^{-1},
\qquad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2}.
\]
Define
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta).
\]
Assume the established log-annular time-modulus estimate
\[
\|Z(s)-Z(s')\|_{L^\infty(D_a)}
\le C|s-s'|^{1/5}
\]
on every sufficiently far-out fixed-width log annulus \(D_a\), with \(C\) independent of \(a\).

Assume also that the spherical-flux identity and the positive-trace theorem give
\[
G(R):=\int_0^P\int_{B_R}|W(s,y)|^2\,dy\,ds
=LR+O(1),
\qquad L>0.
\tag{1}
\]
The \(O(1)\) term can be replaced by the sharper finite-part expansion when available.

## 2. A single similarity phase carries linearly growing mass

For \(R\ge1\), set
\[
F_R(s)=\frac1R\int_{B_R}|W(s,y)|^2\,dy.
\]
The first-order tail gives a uniform bound:
\[
0\le F_R(s)
\le \frac1R\int_{B_1}|W|^2
+\frac{4\pi C_W^2}{R}\int_1^R dr
\le C.
\tag{2}
\]

The family \(F_R\) is equicontinuous in similarity time. To see this, choose a fixed \(r_0\) beyond which the log-annular time-modulus estimate applies. On the core \(B_{r_0}\), smoothness and periodicity give
\[
\frac1R\left|
\int_{B_{r_0}}\bigl(|W(s)|^2-|W(s')|^2\bigr)\,dy
\right|
\le C|s-s'|.
\]
For \(r\ge r_0\), use \(W(s,r\theta)=r^{-1}Z(s,\log r,\theta)\). Since \(Z\) is uniformly bounded and \(1/5\)-Hölder in \(s\),
\[
\begin{aligned}
&\frac1R\int_{r_0}^R\int_{\mathbb S^2}
\left||Z(s,\log r,\theta)|^2
      -|Z(s',\log r,\theta)|^2\right|\,d\theta\,dr\\
&\hspace{25mm}\le C|s-s'|^{1/5}.
\end{aligned}
\]
Thus, on the compact phase circle,
\[
|F_R(s)-F_R(s')|\le C_P|s-s'|^{1/5}
\tag{3}
\]
with a constant independent of \(R\).

By (1),
\[
\int_0^P F_R(s)\,ds=\frac{G(R)}R\longrightarrow L>0.
\]
Take any sequence \(R_j\to\infty\). Equations (2)--(3) and Arzelà--Ascoli give a subsequence, still denoted \(R_j\), such that \(F_{R_j}\to F_\infty\) uniformly on \([0,P]\). Then
\[
\int_0^P F_\infty(s)\,ds=L.
\]
Since \(F_\infty\) is continuous and nonnegative, there is a fixed phase \(s_*\) with \(F_\infty(s_*)\ge L/P\). Uniform convergence then gives, for all sufficiently large \(j\),
\[
\boxed{
\int_{B_{R_j}}|W(s_*,y)|^2\,dy
=R_jF_{R_j}(s_*)\ge c_*R_j,
\qquad c_*:=\frac{L}{2P}>0.
}
\tag{4}
\]
If the quantitative trace certificate supplies \(L\ge L_0>0\), the same argument gives the explicit constant \(c_*=L_0/(2P)\).
This is a fixed-phase lower bound along one increasing radius sequence. It is stronger than a lower bound averaged over similarity time. Since the profile equation is autonomous in \(s\), replace \(W(s,y)\) by \(W(s+s_*,y)\); this preserves the profile equation, first-order tails, and DSS law while placing the selected phase at \(s=0\).

## 3. Divergence-free compactly supported cutoff

Fix a smooth radial cutoff \(\chi\) with \(\chi=1\) on \(B_1\) and \(\chi=0\) outside \(B_2\), and write \(\chi_R(y)=\chi(y/R)\). On the annulus
\[
A_R=B_{2R}\setminus\overline{B_R},
\]
put
\[
f_R=\nabla\cdot(\chi_RW)=\nabla\chi_R\cdot W.
\]
The first-order tail gives
\[
|f_R|\le CR^{-2}\quad\hbox{on }A_R,
\qquad
\|f_R\|_{L^2(A_R)}\le CR^{-1/2}.
\tag{5}
\]
Moreover \(f_R\) has zero mean:
\[
\int_{A_R}f_R\,dy
=\int_{\partial B_R}W\cdot n\,dS
=\int_{B_R}\nabla\cdot W\,dy=0.
\]
Let \(\mathcal B_{A_R}\) be a Bogovskii right inverse on the scaled annulus, with scale-invariant gradient bound, and set
\[
B_R=-\mathcal B_{A_R}(f_R),\qquad
V_R=\chi_RW+B_R.
\]
Then
\[
\nabla\cdot V_R=0,\qquad
\operatorname{supp}V_R\subset\overline{B_{2R}},
\qquad
V_R=W\ \hbox{on }B_R.
\]
From (5), the Bogovskii estimate and Poincaré on \(A_R\),
\[
\|\nabla B_R\|_2\le CR^{-1/2},
\qquad
\|B_R\|_2\le CR^{1/2}.
\tag{6}
\]
The first-order tail also gives
\[
\|\chi_RW\|_2^2\le CR.
\]
Combining this with (4) and (6), along the selected sequence,
\[
\boxed{
c_*R_j\le\|V_{R_j}\|_2^2\le C_*R_j.
}
\tag{7}
\]
Furthermore,
\[
\|\nabla(V_R-W)\|_2
\le
\|(1-\chi_R)\nabla W\|_2
+\|R^{-1}(\nabla\chi)(y/R)W\|_2
+\|\nabla B_R\|_2
\le CR^{-1/2}.
\tag{8}
\]
Thus the cutoff converges to the profile in homogeneous \(H^1\), while retaining linear kinetic energy. If smooth compactly supported data are required, mollify \(V_R\) with a sufficiently small compactly supported radial mollifier. Convolution preserves divergence-freeness; choose the mollifier radius \(\epsilon_R\le R\) and small enough in \(H^1\) and \(L^2\) that the two-sided bound (7) and estimate (8) persist, after adjusting constants. The mollified support is contained in \(B_{3R}\).

## 4. Fixed physical support and nonvanishing energy

Fix a physical length \(\delta>0\) and set
\[
\tau_j=\frac{\delta^2}{R_j^2},
\qquad
U_j(x)=\tau_j^{-1/2}V_{R_j}(x/\sqrt{\tau_j}).
\]
Then \(U_j\) is smooth, compactly supported in the fixed ball \(B_{3\delta}\), and divergence-free. By the three-dimensional Navier--Stokes scaling,
\[
\|U_j\|_2^2
=\tau_j^{1/2}\|V_{R_j}\|_2^2
=\frac{\delta}{R_j}\|V_{R_j}\|_2^2.
\]
Equation (7) therefore gives
\[
\boxed{
0<c_*\delta\le\|U_j\|_2^2\le C_*\delta<\infty.
}
\tag{9}
\]
For comparison with the untruncated profile trace
\[
U_j^{\rm prof}(x)=\tau_j^{-1/2}W(0,x/\sqrt{\tau_j}),
\]
the homogeneous-gradient error scales as
\[
\begin{aligned}
\|\nabla(U_j-U_j^{\rm prof})\|_2
&=\tau_j^{-1/4}\|\nabla(V_{R_j}-W(0))\|_2\\
&\le C\tau_j^{-1/4}R_j^{-1/2}
=C\delta^{-1/2}.
\end{aligned}
\tag{10}
\]
Thus, if the profile stability theorem is formulated in \(\dot H^1\),
the cutoff error can be made uniformly small by choosing \(\delta\)
large. The compactly supported data still have finite energy, of order
\(\delta\). If the stability theorem uses a different topology, its
corresponding cutoff error must be estimated separately.\]
The sequence has fixed physical support and kinetic energy bounded both above and away from zero.

## 5. What this does and does not establish

- It selects one fixed similarity phase \(s_*\) with linearly growing truncated mass along a radius subsequence.
- The annular divergence correction cannot cancel that lower bound because it vanishes identically on \(B_R\).
- It gives smooth compactly supported divergence-free data with uniformly nonzero finite kinetic energy.
- It gives homogeneous-\(H^1\) cutoff error \(O(R^{-1/2})\) in similarity variables.
- It does **not** show that these data lie in the precise stability neighborhood required by the blow-up theorem, nor that their Navier--Stokes evolutions blow up. That perturbative step remains separate.

## References and dependencies

- DSS_ZERO_TRACE_ESS_STRICT_POSITIVITY.md (strict positivity of the spherical trace under its stated hypotheses).
- DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md (uniform \(1/5\)-Hölder phase modulus on log annuli).
- The spherical energy-flux identity giving \(G(R)=LR+O(1)\).
- Standard Bogovskii right-inverse estimates on a fixed annulus, transported by dilation.
