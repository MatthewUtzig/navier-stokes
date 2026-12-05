# CKN exterior derivative decay from the DSS profile velocity bound

**Date:** 2026-12-05
**Status:** conditional regularity lemma with an explicit pressure split. This is not a profile-existence result or a blow-up theorem.
**Purpose:** make the paper's interior-estimate step explicit and close the spatial-tail hypotheses needed by the cap-free spectral-alignment moments.

## 1. Statement and hypotheses

Let \(W(s,y)\) be a smooth, divergence-free solution of the backward self-similar Navier–Stokes profile equation on \(\mathbb R\times\mathbb R^3\), with period \(P>0\) up to an orthogonal map \(\mathsf O\in O(3)\):
\[
W(s+P,y)=\mathsf O W(s,\mathsf O^{-1}y).
\]
Assume the uniform profile envelope
\[
|W(s,y)|\leq \frac{C_0}{1+|y|}.
\tag{1}
\]
Let \(T>0\), \(\tau=T-t\), \(s=-\log\tau\), and \(y=x/\sqrt{\tau}\). Suppose the associated physical field
\[
u(x,t)=\tau^{-1/2}W(s,y)
\]
is a smooth finite-energy solution on \(0\leq t<T\), hence a suitable weak solution on every compact subcylinder of \((0,T)\). Assume its pressure is the canonical whole-space Riesz pressure
\[
p=R_iR_j(u_i u_j)
\]
up to a function of time. Equivalently, it is enough that the profile pressure is the canonical pressure up to a spatial constant; a non-decaying harmonic pressure gradient is excluded.

Then, for every integer \(k\geq1\), there is a constant \(C_k\), depending only on \(C_0,\nu,k\) and the universal regularity constants, such that
\[
\boxed{
|\nabla_y^k W(s,y)|\leq C_k |y|^{-k-1}
\qquad (|y|\geq1),
}
\tag{2}
\]
uniformly in \(s\). On the compact region \(|y|\leq1\), smoothness supplies the corresponding bounded derivative estimates. In particular, (2) gives the \(k=1,2\) decay bounds required by the formal profile hypothesis.

The proof uses only (1), the canonical pressure, suitability, and relative DSS periodicity. It does not require a two-term asymptotic expansion \(W=U_0+O(|y|^{-\beta})\), \(\beta>1\), or a separate pressure-moment cancellation.

## 2. Physical velocity envelope

From (1),
\[
|u(x,t)|
\leq \frac{C_0\tau^{-1/2}}{1+|x|/\sqrt{\tau}}
=\frac{C_0}{|x|+\sqrt{\tau}}.
\tag{3}
\]
Fix a time \(t_0<T\), put \(\tau_0=T-t_0\), choose \(x_0\ne0\), and write \(R=|x_0|\). Let \(0<\eta\leq1/8\) and \(r=\eta R\). For every \(x\in B_{4r}(x_0)\),
\[
|x|\geq R-4r\geq R/2,
\qquad
|u(x,t)|\leq 2C_0/R
\tag{4}
\]
throughout the backward cylinder \(Q_r^-(x_0,t_0)=B_r(x_0)\times(t_0-r^2,t_0)\).

## 3. Local/far pressure decomposition

Choose a smooth cutoff \(\chi\) equal to one on \(B_{2r}(x_0)\), supported in \(B_{4r}(x_0)\), and bounded by one. Write
\[
p_{\rm loc}=R_iR_j(\chi u_i u_j),
\qquad
p_{\rm far}=R_iR_j((1-\chi)u_i u_j).
\]
The local Calderón–Zygmund estimate and (4) give
\[
\begin{aligned}
\|p_{\rm loc}\|_{L^{3/2}(\mathbb R^3)}
&\leq C_{\rm CZ}\|\chi u\otimes u\|_{L^{3/2}(\mathbb R^3)}\\
&\leq C C_0^2 R^{-2}|B_{4r}|^{2/3}
\leq C C_0^2 r^2/R^2.
\end{aligned}
\tag{5}
\]
Consequently,
\[
\|p_{\rm loc}-(p_{\rm loc})_{B_r}\|_{L^{3/2}(B_r)}
\leq C C_0^2 r^2/R^2.
\tag{6}
\]

The far pressure is harmonic on \(B_{2r}(x_0)\). The derivative of the double-Riesz kernel obeys
\[
|\nabla K_{ij}(z)|\leq C|z|^{-4},\qquad z\ne0.
\]
Thus, for \(x\in B_r(x_0)\),
\[
|\nabla p_{\rm far}(x,t)|
\leq C\int_{|y-x_0|\geq2r}
\frac{|u(y,t)|^2}{|x-y|^4}\,dy.
\tag{7}
\]
Split the integral into three regions.

### 3.1 Near the spatial origin: \(|y|\leq R/2\)

Since \(r\leq R/8\), \(|x-y|\geq R/2-r\geq3R/8\). By (3),
\[
\int_{|y|\leq R/2}|u(y,t)|^2\,dy
\leq4\pi C_0^2\int_0^{R/2}\frac{\rho^2}{(\rho+\sqrt{\tau})^2}\,d\rho
\leq2\pi C_0^2R.
\]
The contribution to (7) is therefore at most \(C C_0^2R^{-3}\).

### 3.2 The annulus: \(R/2<|y|<2R\)

Here \(|u(y,t)|\leq2C_0/R\). Since \(1-\chi\) vanishes on \(B_{2r}(x_0)\), the far support and \(x\in B_r(x_0)\) imply \(|x-y|\geq r\). Hence
\[
\int_{|x-y|\geq r}|x-y|^{-4}\,dy
=4\pi\int_r^\infty \rho^{-2}\,d\rho
=\frac{4\pi}{r}.
\]
This region contributes at most \(C C_0^2/(R^2r)\).

### 3.3 The exterior: \(|y|\geq2R\)

For \(x\in B_r(x_0)\), \(|x|\leq9R/8\), and thus
\[
|x-y|\geq |y|-9R/8\geq(7/16)|y|.
\]
Also \(|u(y,t)|\leq C_0/|y|\). The contribution is bounded by
\[
C C_0^2\int_{2R}^\infty \rho^2\rho^{-6}\,d\rho
\leq C C_0^2R^{-3}.
\]

Combining the three regions and using \(r\leq R\),
\[
\sup_{x\in B_r(x_0)}|\nabla p_{\rm far}(x,t)|
\leq \frac{C C_0^2}{R^2r}.
\tag{8}
\]
Because \(p_{\rm far}\) is harmonic on \(B_{2r}\), (8) yields
\[
\|p_{\rm far}-(p_{\rm far})_{B_r}\|_{L^{3/2}(B_r)}
\leq C C_0^2r^2/R^2.
\tag{9}
\]
Equations (6) and (9) give the pressure-oscillation estimate
\[
\boxed{
\|p-(p)_{B_r}\|_{L^{3/2}(B_r)}
\leq C C_0^2r^2/R^2,
}
\tag{10}
\]
uniformly for \(t\in(t_0-r^2,t_0)\). A time-dependent pressure gauge disappears after subtracting the spatial average.

## 4. CKN smallness

By (4),
\[
\iint_{Q_r^-}|u|^3\leq C C_0^3r^5/R^3.
\]
Raising (10) to the power \(3/2\) and integrating over the time interval of length \(r^2\) gives the same bound for the pressure term. Therefore
\[
\boxed{
\frac1{r^2}\iint_{Q_r^-}
\left(|u|^3+|p-(p)_{B_r}|^{3/2}\right)
\leq C C_0^3(r/R)^3
=C C_0^3\eta^3.
}
\tag{11}
\]
Choose \(\eta\leq1/8\) so small that the right-hand side is below the Caffarelli–Kohn–Nirenberg epsilon-regularity threshold (after the standard viscosity normalization; constants may depend on \(\nu\)). The CKN criterion gives regularity in a smaller cylinder. Since the constructed solution is smooth for \(t<T\), standard interior parabolic estimates then give, for every \(k\geq1\),
\[
|\nabla_x^k u(x_0,t_0)|\leq C_k r^{-k-1}
=C_k\eta^{-k-1}R^{-k-1}.
\tag{12}
\]
The constants are uniform in \(x_0\ne0\) and \(t_0<T\).

## 5. Relative periodicity and rescaling back

The isometry in the DSS relation must be handled explicitly. Iterating
\[
W(s+P,y)=\mathsf O W(s,\mathsf O^{-1}y)
\]
gives
\[
W(s+nP,\mathsf O^ny)=\mathsf O^nW(s,y),
\]
and, for every \(k\), the \(k\)-th derivative tensors at these two points differ only by orthogonal actions on their indices. Their Euclidean tensor norms are equal.

Fix \(s\) and \(|y|\geq1\). Set
\[
\tau_n=e^{-(s+nP)},\quad t_n=T-\tau_n,\quad
x_n=\sqrt{\tau_n}\,\mathsf O^ny,\quad
R_n=|x_n|=\sqrt{\tau_n}|y|,\quad r_n=\eta R_n.
\]
As \(n\to\infty\), \(t_n\to T\) and \(r_n^2=\eta^2\tau_n|y|^2\to0\), so \(Q_{r_n}^-(x_n,t_n)\subset(0,T)\) for all sufficiently large \(n\). Apply (12) at \((x_n,t_n)\). The similarity transformation gives
\[
|\nabla_y^k W(s+nP,\mathsf O^ny)|
=\tau_n^{(k+1)/2}|\nabla_x^k u(x_n,t_n)|
\leq C_k\eta^{-k-1}|y|^{-k-1}.
\]
Relative periodicity and orthogonality identify the left-hand side with
\(|\nabla_y^kW(s,y)|\). This proves (2), uniformly in the phase \(s\).

## 6. Consequences for global DSS moment tails

For \(r=|y|\geq1\), (1) and (2) imply
\[
|S|+|\Omega|\leq Cr^{-2},\qquad
|\nabla\Omega|\leq Cr^{-3}.
\]
Over one finite DSS period, the following tails are therefore integrable:
\[
\begin{array}{c|c}
\text{observable} & \text{tail outside }|y|>L\\ \hline
B=\iint|\Omega|^2 & O(L^{-1})\\
A=\iint|\nabla\Omega|^2 & O(L^{-3})\\
C=\iint|S\Omega|^2 & O(L^{-5})\\
D=\iint\delta,\quad
\delta=\lambda_1|\Omega|^2-\Omega\cdot S\Omega & O(L^{-3})\\
E=\iint_{\{|\Omega|>0\}}\delta^2/|\Omega|^2 & O(L^{-5})
\end{array}
\]
Indeed, \(\delta\leq(\lambda_1-\lambda_3)|\Omega|^2\leq C r^{-6}\), while
\(\delta^2/|\Omega|^2\leq(\lambda_1-\lambda_3)^2|\Omega|^2\leq C r^{-8}\). These rates supply explicit spatial-tail budgets for the cap-free spectral-alignment moment bound.

## 7. Scope and proof obligations

- The result is conditional on the profile velocity envelope (1), the existence of the associated smooth finite-energy solution, and the canonical pressure normalization.
- The pressure gauge may depend on time, but a spatially non-decaying harmonic pressure gradient is excluded. The profile pressure must agree with the canonical Riesz representative up to a spatial constant.
- The CKN epsilon-regularity theorem and standard smooth interior estimates are invoked as established PDE results; this note does not re-prove them.
- The proof applies to the whole-space profile. It is not a torus spatial-tail estimate.
- It establishes derivative decay and moment integrability, not existence of a nonzero profile, the missing numerical certificate, profile stability, or finite-time blow-up.

**Research value:** this makes the derivative/tail step explicit from the single \(O((1+|y|)^{-1})\) profile envelope. It replaces the earlier proof programme that sought a two-term velocity asymptotic solely to control the pressure tail. It can be used to audit the paper's interior-estimate claim and to close the spatial truncation budgets for \(B,A,C,D,E\), provided the stated pressure normalization is verified.
