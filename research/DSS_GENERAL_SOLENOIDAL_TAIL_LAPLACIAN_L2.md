# General solenoidal cutoff for a non-tangential homogeneous DSS tail

**Date:** 2026-12-05
**Status:** conditional analytic lemma; not a profile-existence or blow-up theorem
**Purpose:** extend the subleading-tail-to-\(\Delta W\in L^2\) reduction to leading tails with a nonzero radial component, remove an unnecessary time-derivative tail hypothesis, and correct a cancellation gap in an earlier derivation.

## 1. Profile and tail hypotheses

Let \(W,q\) solve the unforced backward-similarity profile equation
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\mathcal LW+\nabla q=0,\qquad \nabla\cdot W=0,
\qquad \mathcal L=\tfrac12(y\cdot\nabla+1),
\]
on \(\mathbb R\times\mathbb R^3\), with \(\nu>0\).

For \(r=|y|\ge R_0\), assume a differentiable critical-tail expansion
\[
W(s,r\theta)=r^{-1}A(s,\theta)+R(s,r,\theta),
\qquad A=A_r\theta+A_T,\quad A_T\cdot\theta=0,
\]
where \(A\) is sufficiently smooth in \((s,\theta)\), and for some
\(\delta>\tfrac12\), uniformly on each compact time interval \(I\),
\[
|R|+r|\nabla R|\le C_I r^{-1-\delta}.
\tag{1}
\]
Assume also the derivative and pressure bounds
\[
\Delta W=O(r^{-3}),\qquad
(W\cdot\nabla)W=O(r^{-3}),\qquad
\nabla q=O(r^{-3})
\tag{2}
\]
uniformly over \(I\). The canonical whole-space Leray pressure is used;
arbitrary harmonic additions are excluded.

The leading divergence constraint, obtained by passing
\(\nabla\cdot W=0\) through the differentiated tail, is
\[
A_r+\operatorname{div}_{\mathbb S^2}A_T=0.
\tag{3}
\]
In particular,
\[
\int_{\mathbb S^2}A_r\,d\omega=0.
\tag{4}
\]
No tangency assumption \(A_r=0\) is made.

## 2. Freeze the leading coefficient before subtracting it

Set \(A_\rho(s,\theta)=\rho\,W(s,\rho\theta)\). Since
\[
\rho\bigl((\rho\theta)\cdot\nabla W+W\bigr)=O(\rho^{-\delta}),
\]
the profile equation gives
\[
\partial_s A_\rho
=\rho\{\nu\Delta W-(W\cdot\nabla)W-\nabla q\}
-\frac \rho2\{y\cdot\nabla W+W\}\longrightarrow0
\]
uniformly on \(I\times\mathbb S^2\). Passing to the uniform limit
\(A_\rho\to A\) shows that
\[
\partial_s A=0.
\tag{5}
\]
If the profile is relatively DSS with orthogonal map \(Q\), its
fixed-point condition is \(A(\theta)=Q A(Q^{-1}\theta)\).

This step is essential. Subtracting a time-dependent \(r^{-1}A(s,\theta)\)
and then trying to infer \(\partial_sA=0\) from an equation that still
contains the uncontrolled \(\Delta V\) term is not valid: only a
combination of \(\partial_sW_0\) and \(\Delta V\) is then known to be
in \(L^2\). We obtain (5) independently, before the elliptic reduction.

The explicit time-derivative tail bound is not needed as a separate
hypothesis. Once \(A\) is stationary, \(\mathcal LW=\mathcal LR\), so
the profile equation gives
\[
\partial_sR=\partial_sW
=\nu\Delta W-(W\cdot\nabla)W-\mathcal LR-\nabla q
=O(r^{-1-\delta}+r^{-3}).
\tag{6}
\]
Thus \(\partial_sR\in L^2\) for \(\delta>\tfrac12\), using (1)--(2).

## 3. A divergence-free cutoff for a general angular field

Let \(\phi\) be the unique mean-zero solution of the spherical Poisson
equation
\[
\Delta_{\mathbb S^2}\phi=A_r.
\tag{7}
\]
It exists by (4), since the Laplace--Beltrami operator is invertible
on mean-zero functions. Choose a smooth radial cutoff \(\chi\) such
that \(\chi=0\) on \(r\le R_0\), \(\chi=1\) on \(r\ge2R_0\), and
\(\chi'\) is supported in the intervening annulus. Write
\(a(y)=r^{-1}A(\theta)\) and define
\[
\boxed{W_0(y)=\chi(r)a(y)-\chi'(r)\nabla_{\mathbb S^2}\phi(\theta).}
\tag{8}
\]
Because \(A\) is stationary, so are \(\phi\) and \(W_0\).

For a tangential field \(B_T(r,\theta)\),
\(\nabla\cdot B_T=r^{-1}\operatorname{div}_{\mathbb S^2}B_T\).
Using \(\nabla\cdot a=0\) and \(\nabla\chi=\chi'\theta\),
\[
\nabla\cdot(\chi a)=\frac{\chi'}r A_r,\qquad
\nabla\cdot(-\chi'\nabla_{\mathbb S^2}\phi)
=-\frac{\chi'}r\Delta_{\mathbb S^2}\phi
=-\frac{\chi'}r A_r.
\]
Therefore
\[
\boxed{\nabla\cdot W_0=0.}
\tag{9}
\]
The field \(W_0\) is smooth, vanishes near the origin, and agrees
exactly with \(a=r^{-1}A\) for \(r\ge2R_0\). Thus (8) is a
divergence-free cutoff even when \(A_r\ne0\).

### Explicit non-tangential example

Take \(\psi(\theta)=\cos\vartheta\), where \(\vartheta\) is the polar
angle, and set
\[
A_r=2\psi,\qquad A_T=\nabla_{\mathbb S^2}\psi
=-\sin\vartheta\,e_\vartheta.
\]
Since \(\Delta_{\mathbb S^2}\psi=-2\psi\), (3) holds and
\(\phi=-\psi\) solves (7). The naive cutoff \(\chi r^{-1}A\) has
divergence \(2\chi'\cos\vartheta/r\), which is nonzero. The correction
in (8) is \(-\chi'\sin\vartheta\,e_\vartheta\), whose divergence is
\(-2\chi'\cos\vartheta/r\). The sum is exactly divergence-free.

## 4. Integrability and the Laplacian estimate

Outside the transition annulus, \(W_0=a=r^{-1}A\). Hence
\[
\nabla W_0=O(r^{-2}),\qquad \Delta W_0=O(r^{-3}),\qquad
W_0\cdot\nabla W_0=O(r^{-3}).
\]
All these fields are square-integrable at infinity in three
dimensions; the annular pieces are smooth and compactly supported.
Also \(\mathcal LW_0\) is supported in the transition annulus,
because \(\mathcal La=0\) for a degree-\(-1\) homogeneous field.
In particular,
\[
\nabla W_0,\ \Delta W_0,\ W_0\cdot\nabla W_0,\ \mathcal LW_0
\in L^2(\mathbb R^3).
\tag{10}
\]

Set \(V=W-W_0\). For \(r\ge2R_0\), \(V=R\), so (1), (6) and
\(\delta>\tfrac12\) imply, locally uniformly in \(s\),
\[
V,\quad \nabla V,\quad \partial_sV,\quad \mathcal LV
\in L^2(\mathbb R^3).
\tag{11}
\]
Indeed, \(V\) and \(\mathcal LV\) have the borderline tail
\(O(r^{-1-\delta})\), while \(\partial_sV\) has the bound
\(O(r^{-1-\delta}+r^{-3})\). The gradient tail
\(\nabla V=O(r^{-2-\delta})\) is more integrable; the radial integral
\[
\int_{2R_0}^\infty r^2r^{-2-2\delta}\,dr<\infty
\quad\Longleftrightarrow\quad \delta>\tfrac12
\]
controls these terms. The profile bounds also give \(W\in L^\infty\)
and \(\nabla W\in L^2\cap L^\infty\). Under the canonical pressure
normalization, (2) directly gives \(\nabla q\in L^2\).

Since \(W_0\) is stationary, substituting \(W=W_0+V\) into the
profile equation gives
\[
\begin{aligned}
\nu\Delta V={}&
\partial_sV+W\cdot\nabla V+V\cdot\nabla W_0
+W_0\cdot\nabla W_0\\
&+\mathcal LV+\mathcal LW_0+\nabla q-\nu\Delta W_0.
\end{aligned}
\tag{12}
\]
Every term on the right belongs to \(L^2\):
\(W\cdot\nabla V\) uses \(W\in L^\infty\);
\(V\cdot\nabla W_0\) uses \(V\in L^\infty\);
the remaining terms are covered by (10)--(11) and the pressure
estimate. Since \(\nu>0\),
\[
\boxed{\Delta V\in L^2,\qquad \Delta W=\Delta W_0+\Delta V\in L^2.}
\tag{13}
\]
Thus the spatial hypotheses needed by the gradient-energy rigidity
lemma follow from a general divergence-free critical tail, not only
from a tail tangent to spheres.

## 5. What is improved and what remains conditional

This argument makes three precise improvements over the tangential-cutoff
version.

1. **No tangency requirement.** The angular divergence constraint
   (3) implies the mean-zero condition (4), which allows the explicit
   spherical Poisson correction in (8). The leading radial component
   is therefore permitted.
2. **No separate time-derivative tail assumption.** Once (5) freezes
   \(A\), the profile equation gives (6), so the required
   \(\partial_sV\in L^2\) follows from the spatial tail and (2).
3. **No cancellation fallacy.** The leading coefficient is first
   frozen by the independent homogeneous-tail amplitude equation.
   Only then is the stationary cutoff subtracted and \(\Delta V\)
   isolated in (12). The equation with a time-dependent cutoff alone
   would not separate \(\partial_sW_0\) from the unknown \(\Delta V\).

The conclusion remains conditional. The Alpöge--Buckmaster profile
theorem supplies a uniform \(O(r^{-1})\) velocity envelope and
scale-compatible derivative bounds, but these do not by themselves
establish a uniform leading angular limit \(A\) or a differentiated
remainder with some \(\delta>\tfrac12\). Those remain the missing
profile/certificate inputs. This note neither constructs the profile
nor verifies its certificate.

The companion exact-rational checker verifies the spherical-harmonic
cutoff algebra for axisymmetric modes. It is a regression test only;
the proof of (9) is the direct divergence calculation above.

**Classification:** conditional analytic lemma that broadens the
gradient-energy route; not a finite-time blow-up proof.

## 6. Reproducibility

Run from the repository root:

\`\`\`bash
python3 -B research/check_dss_general_solenoidal_tail_cutoff.py
\`\`\`

The checker uses only the Python standard library and exact
\`fractions.Fraction\` arithmetic. It verifies Legendre eigenfunction
identities, mean-zero solvability, and the radial/tangential divergence
cancellation for rational test data. It does not verify the PDE tail
hypotheses or the existence of the claimed profile.
