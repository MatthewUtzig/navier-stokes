# Homogeneous-Sobolev closure of the strain stretching estimate

**Date:** 2026-12-05

**Status:** rigorous functional-space lemma and explicit admissible constant; the profile consequence remains conditional and is not a blow-up theorem.

## 1. Statement

Let \(W:\mathbb R^3\to\mathbb R^3\) be real-valued and divergence-free, with
\[
\nabla W\in L^2(\mathbb R^3),\qquad \nabla^2W\in L^2(\mathbb R^3).
\]
Equivalently, work in the homogeneous class \(\dot H^1\cap\dot H^2\), modulo additive constants. Set
\[
A=\nabla W,\quad S=\tfrac12(A+A^T),\quad
\Omega=\tfrac12(A-A^T),\quad \omega=\nabla\times W.
\]
Then \(A\in H^1\), hence \(A,S,\omega\in L^2\cap L^3\), and all cubic integrals below are absolutely convergent. The following identities hold:
\[
\|S\|_2^2=\tfrac12\|\nabla W\|_2^2,\qquad
\|\nabla S\|_2^2=\tfrac12\|\Delta W\|_2^2,
\]
\[
\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dx
=-\tfrac34\int_{\mathbb R^3}\omega\cdot S\omega\,dx,
\]
and, with \(N(W)=\int\operatorname{tr}(A^TA^2)\,dx\),
\[
N(W)=\tfrac43\int\operatorname{tr}(S^3)\,dx
=-\int\omega\cdot S\omega\,dx.
\]

This replaces an informal “sufficient decay” requirement for the Betchov identity and the two strain norm equivalences by a precise homogeneous-Sobolev hypothesis. It does **not** supply the separate similarity-time enstrophy identity or its periodic-time boundary conditions.

## 2. Integrability and density

Since \(A=\nabla W\in L^2\) and \(\nabla A=\nabla^2W\in L^2\), each component of \(A\) lies in \(H^1(\mathbb R^3)\). Sobolev embedding gives \(A\in L^6\), and interpolation gives \(A\in L^3\). Thus the cubic expressions \(\operatorname{tr}(A^3)\), \(\operatorname{tr}(S^3)\), and \(\omega\cdot S\omega\) lie in \(L^1\).

Divergence-free Schwartz fields are dense in this homogeneous class: in Fourier variables, first truncate to annuli \(0<\epsilon<|\xi|<R\), approximate the truncated data by smooth compactly supported data in the plane \(\xi^\perp\), and take inverse Fourier transforms. The resulting approximants are divergence-free Schwartz fields and converge in both \(\|\nabla W\|_2\) and \(\|\nabla^2W\|_2\). The \(H^1\)-to-\(L^3\) interpolation estimate for \(\nabla W\) gives convergence of the cubic integrals. It is therefore enough to prove the identities for divergence-free Schwartz fields.

## 3. Integrated Betchov identity

For a divergence-free Schwartz field, let
\[
I=\int \partial_jW_i\,\partial_kW_j\,\partial_iW_k\,dx
=\int\operatorname{tr}(A^3)\,dx.
\]
Integrating by parts in \(x_j\) and using \(\partial_j\partial_kW_j=0\),
\[
I=-\int W_i\,\partial_kW_j\,\partial_i\partial_jW_k\,dx.
\]
Commute derivatives and expand the derivative of the product:
\[
I=-\int W_i\partial_i(\partial_kW_j\,\partial_jW_k)\,dx
+\int W_i(\partial_i\partial_kW_j)\partial_jW_k\,dx.
\]
The first integral vanishes because \(\nabla\cdot W=0\). Integrating the second in \(x_k\), its term containing \(\partial_k\partial_jW_k=\partial_j\nabla\cdot W\) vanishes, leaving
\[
I=-\int \partial_kW_i\,\partial_iW_j\,\partial_jW_k\,dx=-I,
\]
where the final equality is a cyclic relabeling of the three indices. Hence
\[
\int\operatorname{tr}(A^3)\,dx=0.
\]

Pointwise, \(\Omega^2=\tfrac14(\omega\otimes\omega-|\omega|^2I)\). Since \(S\) is symmetric and trace-free,
\[
\operatorname{tr}(A^3)=\operatorname{tr}(S^3)+3\operatorname{tr}(S\Omega^2)
=\operatorname{tr}(S^3)+\tfrac34\omega\cdot S\omega.
\]
Integrating and using the preceding zero integral proves
\[
\int\operatorname{tr}(S^3)=-\tfrac34\int\omega\cdot S\omega.
\]
The pointwise expansion
\[
\operatorname{tr}(A^TA^2)=\operatorname{tr}(S^3)-\tfrac14\omega\cdot S\omega
\]
then gives \(N(W)=\tfrac43\int\operatorname{tr}(S^3)=-\int\omega\cdot S\omega\). Density extends these identities to the stated homogeneous class.

## 4. Strain norm equivalences

For divergence-free \(W\), \(\xi\cdot\widehat W(\xi)=0\) and
\[
\widehat S(\xi)=\tfrac i2\big(\widehat W(\xi)\otimes\xi+
\xi\otimes\widehat W(\xi)\big).
\]
Consequently
\[
|\widehat S(\xi)|^2=\tfrac12|\xi|^2|\widehat W(\xi)|^2,\qquad
|\xi|^2|\widehat S(\xi)|^2=\tfrac12|\xi|^4|\widehat W(\xi)|^2.
\]
Plancherel gives the two norm identities in Section 1. No pointwise decay assumption is needed for these Fourier identities.

## 5. Consequent stretching estimate

The sharp trace-free symmetric \(3\times3\) matrix inequality is
\[
|\operatorname{tr}(S^3)|\leq \tfrac1{\sqrt6}|S|^3.
\]
It follows that
\[
|N(W)|\leq \tfrac4{3\sqrt6}\|S\|_3^3.
\]
For the scalar Gagliardo–Nirenberg inequality
\[
\|f\|_3\leq C_{GN}\|f\|_2^{1/2}\|\nabla f\|_2^{1/2},
\]
apply it to \(f=|S|\), using \(|\nabla|S||\leq|\nabla S|\). The norm identities yield
\[
\boxed{|N(W)|\leq
\frac{C_{GN}^3}{3\sqrt3}
\|\nabla W\|_2^{3/2}\|\Delta W\|_2^{3/2}.}
\]
This rigorously closes the Betchov and strain-norm portion of the estimate under the stated finite enstrophy and dissipation norms.

## 6. One explicit Sobolev-based constant

The sharp Sobolev inequality in \(\mathbb R^3\) is
\[
\|f\|_6^2\leq S_3\|\nabla f\|_2^2,\qquad
S_3=\frac{2^{4/3}}{3\pi^{4/3}},
\]
with equality at an Aubin–Talenti profile proportional to \((1+|x|^2)^{-1/2}\). For \(U(x)=(1+|x|^2)^{-1/2}\), direct radial integration gives \(\|U\|_6^6=\pi^2/4\) and \(\|\nabla U\|_2^2=3\pi^2/4\), whose ratio yields the displayed \(S_3\). Interpolation,
\(\|f\|_3\leq\|f\|_2^{1/2}\|f\|_6^{1/2}\), gives the valid explicit choice
\[
C_{GN}=S_3^{1/4}=\frac{2^{1/3}}{3^{1/4}\pi^{1/3}}.
\]
This is an explicit admissible constant obtained from sharp Sobolev plus interpolation; it is not asserted to be the optimal constant for the \(L^3\) Gagliardo–Nirenberg inequality. Substituting this choice into the conditional periodic-profile amplitude threshold gives
\[
\boxed{\max_s\|\nabla W(s)\|_2
\geq \frac{3^{9/4}\pi}{2}
\left(\frac{4\nu}{3}\right)^{3/4}.}
\]
To see the minimization, write \(X_*=\|\nabla W(s_*)\|_2\), \(Y_*=\|\Delta W(s_*)\|_2\), and \(r=Y_*/X_*>0\). The period-profile inequality gives
\[
X_*\geq \frac{3\sqrt3}{C_{GN}^3}\left(\nu r^{1/2}+\tfrac14r^{-3/2}\right).
\]
The right-hand side is minimized at \(r^2=3/(4\nu)\), where the bracket equals \((4\nu/3)^{3/4}\). The numerical coefficient is an explicit, reproducible lower bound, not a claim that the final \(L^3\) interpolation constant is optimal.

## 7. O(3)-relative periodicity

Suppose the profile has the recurrence
\[
W(s+\tau,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad \tau>0.
\]
Then
\[
S_W(s+\tau,y)=QS_W(s,Q^Ty)Q^T,\qquad
\omega(s+\tau,y)=\det(Q)Q\omega(s,Q^Ty).
\]
The determinant factor is required because vorticity is an axial vector; it cancels in \(\omega\cdot S_W\omega\). By the change of variables \(y=Qz\), the integrals of \(\operatorname{tr}(S_W^3)\) and \(\omega\cdot S_W\omega\), as well as \(X(s)=\|\nabla W(s)\|_2\) and \(Y(s)=\|\Delta W(s)\|_2\), are \(\tau\)-periodic. Thus the same conditional maximum-in-one-period threshold applies to relative-periodic profiles under every fixed orthogonal isometry, including reflections. This is consistent with the relative-periodicity audit in the repository.

## 8. Scope and next verification gate

The profile consequence still assumes the smooth similarity-time periodic enstrophy balance and attainment of the period maximum. This note does not prove that the Alpöge–Buckmaster profile exists, that it satisfies \(\nabla W,\nabla^2W\in L^2\), or that its cutoff/dilation flux can be discarded. The next mathematical gate is to compare the paper's exact far-field and derivative bounds with these homogeneous norms and separately audit every cutoff boundary term in the profile enstrophy identity.

The argument is a necessary-condition sharpening only. It neither constructs a singular solution nor proves global regularity.
