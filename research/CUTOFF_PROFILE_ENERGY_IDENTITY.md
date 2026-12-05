# Cutoff energy identity and renormalized tail balance for discretely self-similar profiles

**Date:** 2026-12-05  
**Status:** exact finite-radius identity; conditional asymptotic renormalization diagnostic, not an existence theorem.
**Purpose:** correct the energy-sign bookkeeping and identify the leading dilation-flux cancellation for an asymptotically homogeneous (r^{-1}) profile.

## 1. Profile equation and conventions

With \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt{\tau}\), and
\(u(t,x)=\tau^{-1/2}W(s,y)\), \(p(t,x)=\tau^{-1}q(s,y)\), the unforced profile equation is

\[
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,
\qquad \nabla\cdot W=0.
\]

Let \(\chi\in C_c^\infty([0,\infty))\) be radial, equal to one near zero and zero for \(r\ge 2\), and put
\(\chi_R(y)=\chi(|y|/R)\).

## 2. Exact localized energy identity

Assume temporarily that \(W,q\) are smooth enough on the support of \(\chi_R\). Multiply the profile equation by \(W\chi_R^2\), integrate over \(\mathbb R^3\), and integrate by parts. With
\(E_R(s)=\int \chi_R^2|W|^2\), one obtains

\[
\begin{aligned}
0={}&\frac12 E_R'(s)-\frac14 E_R(s)
 -\frac14\int |W|^2\,y\cdot\nabla(\chi_R^2)
 -\frac12\int |W|^2 W\cdot\nabla(\chi_R^2)\\
&-\int q W\cdot\nabla(\chi_R^2)
 +\int \chi_R^2|\nabla W|^2
 +2\int \chi_R W_i\,\partial_jW_i\,\partial_j\chi_R .
\end{aligned}
\]

Repeated indices are summed. The pressure term is a boundary-flux term because \(\nabla\cdot W=0\). The diffusion contribution has a **positive** sign after integration by parts:
\(-\int \chi_R^2 W\cdot\Delta W\) contributes
\(+\int\chi_R^2|\nabla W|^2\) plus the displayed cutoff cross term.

This identity is exact for every finite \(R\); no boundary contribution has been discarded.

If \(W\) is periodic in \(s\), averaging over a period removes the average of \(E_R'(s)\). It does not remove spatial cutoff terms.

## 3. Critical far-field scaling and the naive cutoff obstruction

Suppose only the critical upper bounds
\[
|W(s,y)|\lesssim (1+|y|)^{-1},\quad
|\nabla W(s,y)|\lesssim (1+|y|)^{-2},\quad
|q(s,y)|\lesssim (1+|y|)^{-2}
\]
are known.

Then the truncated kinetic energy is generally \(O(R)\). On the annulus
\(R\lesssim |y|\lesssim 2R\), the dilation flux
\[
D_R(s)=\int |W|^2\,y\cdot\nabla(\chi_R^2)
\]
can also be \(O(R)\). It cannot be dropped merely because the cutoff is sent to infinity.

The other annular terms are smaller under the displayed pointwise bounds:
- convection flux \(\int |W|^2W\cdot\nabla(\chi_R^2)=O(R^{-1})\);
- pressure flux \(\int qW\cdot\nabla(\chi_R^2)=O(R^{-1})\);
- diffusion cross term \(2\int\chi_R W_i\partial_jW_i\partial_j\chi_R=O(R^{-1})\);
- the tail of \(\int|\nabla W|^2\) is integrable.

Thus the only potentially linearly divergent terms in the energy balance are
\(-\tfrac14 E_R\) and \(-\tfrac14 D_R\).

## 4. Exact cancellation for the leading homogeneous tail

Let
\[
W_\infty(s,r\omega)=r^{-1}A(s,\omega),\qquad
C_A(s)=\int_{\mathbb S^2}|A(s,\omega)|^2\,d\omega,
\]
and use the same radial cutoff. For this homogeneous model, direct polar integration gives
\[
E_R^\infty
=C_A(s)R\int_0^\infty\chi(\rho)^2\,d\rho,
\]
while
\[
\begin{aligned}
D_R^\infty
&=C_A(s)R\int_0^\infty
 \rho\,\frac{d}{d\rho}(\chi(\rho)^2)\,d\rho\\
&=-C_A(s)R\int_0^\infty\chi(\rho)^2\,d\rho.
\end{aligned}
\]
The boundary term \([\rho\chi(\rho)^2]_0^\infty\) vanishes. Consequently,
\[
\boxed{E_R^\infty+D_R^\infty=0.}
\]

So the leading \(O(R)\) contribution cancels **exactly** between the drift energy and the dilation flux for a pure \(r^{-1}\) tail. The dilation flux is not an arbitrary extra divergence: its leading coefficient is fixed by the homogeneous tail and the same cutoff.

For an actual profile, suppose there is an angular leading term and a remainder,
\[
W(s,r\omega)=r^{-1}A(s,\omega)+V(s,r,\omega),
\]
and define
\[
g(s,y)=|W(s,y)|^2-|y|^{-2}|A(s,y/|y|)|^2.
\]
If \(g(s,\cdot)\in L^1(\mathbb R^3)\), uniformly dominated in \(s\) over one profile period, then
\[
E_R(s)+D_R(s)
=\int_{\mathbb R^3}g(s,y)
 \left[\chi_R^2+y\cdot\nabla(\chi_R^2)\right]dy
\longrightarrow \int_{\mathbb R^3}g(s,y)\,dy.
\]
Indeed the homogeneous part cancels exactly, the bracket is uniformly bounded, and it tends pointwise to one. A sufficient far-field condition is
\(V=O(r^{-2-\epsilon})\) for some \(\epsilon>0\), with bounded \(A\). Weaker remainders such as \(V=O(r^{-1-\alpha})\), \(0<\alpha\le1\), need not make \(g\) integrable; after the leading cancellation a slower divergence may remain.

**Important limitation:** the upper bound \(|W|\lesssim r^{-1}\) alone does not provide an angular asymptotic coefficient \(A\), nor an integrable remainder. It therefore does not justify this renormalized limit for the candidate profile. The exact finite-radius identity remains valid without such an expansion.

## 5. Correct sign and the conditional renormalized balance

The sign of the viscous term matters. If all required limits are justified, the profile is periodic in \(s\), and the convection, pressure and diffusion-cutoff fluxes vanish, the averaged identity becomes
\[
0=-\frac14\left\langle E_{\rm ren}\right\rangle_s
  +\left\langle\int_{\mathbb R^3}|\nabla W|^2\,dy\right\rangle_s,
\]
where
\[
E_{\rm ren}(s)=
\int_{\mathbb R^3}
\left(|W(s,y)|^2-|y|^{-2}|A(s,y/|y|)|^2\right)dy.
\]
Equivalently,
\[
\boxed{
\left\langle E_{\rm ren}\right\rangle_s
=4\left\langle\int_{\mathbb R^3}|\nabla W|^2\,dy\right\rangle_s.
}
\]

In particular, the frequently tempting sign-definite expression
\(0=-\tfrac14\int|W|^2-\int|\nabla W|^2\) is not the identity for the profile equation written in Section 1: it has the wrong sign for diffusion. Under stronger assumptions that make the unrenormalized \(W\) square-integrable and all fluxes vanish, the correct periodic balance is
\[
\int|\nabla W|^2=\frac14\int|W|^2,
\]
which is not a contradiction. In the critical-tail setting the renormalized energy is generally sign-indefinite, so the boxed relation is a necessary condition, not a regularity or blow-up theorem.

## 6. Reproducible power count

For a dyadic cutoff \(\chi(|y|/R)\), the transition annulus has volume \(O(R^3)\):
- dilation flux: \(R^3\cdot R^{-2}\cdot 1=O(R)\);
- convection flux: \(R^3\cdot R^{-3}\cdot R^{-1}=O(R^{-1})\);
- pressure flux: \(R^3\cdot R^{-2}\cdot R^{-1}\cdot R^{-1}=O(R^{-1})\);
- diffusion cross term: \(R^3\cdot R^{-1}\cdot R^{-2}\cdot R^{-1}=O(R^{-1})\).

The first two energy terms must be treated together when an \(r^{-1}\) leading asymptotic is available.

## 7. Next research steps

1. Transcribe the exact far-field hypotheses for the candidate profile from the pinned paper and formal statements; distinguish upper bounds from asymptotic expansions.
2. Determine whether the profile equations and symmetry constraints yield an angular leading coefficient \(A(s,\omega)\).
3. Establish (or disprove) an integrable remainder estimate for \(|W|^2-r^{-2}|A|^2\).
4. If such an estimate holds, evaluate the renormalized energy and compare it with the period-averaged enstrophy identity.
5. If it does not hold, derive the next asymptotic term and its residual cutoff flux rather than assuming it vanishes.
6. Formalize the finite-\(R\) identity first; take \(R\to\infty\) only after proving the required uniform integrability or renormalized-flux limit.

**Conclusion:** the exact cutoff identity has positive viscous dissipation. For a pure \(r^{-1}\) homogeneous tail, the leading \(O(R)\) kinetic-energy and dilation-flux terms cancel exactly. An integrable remainder would yield a finite renormalized energy balance, but the critical pointwise upper bound alone does not supply that remainder. This sharpens the proof audit without claiming that the candidate profile exists or fails.
