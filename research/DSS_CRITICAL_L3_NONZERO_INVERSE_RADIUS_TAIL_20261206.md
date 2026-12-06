# Critical L3 obstruction for a nonzero inverse-radius DSS tail

**Date:** 2026-12-06  
**Status:** conditional asymptotic lemma and topology warning; not a contradiction to the proposed blow-up construction.

## 1. The exact critical scaling

For the three-dimensional Navier–Stokes similarity variables
\[
\tau=T-t,\qquad y=x/\sqrt{\tau},\qquad
u(t,x)=\tau^{-1/2}U(s,y),
\]
the change of variables \(dx=\tau^{3/2}dy\) gives
\[
\boxed{\|u(t)\|_{L^3_x}=\|U(s)\|_{L^3_y}.}
\]
Thus global \(L^3\) is exactly scale invariant. A uniform physical \(L^\infty_tL^3_x\) bound is subject to the Escauriaza–Seregin–Šverák endpoint regularity criterion (with its precise solution-class hypotheses).

## 2. Nonzero \(r^{-1}\) asymptotic coefficient forces logarithmic divergence

Fix a similarity phase \(s\). Suppose, in a sufficiently strong angular sense,
\[
W(s,r\omega)=r^{-1}a(s,\omega)+o(r^{-1})
\quad(r\to\infty),
\]
where \(a(s,\cdot)\in L^3(S^2)\) is not zero. For example, it is enough that
\[
\|rW(s,r\cdot)-a(s,\cdot)\|_{L^3(S^2)}\to0.
\]
Then for all sufficiently large \(r\),
\[
\|W(s,r\cdot)\|_{L^3(S^2)}
\ge \tfrac12 r^{-1}\|a(s,\cdot)\|_{L^3(S^2)}.
\]
Consequently polar coordinates imply
\[
\begin{aligned}
\int_{|y|>R}|W(s,y)|^3\,dy
&=\int_R^\infty r^2
  \|W(s,r\cdot)\|_{L^3(S^2)}^3\,dr\\
&\ge c(a)\int_{R_0}^\infty\frac{dr}{r}
=\infty.
\end{aligned}
\]
Therefore \(W(s)\notin L^3(\mathbb R^3)\). The mere upper bound
\(|W|\le C(1+|y|)^{-1}\) does **not** imply this conclusion: a lower asymptotic coefficient (or equivalent nontrivial tail mass) is essential.

## 3. What this does and does not say about a physical solution

If a physical solution has bounded global \(L^3_x\) norm up to \(T\), then its similarity representative \(U(s)\) has the same bounded \(L^3\) norm. Such a solution cannot be globally close to a profile with the above nonzero \(r^{-1}\) tail in a topology that controls the full global \(L^3\) norm.

However, global homogeneous \(\dot H^1\) tracking alone does not control global \(L^3\). This distinction is quantitatively visible by cutting off an inverse-radius tail. Let
\[
W(y)=|y|^{-1}a(y/|y|)+o(|y|^{-1}),
\]
with smooth angular coefficient, and let \(\chi_R(y)=\chi(y/R)\), where \(\chi=1\) on \(B_1\), \(\chi=0\) outside \(B_2\), and \(|\nabla\chi_R|\lesssim R^{-1}\). For the ideal homogeneous tail, direct radial estimates give
\[
\|\nabla((1-\chi_R)W)\|_2^2\lesssim R^{-1},
\qquad
\|\chi_R W\|_3^3\asymp\log R.
\]
The first estimate follows from \(|\nabla W|\lesssim r^{-2}\) and the cutoff annulus term \(|W\nabla\chi_R|\lesssim R^{-2}\); the second follows from the same logarithmic radial integral on \(R_0<r<R\). Thus a truncated, globally \(L^3\) field can approach a non-\(L^3\) inverse-radius profile in global \(\dot H^1\), while its \(L^3\) norm grows without bound. Lower-order asymptotic errors require corresponding derivative bounds for the displayed estimates.

This is precisely why a global \(\dot H^1\)-tracking theorem does not automatically trigger the endpoint \(L^3\) regularity criterion, nor does the endpoint criterion automatically refute a profile whose tail is not in \(L^3\).

## 4. Proof-audit consequences for discretely self-similar blow-up claims

1. Determine whether the actual profile has a nonzero inverse-radius coefficient. Do not infer it from an upper decay bound.
2. Determine the exact topology in which the physical similarity solution approaches the profile: local smooth, global \(\dot H^1\), global \(L^3\), or another space.
3. If the paper claims uniform global \(L^3\) control, compare it with the tail lemma; if the profile is not in \(L^3\), identify the precise step where the asserted topology is reconciled with the tail.
4. If only global \(\dot H^1\) tracking is proved, do not silently upgrade it to global \(L^3\) tracking. The cutoff calculation above shows why such an upgrade is false in general.
5. Conversely, do not claim that an inverse-radius tail proves blow-up. It is an obstruction to global \(L^3\) membership of the profile, not a construction of a Navier–Stokes solution or a proof of the full theorem.

## 5. Scope

This note supplies a conditional critical-space obstruction and a concrete topology-separation example. It does not establish that the Alpöge–Buckmaster profile has a nonzero \(r^{-1}\) coefficient, does not audit the certificate, and does not establish or refute their theorem. The decisive next input is the actual far-field asymptotic expansion and the exact norm of the profile-stability estimate.
