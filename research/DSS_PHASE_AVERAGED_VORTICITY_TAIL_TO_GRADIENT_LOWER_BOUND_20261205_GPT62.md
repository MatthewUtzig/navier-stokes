# Phase-averaged vorticity-tail coercivity for a DSS profile

**Date:** 2026-12-05
**Status:** exact conditional implication from a log-periodic vorticity tail; not a profile-existence or blow-up theorem.
**Purpose:** obtain a quantitative positive period-averaged \(\dot H^1\) profile norm from a phase-averaged \(L^2\) tail remainder, without requiring a uniform pointwise tail error.

## 1. Profile tail and the weaker remainder hypothesis

Let \(W(s,y)\) be a smooth divergence-free profile, relatively periodic with period \(P>0\) and an orthogonal spatial action. Put \(\Omega=\nabla\times W\). Assume that outside a radius \(r_0\),
\[
\Omega(s,r\theta)=r^{-2}B(s-2\log r,\theta)+\mathcal R(s,r,\theta),
\tag{1}
\]
where the spherical moment
\[
g(\xi)=\int_{S^2}|B(\xi,\theta)|^2\,d\theta
\]
is \(P\)-periodic and has positive period mass
\[
m^2=\int_0^P g(\xi)\,d\xi>0.
\tag{2}
\]
A relative rotation of \(B\) is harmless because the spherical \(L^2\) moment is invariant under orthogonal maps.

The only error assumption needed here is the phase-averaged tail estimate
\[
\boxed{
\frac1P\int_0^P
\|\mathcal R(s)\|_{L^2(\{|y|\ge r_0\})}^2\,ds
\le\frac{\eta_{r_0}^2}{r_0}.
}
\tag{3}
\]
It is enough that (3) hold for one radius \(r_0\) with
\[
\eta_{r_0}^2P\le\frac{m^2}{4}.
\tag{4}
\]
In particular, a tail estimate \(\eta_r\to0\) as \(r\to\infty\) eventually satisfies (4). No supremum over similarity phase, angle, or radius is required.

## 2. Exact norm of the leading tail

Let \(L(s,r\theta)=r^{-2}B(s-2\log r,\theta)\). Tonelli's theorem and the period identity give
\[
\begin{aligned}
\|L\|_{L^2([0,P]\times\{|y|\ge r_0\})}^2
&=\int_{r_0}^{\infty}r^{-2}
  \left(\int_0^P g(s-2\log r)\,ds\right)dr\\
&=m^2\int_{r_0}^{\infty}r^{-2}\,dr
=\frac{m^2}{r_0}.
\end{aligned}
\tag{5}
\]
Meanwhile, (3) says
\[
\|\mathcal R\|_{L^2([0,P]\times\{|y|\ge r_0\})}
\le\eta_{r_0}\sqrt{\frac{P}{r_0}}.
\tag{6}
\]
The reverse triangle inequality in this product Hilbert space therefore yields
\[
\begin{aligned}
\|\Omega\|_{L^2([0,P]\times\{|y|\ge r_0\})}
&\ge\frac{m-\eta_{r_0}\sqrt P}{\sqrt{r_0}}\\
&\ge\frac{m}{2\sqrt{r_0}},
\end{aligned}
\tag{7}
\]
where the last line uses (4). Squaring and dividing by \(P\),
\[
\boxed{
\frac1P\int_0^P\|\Omega(s)\|_{L^2_y}^2\,ds
\ge\frac{m^2}{4Pr_0}.
}
\tag{8}
\]
The full-space norm dominates the exterior norm, so no information about the core is needed.

## 3. From vorticity mass to a repeated-phase gradient lower bound

For a divergence-free field with \(\nabla W\in L^2\) and the stated decay,
\[
\|\nabla W(s)\|_2^2
=\|\nabla\times W(s)\|_2^2
 +\|\nabla\cdot W(s)\|_2^2
=\|\Omega(s)\|_2^2.
\tag{9}
\]
The integration-by-parts boundary term vanishes: \(W=O(r^{-1})\), \(\nabla W=O(r^{-2})\), and the boundary area is \(O(r^2)\), leaving an \(O(r^{-1})\) term. Thus (8) implies that some phase \(s_*\in[0,P]\) satisfies
\[
\boxed{
G(s_*):=\|\nabla W(s_*)\|_2
\ge\frac{m}{2\sqrt{Pr_0}}.}
\tag{10}
\]
Relative periodicity repeats this norm at \(s_*+nP\). This is a positive phase-window / subsequence statement; it does not imply \(\inf_sG(s)>0\).

## 4. Transfer through the profile-to-solution stability estimate

Let \(U(s)\) denote the similarity field of the actual smooth solution and suppose the profile-to-solution theorem supplies the full-time convergence
\[
\|\nabla(U(s)-W(s))\|_2\longrightarrow0\qquad(s\to\infty).
\tag{11}
\]
At \(s_n=s_*+nP\), periodicity gives \(G(s_n)=G(s_*)\). For all sufficiently large \(n\), (11) and the reverse triangle inequality imply
\[
\|\nabla U(s_n)\|_2\ge\frac{m}{4\sqrt{Pr_0}}.
\tag{12}
\]
With \(\tau=T-t=Te^{-s}\), the physical scaling is
\[
\|\nabla_xu(t)\|_2=\tau^{-1/4}\|\nabla_yU(s)\|_2.
\]
Consequently, along \(t_n=T-Te^{-(s_*+nP)}\uparrow T\),
\[
\boxed{
\limsup_{t\uparrow T}(T-t)^{1/4}\|\nabla u(t)\|_2
\ge\frac{m}{4\sqrt{Pr_0}}>0.
}
\tag{13}
\]
This rules out a smooth continuation through \(T\), provided the profile, tail, and full-time \(\dot H^1\) stability hypotheses hold. It does not give a positive lower bound at every phase and therefore does not by itself prove a two-sided \((T-t)^{-1/4}\) asymptotic rate.

## 5. Relation to the stronger pointwise tail hypothesis

The pointwise condition used in a uniform-tail argument,
\[
\sup_{s,\theta,r\ge r_0}r^2|\mathcal R(s,r,\theta)|\le\varepsilon_{r_0},
\]
implies
\[
\|\mathcal R(s)\|_{L^2(r\ge r_0)}^2
\le4\pi\varepsilon_{r_0}^2
\int_{r_0}^{\infty}r^{-2}\,dr
=\frac{4\pi\varepsilon_{r_0}^2}{r_0}.
\]
Thus (3) holds with \(\eta_{r_0}=2\sqrt\pi\,\varepsilon_{r_0}\). The converse is false in general: (3) allows phase-localized and angularly localized errors, as long as their product-space \(L^2\) mass is small. This makes (3) a strictly weaker and potentially more accessible certificate target.

## 6. Optional symmetry-coercivity corollary

If a separately verified symmetry lemma gives, on the exact profile's invariant angular subspace,
\[
\|B(s)\|_{L^2(S^2)}^2
\ge\frac{36}{49}\|A(s)\|_{H^1(S^2)}^2,
\]
then with \(M_A^2=\int_0^P\|A(s)\|_{H^1(S^2)}^2\,ds\),
\[
m^2\ge\frac{36}{49}M_A^2,
\qquad
\int_0^P\|\nabla W(s)\|_2^2\,ds
\ge\frac{9}{49r_0}M_A^2.
\]
This corollary is conditional on the exact dihedral symmetry and the mode-removal hypotheses being established by the profile certificate; it is not an independent verification of those hypotheses.

## 7. Proof boundary

The lemma starts from a nonzero leading vorticity coefficient and a phase-averaged tail error bound. It does not prove either one. The numerical certificate, the profile's regularity and pressure bounds, and the stability theorem remain separate proof obligations. The conclusion is a quantitative positive period mass and a repeated-phase gradient blow-up lower bound, not an all-phase rate.

**Classification:** conditional quantitative tail-to-gradient lemma. It strengthens the phase-logic audit by supplying an explicit lower bound for the period mass from a weaker averaged remainder assumption.
