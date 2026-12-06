# Equality conditions for the fractional Betchov mixed-supremum bound

**Date:** 2026-12-05 13:21 UTC
**Parent:** `BETCHOV_FRACTIONAL_MIXED_SUPREMUM_FAMILY.md`
**Status:** exact equality-condition audit; no profile existence or blow-up claim.
**Scope:** the same smooth, decaying, divergence-free, similarity-periodic profile class and averaged enstrophy identity as the parent note.

## 1. Inequality chain under audit

Set
\[
A=\overline{Y^2}>0,\quad B=\overline{X^2}>0,\quad
X_* = \operatorname{ess\,sup}X,\quad
Y_* = \operatorname{ess\,sup}Y,
\]
and fix \(a\in[0,1]\). The parent derivation uses
\[
X^{3/2}Y^{3/2}
\le X_*^aY_*^{1-a}X^{3/2-a}Y^{1/2+a},
\]
then Hölder,
\[
\overline{X^{3/2-a}Y^{1/2+a}}
\le B^{(3/2-a)/2}A^{(1/2+a)/2},
\]
and finally scalar minimization in \(r=A/B\).

## 2. Equality in the time Hölder step

Write \(f=X^2\), \(g=Y^2\), and
\[
p=\frac{3/2-a}{2},\qquad q=\frac{1/2+a}{2}.
\]
For every \(a\in[0,1]\), \(p,q>0\) and \(p+q=1\). Equality in
\[
\overline{f^p g^q}\le (\overline f)^p(\overline g)^q
\]
holds (for nonzero nonnegative functions) exactly when \(f\) and \(g\) are proportional almost everywhere on the normalized period. Thus
\[
Y(s)^2=cX(s)^2\quad\text{for a.e. }s
\]
for some constant \(c>0\).

## 3. Equality in the peak-factor step

If \(0<a<1\), equality in
\[
X(s)^aY(s)^{1-a}\le X_*^aY_*^{1-a}
\]
requires both \(X=X_*\) and \(Y=Y_*\) almost everywhere on the set where the remaining factor is nonzero. Together with the Hölder equality condition, this forces both \(X\) and \(Y\) to be essentially constant over the period.

At \(a=1\), the pointwise step requires \(X=X_*\) almost everywhere; Hölder equality then forces \(Y/X\) constant, hence \(Y\) is also essentially constant. The endpoint \(a=0\) is symmetric. Consequently, equality in the complete time-interpolation chain at any parameter requires
\[
X(s)=X_*,\qquad Y(s)=Y_*\quad\text{for a.e. }s.
\tag{E1}
\]

This is a necessary equality condition for the time inequalities, not a claim that such a Navier–Stokes profile exists.

## 4. Equality in scalar minimization

The scalar factor is
\[
F_a(r)=(\nu r+\tfrac14)r^{-c},\qquad
c=\frac{1+2a}{4}.
\]
Its unique minimizer is
\[
r_*(a)=\frac{1+2a}{4\nu(3-2a)}.
\]
Thus equality in this final step requires
\[
\frac{\overline{Y^2}}{\overline{X^2}}
=\frac{1+2a}{4\nu(3-2a)}.
\tag{E2}
\]
Under (E1), this reduces to \((Y_*/X_*)^2=r_*(a)\).

## 5. Equality required in the spatial analytic estimate

The time inequalities are only part of the chain. Equality in the final profile lower bound also requires equality in the period-averaged enstrophy estimate and in the spatial estimate
\[
|N_{\rm adv}(W(s))|
\le C_f X(s)^{3/2}Y(s)^{3/2},
\qquad C_f=(3\sqrt6\pi)^{-1},
\]
for almost every similarity time contributing to the average. The parent proof obtains this estimate through:
1. the trace-free cubic matrix inequality for \(S\);
2. the sharp scalar \(\dot H^{1/2}(\mathbb R^3)\to L^3\) Sobolev inequality applied to \(|S|_F\);
3. Fourier Cauchy–Schwarz interpolation between \(L^2\) and \(\dot H^1\);
4. the matrix Kato inequality;
5. exact symmetric-gradient Fourier norm conversion.

Each equality condition must hold simultaneously, with compatible phases and the divergence-free symmetric-gradient constraint. The scalar Sobolev extremizer alone does not establish compatibility with a velocity gradient. In particular, the sharpness of the scalar Sobolev constant does **not** imply sharpness of the composite Navier–Stokes estimate.

## 6. Consequence and research use

The mixed-supremum family should be interpreted as a necessary obstruction. A candidate profile whose certified pair \((X_*,Y_*)\) violates even one member of the family is excluded. Conversely, meeting the lower bounds is not evidence that the profile exists.

The equality audit identifies a stringent near-extremizer target: near equality requires near-constant-in-time \(H^1\) and \(H^2\) norms, the minimizing ratio (E2), and near-saturation of all spatial inequalities by a divergence-free symmetric gradient. A useful next project is a quantitative stability theorem for at least one spatial inequality under the symmetric-gradient constraint. No such stability theorem is claimed here.

## 7. Verification boundary

The parent exact-rational checker verifies the scalar optimizer and closed form. This note adds an analytic equality-condition audit; no numerical simulation or computer-assisted PDE certificate is involved. The conclusion is conditional on the parent hypotheses and does not prove blow-up, regularity, or nonexistence of a profile.


## 8. A non-attainment obstruction for the composite spatial constant

There is a further compatibility obstruction to equality in the displayed spatial chain. Suppose equality held simultaneously in the scalar fractional Sobolev inequality for g=|S|_F and in the matrix Kato inequality. A nonzero Sobolev extremizer in three dimensions has, after translation and dilation, the form
\[
g(x)=c(1+\lambda^2|x-x_0|^2)^{-1}.
\]
Equality in Kato means that each spatial derivative of S is pointwise parallel to S wherever g>0. On the connected whole space this forces the normalized matrix S/g to be constant, so S(x)=g(x)S_0 for a fixed nonzero symmetric trace-free matrix S_0.

For a divergence-free velocity field, however, the Fourier symbol of its symmetric gradient satisfies
\[
\widehat S(\xi)=\frac{i}{2}(\xi\otimes\widehat u(\xi)+\widehat u(\xi)\otimes\xi),\qquad \xi\cdot\widehat u(\xi)=0.
\]
The Fourier transform of the above scalar extremizer is nonzero for every \(\xi\ne0\) (up to a positive constant it is \(e^{- |\xi|/\lambda}/|\xi|\)). Thus S=gS_0 would require the same fixed nonzero S_0 to belong, for almost every direction \(\xi/|\xi|\), to the direction-dependent subspace
\[
\{\tfrac12(\xi\otimes v+v\otimes\xi):\xi\cdot v=0\}.
\]
For a fixed nonzero matrix in this subspace, its kernel is a one-dimensional direction orthogonal to xi (the matrix has eigenvalues rho, -rho, 0 when nonzero). Hence a fixed S0 can belong to this subspace only when xi is orthogonal to its fixed kernel direction, a great circle of directions of surface measure zero. It cannot belong for almost every direction, a contradiction.

Accordingly, the composite spatial inequality cannot attain equality at a nonzero divergence-free symmetric gradient by simultaneous equality in its scalar Sobolev and Kato steps. This proves non-attainment of that particular equality chain, not an improved numerical constant: an extremizing sequence may still approach the constant without attaining it. A quantitative gap would require a stability estimate controlling distance from both equality classes under the symmetric-gradient constraint; none is established here.
