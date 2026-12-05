# Transport-invariant log-periodic DSS tail and solenoidal cutoff

**Date:** 2026-12-05  
**Status:** conditional profile-tail theorem; no blow-up theorem  
**Relationship:** complements the log-periodic tail / pressure-resonance investigation by deriving a divergence-free cutoff and an \(L^2\) Laplacian closure.

## 1. Assumptions and profile transport equation

Let \(W,q\) be a smooth unforced backward-similarity profile on
\(\mathbb R\times\mathbb R^3\):
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\mathcal LW+\nabla q=0,\qquad \nabla\cdot W=0,
\qquad \mathcal L=\tfrac12(y\cdot\nabla+1).
\]
Assume relative DSS symmetry with period \(P>0\) and orthogonal map
\(Q\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the following uniform far-field bounds, for \(r=|y|\ge R_0\):
\[
|W|\le Cr^{-1},\quad |\nabla W|\le Cr^{-2},\quad
|\nabla^2W|\le Cr^{-3},\quad |\nabla q|\le Cr^{-3}.
\tag{1}
\]
The pressure is the canonical whole-space pressure. The derivative
and pressure estimates in (1) are explicit hypotheses here and must
be checked against the final profile certificate.

Write \(\mathcal T=\partial_s+\mathcal L\). The profile equation and
(1) imply
\[
\mathcal TW=\nu\Delta W-(W\cdot\nabla)W-\nabla q=O(r^{-3}).
\tag{2}
\]

## 2. Characteristic limit: the natural tail is log-periodic

Put \(\rho=\log r\), \(\eta=\rho-s/2\), and
\[
U(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),\qquad
F_s(\eta,\theta)=U(s,\eta+s/2,\theta).
\]
Differentiating along a characteristic gives the exact identity
\[
\partial_sF_s(\eta,\theta)
=e^{\eta+s/2}\,(\mathcal TW)
\bigl(s,e^{\eta+s/2}\theta\bigr).
\]
By (2),
\[
|\partial_sF_s(\eta,\theta)|
\le C e^{-s-2\eta}.
\tag{3}
\]
For each fixed \((\eta,\theta)\), this is integrable as
\(s\to+\infty\). Therefore
\[
F_\infty(\eta,\theta)=\lim_{s\to\infty}F_s(\eta,\theta)
\]
exists, uniformly on compact \((\eta,\theta)\)-sets, and
\[
|F_s-F_\infty|\le Ce^{-s-2\eta}.
\]
Since \(r=e^{\eta+s/2}\), this yields the uniform tail expansion
\[
\boxed{
W(s,r\theta)=r^{-1}F_\infty(\log r-s/2,\theta)+O(r^{-3}).
}
\tag{4}
\]
This does not assume a static angular limit at fixed \(s\). The
leading coefficient is naturally a function of logarithmic radius
and similarity time through \(\eta=\log r-s/2\).

Relative DSS symmetry passes to the limit:
\[
\boxed{
F_\infty(\eta,\theta)
=QF_\infty(\eta+P/2,Q^{-1}\theta).
}
\tag{5}
\]
When \(Q=I\), \(F_\infty\) is periodic in \(\eta\) with period
\(P/2\). A static homogeneous tail is the special case in which
\(F_\infty\) is independent of \(\eta\).

## 3. Angular divergence constraint and mean-zero radial component

For \(a(s,r,\theta)=r^{-1}F(\eta,\theta)\), the spherical divergence
formula is
\[
\nabla\cdot a
=r^{-2}\left((1+\partial_\eta)F_r
+\operatorname{div}_{\mathbb S^2}F_T\right).
\tag{6}
\]
Applying this to \(W\) shows that every \(F_s\) satisfies (6) with
zero right-hand side. Uniform convergence of \(F_s\) passes this
identity to \(F_\infty\) distributionally:
\[
(1+\partial_\eta)F_{\infty,r}
+\operatorname{div}_{\mathbb S^2}F_{\infty,T}=0.
\tag{7}
\]
Let \(m(\eta)=\int_{\mathbb S^2}F_{\infty,r}(\eta,\theta)\,d\omega\).
Integrating (7) over the sphere gives
\[
m'(\eta)+m(\eta)=0.
\]
The solution is \(m(\eta)=c e^{-\eta}\). Since \(F_\infty\) is
bounded on all \(\eta\in\mathbb R\), \(c=0\), and hence
\[
\int_{\mathbb S^2}F_{\infty,r}(\eta,\theta)\,d\omega=0
\quad\text{for every }\eta.
\tag{8}
\]

The uniform second-derivative bound in (1), together with the
characteristic convergence, gives \(F_\infty\in W^{2,\infty}_{\rm loc}\)
in \((\eta,\theta)\) by weak-* compactness. This regularity is
sufficient for the angular Poisson correction below.

## 4. Moving divergence-free cutoff

For each \(\eta\), let \(\phi(\eta,\cdot)\) be the mean-zero solution
of
\[
\Delta_{\mathbb S^2}\phi(\eta,\theta)
=F_{\infty,r}(\eta,\theta).
\tag{9}
\]
It exists by (8). Define
\[
a(s,r,\theta)=r^{-1}F_\infty(\eta,\theta)
\]
and choose a smooth radial cutoff \(\chi\), zero for \(r\le R_0\)
and one for \(r\ge2R_0\). Set
\[
\boxed{
W_0(s,y)=\chi(r)a(s,r,\theta)
-\chi'(r)\nabla_{\mathbb S^2}\phi(\eta,\theta).
}
\tag{10}
\]
Since (7) says \(\nabla\cdot a=0\),
\[
\nabla\cdot(\chi a)=\frac{\chi'}rF_{\infty,r},\qquad
\nabla\cdot(-\chi'\nabla_{\mathbb S^2}\phi)
=-\frac{\chi'}r\Delta_{\mathbb S^2}\phi
=-\frac{\chi'}rF_{\infty,r}.
\]
Thus
\[
\boxed{\nabla\cdot W_0=0.}
\tag{11}
\]
No tangency condition on \(F_{\infty,r}\) is required.

The leading tail is annihilated by the profile transport operator:
\[
\mathcal T a=0.
\]
A direct calculation, using \(\partial_s\eta=-1/2\), gives
\[
\mathcal T(\chi a)=\frac12r\chi'a,\qquad
\mathcal T(-\chi'\nabla_{\mathbb S^2}\phi)
=-\frac12(r\chi''+\chi')\nabla_{\mathbb S^2}\phi.
\]
Consequently,
\[
\boxed{
\mathcal TW_0=
\frac12r\chi'a
-\frac12(r\chi''+\chi')\nabla_{\mathbb S^2}\phi,
}
\tag{12}
\]
which is supported entirely in the fixed transition annulus.
This compact-support identity is the key advantage of using the
transport-invariant tail rather than a static cutoff.

## 5. \(L^2\) Laplacian closure

Outside \(r\ge2R_0\), \(W_0=a\). The bounds inherited by
\(F_\infty\) imply
\[
W_0=O(r^{-1}),\quad \nabla W_0=O(r^{-2}),\quad
\Delta W_0=O(r^{-3}),\quad W_0\cdot\nabla W_0=O(r^{-3}).
\]
Together with the compact annular correction, these fields and
\(\mathcal TW_0\) belong to \(L^2(\mathbb R^3)\).

Let \(V=W-W_0\). By (4), \(V=O(r^{-3})\) outside the annulus, so
\(V\in L^2\cap L^\infty\). Also \(\nabla V\in L^2\), since both
\(\nabla W\) and \(\nabla W_0\) are \(O(r^{-2})\). From (2) and
(12),
\[
\mathcal TV=\mathcal TW-\mathcal TW_0\in L^2.
\tag{13}
\]
Expanding the profile equation with \(W=W_0+V\) gives
\[
\begin{aligned}
\nu\Delta V={}&\mathcal TV+\mathcal TW_0
+W\cdot\nabla V+V\cdot\nabla W_0\\
&+W_0\cdot\nabla W_0+\nabla q-\nu\Delta W_0.
\end{aligned}
\tag{14}
\]
Every term on the right is in \(L^2\): use \(W,V\in L^\infty\),
\(\nabla V,\nabla W_0\in L^2\), (1), and the compact support
identity (12). Since \(\nu>0\),
\[
\boxed{\Delta V\in L^2,\qquad \Delta W\in L^2.}
\tag{15}
\]
This closes the gradient-energy spatial hypothesis for the natural
log-periodic DSS tail, without assuming a static leading coefficient
or a power-law subleading exponent \(\delta>1/2\).

## 6. Spectral form and pressure-resonance interface

For \(Q=I\), write \(L_\eta=P/2\) and
\(k_n=2\pi n/L_\eta=4\pi n/P\). Expand a divergence-free tail in
vector spherical harmonics:
\[
F_r=\sum_{\ell,m,n} f_{\ell mn}e^{ik_n\eta}Y_{\ell m},
\]
\[
F_T=\sum_{\ell,m,n}e^{ik_n\eta}
\left(g_{\ell mn}\nabla_{\mathbb S^2}Y_{\ell m}
+h_{\ell mn}\theta\times\nabla_{\mathbb S^2}Y_{\ell m}\right).
\]
Equation (7) gives
\[
(1+ik_n)f_{\ell mn}-\ell(\ell+1)g_{\ell mn}=0.
\tag{16}
\]
Thus the radial and poloidal coefficients are linked by
\[
g_{\ell mn}=\frac{1+ik_n}{\ell(\ell+1)}f_{\ell mn},
\qquad \ell\ge1,
\]
while the toroidal coefficients \(h_{\ell mn}\) are unconstrained by
incompressibility. The \(\ell=0\) radial mode is absent.

For a pressure tail \(q=r^{-2}P(\eta,\theta)\),
\[
\Delta q=r^{-4}
\left(\partial_\eta^2-3\partial_\eta+2
+\Delta_{\mathbb S^2}\right)P.
\tag{17}
\]
On a Fourier-spherical mode, the multiplier is
\[
\lambda_{\ell n}
=2-\ell(\ell+1)-k_n^2-3ik_n.
\tag{18}
\]
The only zero multiplier is \((\ell,n)=(1,0)\): the decaying
harmonic dipole \(r^{-2}Y_{1m}\). This is a pressure resonance to
audit against the canonical global pressure and the source's
dipole projection. The present cutoff/Laplacian argument assumes
the pressure bound in (1); it does not resolve that compatibility
condition. For nontrivial \(Q\), the Fourier modes are coupled by
the rotation representation.

## 7. Scope, limitations, and next tests

This is a conditional analytic result, not a blow-up theorem. The
critical inputs are the uniform derivative and canonical pressure
bounds in (1), relative DSS symmetry, and sufficient regularity to
pass the angular divergence constraint and construct the Poisson
correction. These hypotheses must be checked against the actual
Alpöge--Buckmaster profile and its certificate.

The result is stronger than a static \(r^{-1}A(\theta)\) ansatz:
the PDE itself selects a transport-invariant, relatively
log-periodic \(F_\infty(\log r-s/2,\theta)\), with an \(O(r^{-3})\)
velocity remainder. The static tail is only the \(\eta\)-independent
special case.

Next tasks:
1. Verify every decay bound in (1) from the published profile
   construction and its certificate.
2. Compute the pressure source's \((\ell,n)=(1,0)\) projection and
   determine whether incompressibility forces it to vanish.
3. Build a validated spectral approximation for the linked
   poloidal/toroidal coefficients in (16).
4. Check whether the resulting \(\Delta W\in L^2\) estimate triggers
   the existing gradient-energy rigidity lemma under its full
   hypotheses.

**Classification:** new conditional far-field reduction and
solenoidal cutoff; not evidence that the constructed profile exists
or that the original unforced smooth-data problem has been solved.
