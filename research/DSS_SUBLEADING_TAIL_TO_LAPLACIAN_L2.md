# Subleading DSS tails imply an \(L^2\) Laplacian after leading-tail rigidity

**Date:** 2026-12-05

**Status:** conditional regularity bridge for an exact smooth unforced DSS profile.  
**Scope:** derives \(\Delta W\in L^2\) from a differentiated subleading tail without assuming a pointwise second-derivative bound. It is not a profile construction or a finite-time blow-up theorem.

## 1. Setting and tail hypotheses

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) be smooth, globally divergence-free, and solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla W+W)+\nabla q=0,
\qquad \nu>0.
\tag{1}
\]
Assume exact discrete similarity closure for a period \(P>0\) and a fixed orthogonal map \(Q\in O(3)\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\tag{2}
\]

For \(r\ge r_0\), suppose
\[
W(s,r\theta)=a(s,r\theta)+E(s,r\theta),
\qquad
a(s,y)=|y|^{-1}A(s,\widehat y),
\tag{3}
\]
where \(A\) is sufficiently smooth in angle and \(C^1\) in \(s\), and \(a(s,\cdot)\) is divergence-free. Assume that for some \(\delta>1/2\),
\[
|E|+r|\nabla E|+|\partial_s E|
\le C r^{-1-\delta}
\tag{4}
\]
uniformly for \(s\in[0,P]\) and \(r\ge r_0\).

Use the canonical Leray pressure, defined by the Riesz-transform reconstruction from \(W\otimes W\). Equivalently, it is enough for the proof below to assume
\[
\nabla q\in L^2((0,P)\times\mathbb R^3).
\tag{5}
\]
The canonical-pressure estimate establishing (5) from the other hypotheses is given in Section 4.

The leading field inherits the orthogonal DSS covariance from (2):
\[
a(s+P,y)=Qa(s,Q^{-1}y).
\tag{6}
\]

## 2. The leading \(r^{-1}\) coefficient is stationary

For every compact annulus \(K\Subset\mathbb R^3\setminus\{0\}\), define
\[
W_\lambda(s,z):=\lambda W(s,\lambda z).
\]
The uniform expansion (3)–(4) gives
\[
W_\lambda(s,z)=a(s,z)+O_K(\lambda^{-\delta})
\]
uniformly in \(s\in[0,P]\) and \(z\in K\). Thus \(W_\lambda\to a\) strongly, hence weakly, in space-time \(L^2\) on every compact annulus.

Apply the \(\alpha=1\), \(L\equiv1\) case of
WEAK_L2_ANNULAR_DSS_TAIL_RIGIDITY.md. Its exact-profile weak-annular theorem says that every such homogeneous degree-\(-1\) limit is independent of similarity time. Therefore
\[
a(s,y)=a(y),\qquad \partial_s A(s,\theta)=0.
\tag{7}
\]
The smoothness of \(A\) upgrades the almost-everywhere statement from the weak-limit theorem to pointwise stationarity.

Importantly, this step uses the exact unforced profile equation, exact orthogonal DSS closure, and the uniform leading-tail limit. It does **not** use the \(\partial_s E\) bound in (4). That bound is needed only for the later \(L^2\) estimate on \(\partial_s V\).

## 3. Cut off the stationary leading field

Choose a smooth radial cutoff \(\chi\) with \(\chi=0\) near the origin and \(\chi=1\) for \(r\ge2r_0\). Set
\[
a_0(y):=\chi(|y|)a(y),\qquad V(s,y):=W(s,y)-a_0(y).
\tag{8}
\]
The cutoff \(a_0\) need not be divergence-free. No divergence-free property of \(a_0\) is used: the original velocity \(W\) is divergence-free, and the nonlinear term is expanded in the velocity form \(W\cdot\nabla W\).

For \(r\ge2r_0\), \(V=E\). Hence
\[
|V|+|\partial_sV|+|y\cdot\nabla V|
\lesssim r^{-1-\delta},
\qquad
|\nabla V|\lesssim r^{-2-\delta}.
\tag{9}
\]
In three dimensions, a pointwise tail \(O(r^{-m})\) is square-integrable at infinity precisely when \(m>3/2\). Since \(\delta>1/2\), (9) and local smoothness imply
\[
V,\quad \partial_sV,\quad
\mathcal LV,\quad \nabla V
\in L^2((0,P)\times\mathbb R^3),
\qquad
V,W\in L^\infty((0,P)\times\mathbb R^3),
\tag{10}
\]
where
\[
\mathcal L f:=\frac12(y\cdot\nabla f+f).
\]
Also, \(\nabla a=O(r^{-2})\), so
\[
\nabla W\in L^2((0,P)\times\mathbb R^3),
\qquad
W\in L^\infty((0,P)\times\mathbb R^3).
\tag{11}
\]
The leading field \(a\sim r^{-1}\) is generally **not** in \(L^2\); no \(L^2\) claim for \(W\) is made.

## 4. The canonical pressure gradient is in \(L^2\)

For the canonical Leray pressure, the Fourier/Riesz-transform representation gives, up to the harmless sign convention,
\[
\partial_k q
=\mathcal R_i\mathcal R_j\,\partial_k(W_iW_j).
\]
The Riesz transforms are bounded on \(L^2\). By (11),
\[
\|\nabla q(s)\|_{L^2}
\lesssim \|\nabla(W\otimes W)(s)\|_{L^2}
\lesssim \|W(s)\|_{L^\infty}\|\nabla W(s)\|_{L^2}.
\tag{12}
\]
The uniform tail bounds and smoothness on the compact interior give a finite right-hand side uniformly on one similarity period. Thus (5) follows. If a noncanonical harmonic pressure component is allowed, (5) must instead be imposed explicitly.

## 5. The profile equation now isolates \(\Delta V\)

Because \(a\) is stationary and homogeneous of degree \(-1\),
\[
\mathcal La=0,\qquad \partial_s a_0=0.
\]
Moreover,
\[
\mathcal La_0
=\frac12(y\cdot\nabla\chi)a
=\frac12 r\chi'(r)a,
\tag{13}
\]
so \(\mathcal La_0\) is compactly supported in the cutoff annulus. The tail \(a=O(r^{-1})\), \(\nabla a=O(r^{-2})\), and \(\Delta a=O(r^{-3})\) gives
\[
\Delta a_0\in L^2(\mathbb R^3),
\qquad
a_0\cdot\nabla a_0\in L^2(\mathbb R^3),
\qquad
\mathcal La_0\in L^2(\mathbb R^3).
\tag{14}
\]

Substitute \(W=a_0+V\) into (1), and expand
\[
W\cdot\nabla W
=W\cdot\nabla V+V\cdot\nabla a_0+a_0\cdot\nabla a_0.
\]
The exact identity is
\[
\begin{aligned}
\nu\Delta V={}&
\partial_sV-\nu\Delta a_0
+W\cdot\nabla V+V\cdot\nabla a_0
+a_0\cdot\nabla a_0\\
&+\mathcal LV+\mathcal La_0+\nabla q.
\end{aligned}
\tag{15}
\]
Every term on the right belongs to space-time \(L^2\):
- \(\partial_sV,\mathcal LV\) by (10);
- \(W\cdot\nabla V\) because \(W\in L^\infty\) and \(\nabla V\in L^2\);
- \(V\cdot\nabla a_0\) because \(V\in L^\infty\) and \(\nabla a_0\in L^2\);
- the three cutoff terms by (14);
- \(\nabla q\) by (12).

Consequently,
\[
\boxed{\quad
\Delta V\in L^2((0,P)\times\mathbb R^3),
\qquad
\Delta W=\Delta V+\Delta a_0\in
L^2((0,P)\times\mathbb R^3).
\quad}
\tag{16}
\]
No pointwise second-derivative estimate on the remainder \(E\) is assumed.

## 6. Spatial-regularity consequence and its limit

Since \(\nabla W\in L^2\) and \(\Delta W\in L^2\), the Fourier multiplier identity yields
\[
\nabla^2W\in L^2((0,P)\times\mathbb R^3),
\qquad
\|\nabla^2W(s)\|_2=\|\Delta W(s)\|_2
\]
for almost every \(s\), with the Hessian norm summed over all components and second derivatives. Thus \(\nabla W\in L^2_s H^1_y\), and the three-dimensional Sobolev embedding gives \(\nabla W\in L^2_sL^6_y\).

This is a useful upgrade for enstrophy, strain, pressure, and cutoff-error estimates. It does **not** imply \(W\in H^2(\mathbb R^3)\), because the \(r^{-1}\) velocity tail is generally not in \(L^2\). Nor does it by itself give the velocity \(L^\infty_tL^3_x\) bound required by the Escauriaza–Seregin–Šverák endpoint criterion.

## 7. The logical point repaired

A direct rearrangement of the cutoff profile equation, before using leading-tail rigidity, yields only a combination of the form
\[
\partial_s a_0-\nu\Delta V\in L^2.
\]
It is not valid to infer from this alone that either summand is separately in \(L^2\): two non-\(L^2\) terms can cancel.

The proof above separates them in the correct order:
1. The weak-annular exact-profile theorem first proves \(\partial_s a=0\).
2. Therefore \(\partial_s a_0=0\).
3. The differentiated remainder bound gives \(\partial_sV\in L^2\).
4. The profile equation then isolates \(\Delta V\) with every other term in \(L^2\).

This removes the cancellation gap without introducing a second-derivative tail hypothesis.

## 8. Relation to the other DSS tail results

- WEAK_L2_ANNULAR_DSS_TAIL_RIGIDITY.md supplies the stationarity of the leading \(r^{-1}\) annular limit under exact unforced DSS hypotheses.
- WEAK_L2_SUBLEADING_DSS_TAIL_GAP.md gives the complementary weak-\(L^2\) obstruction: after subtracting a stationary, divergence-free, zero-flux \(r^{-1}\) background, no nonzero homogeneous weak annular limit can occur for \(1<\beta<3\).
- The present result adds a derivative-tail consequence: with the extra first-derivative and similarity-time derivative bounds in (4), the exact profile has an \(L^2\) Laplacian.

These are conditional profile estimates. None constructs the profile or verifies the missing numerical certificate.

## 9. Exact-rational tail-exponent regression

Run:

    python3 -B research/check_dss_subleading_tail_laplacian_l2.py

The checker verifies the radial \(L^2\) integrability thresholds for the remainder, its similarity-time derivative, its first spatial derivative, the dilation term, and the leading-field cutoff terms. It also checks that the \(r^{-1}\) leading velocity itself is not generally in \(L^2\). It does not verify the annular rigidity theorem, the pressure estimate, or the PDE identity (15).

## 10. Scope and remaining obligations

The conclusion requires:
- an exact smooth unforced DSS profile with exact orthogonal period closure;
- a uniform leading \(r^{-1}\) asymptotic on one period;
- a remainder satisfying (4) with \(\delta>1/2\);
- the canonical Leray pressure, or the explicit assumption \(\nabla q\in L^2\).

It does not apply to arbitrary approximate profiles unless the leading-tail stationarity theorem is replaced by a separately certified residual argument. It does not show that the Alpöge–Buckmaster certificate supplies (4), and it does not establish a smooth finite-energy initial-data blow-up solution.
