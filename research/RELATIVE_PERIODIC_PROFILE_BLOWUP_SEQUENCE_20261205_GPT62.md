# Relative-periodic profiles force a finite-time blow-up sequence

**Research note:** 2026-12-05
**Status:** Rigorous conditional implication; does not verify existence of the profile or the numerical certificate.

## 1. Setup

Let (T>0), (S>0), and (R\in O(3)). Suppose a smooth profile
\[
W:\mathbb R\times\mathbb R^3\to\mathbb R^3
\]
is nonzero and relative-periodic:
\[
W(s+S,y)=R\,W(s,R^{-1}y).
\tag{1}
\]
Define the physical field for (t<T) by
\[
u(t,x)=(T-t)^{-1/2}
W\!\left(\log\frac{T}{T-t},\frac{x}{\sqrt{T-t}}\right).
\tag{2}
\]
The profile may solve the Navier–Stokes profile equation, but the implication below only uses (1), smoothness, and nonvanishing. In the paper's Proposition 7.11 notation, the profile is initially written as a period-1 map of \(\theta\); set \(W(s,y)=W_{\mathrm{paper}}(s/S,y)\) to obtain the period-\(S\) variable used here.

## 2. Theorem: explicit blow-up sequence

There are sequences (t_n\uparrow T) and (x_n\to0) such that
\[
|u(t_n,x_n)|\to\infty.
\]
More precisely, choose ((s_0,y_0)) with (W(s_0,y_0)\ne0), and set
\[
s_n=s_0+nS,\qquad
t_n=T(1-e^{-s_n}),\qquad
x_n=\sqrt{T e^{-s_n}}\,R^n y_0,
\tag{3}
\]
for all sufficiently large (n) (so (s_n>0)). Then
\[
u(t_n,x_n)=T^{-1/2}e^{s_n/2}R^nW(s_0,y_0),
\tag{4}
\]
and therefore
\[
|u(t_n,x_n)|
=T^{-1/2}e^{(s_0+nS)/2}|W(s_0,y_0)|
\longrightarrow\infty.
\tag{5}
\]
At the same time,
\[
|x_n|=\sqrt{T}\,e^{-s_n/2}|y_0|\longrightarrow0,
\qquad t_n\uparrow T.
\]

### Proof

Iterating (1) gives
\[
W(s_0+nS,R^n y_0)=R^nW(s_0,y_0).
\tag{6}
\]
For the points in (3), the similarity variables in (2) are exactly
\[
\log\frac{T}{T-t_n}=s_n,
\qquad
\frac{x_n}{\sqrt{T-t_n}}=R^n y_0.
\]
Substitution of (6) into (2) proves (4). Orthogonality of (R) preserves vector magnitude, so (5) follows. This argument does not require (R) to have finite order.

## 3. Exact norm growth along the same sequence

Relative periodicity and orthogonality also preserve spatial (L^p) norms and the homogeneous (H^1) seminorm:
\[
\|W(s_n)\|_{L^p}=\|W(s_0)\|_{L^p},
\qquad
\|\nabla W(s_n)\|_{L^2}=\|\nabla W(s_0)\|_{L^2}.
\]
Whenever the indicated norms are finite,
the reconstruction (2) therefore gives
\[
\|u(t_n)\|_{L^p}
=(T-t_n)^{\frac{3}{2p}-\frac12}\|W(s_0)\|_{L^p},
\tag{7}
\]
and
\[
\|\nabla u(t_n)\|_{L^2}
=(T-t_n)^{-1/4}\|\nabla W(s_0)\|_{L^2}.
\tag{8}
\]
In particular,
\[
\|u(t_n)\|_{L^6}
=(T-t_n)^{-1/4}\|W(s_0)\|_{L^6}.
\tag{9}
\]
If (W(s_0)\in\dot H^1\cap L^6) is nonzero, then
\(\|\nabla W(s_0)\|_2>0): a function with zero gradient is constant, and the only constant in (L^6(\mathbb R^3)) is zero. Thus (8) is a genuine divergence, not merely a formal scaling identity.

The pointwise sequence (5) already proves loss of boundedness. Equations (8)–(9) additionally give exact ( (T-t_n)^{-1/4} ) growth in the (\dot H^1) and (L^6) norms when the profile belongs to the corresponding spaces.

## 4. Unrotated DSS and the Chae–Wolf decay corollary

When (R=I), (1) is ordinary period-(S) recurrence. Put
\[
v(x,\tau)=u(T+\tau,x),\qquad \tau<0,
\qquad \lambda=e^{S/2}>1.
\]
Then (s(T+\lambda^2\tau)=s(T+\tau)-S), and the spatial similarity variable is unchanged under ((x,\tau)\mapsto(\lambda x,\lambda^2\tau)). Consequently
\[
v(x,\tau)=\lambda v(\lambda x,\lambda^2\tau).
\tag{10}
\]
If, in addition, (v\in C((-infty,0);L^6(\mathbb R^3))\cap C^\infty(\mathbb R^3\times(-\infty,0))), the hypotheses of Chae–Wolf, Theorem 1.1, apply with (p=6). Their theorem yields
\[
|u(t,x)|\le\frac{C}{\sqrt{T-t}+|x|}.
\tag{11}
\]
The profile continuity into the paper's (X\hookrightarrow L^6), together with Proposition 7.11's smoothness bootstrap, supplies these hypotheses in the unrotated case.

For a finite-order rotation (R^m=I), apply the same argument after (m) periods, with period (mS) and DSS factor (e^{mS/2}). For an arbitrary infinite-order rotation, (10) does not follow from (1) alone; the explicit blow-up sequence (3)–(5) nevertheless remains valid.

**Logical separation:** Chae–Wolf is used here for the spatial Type-I upper bound (11), not for the basic blow-up implication. Nonzero relative periodicity already gives (5), including when the recurrence rotates.

## 5. Scope and audit status

- This is a conditional lemma about the profile-to-physical-solution step.
- It does not establish existence of a nonzero profile.
- It does not verify the computer-assisted certificate or any estimates used to construct the profile.
- It does not replace the weak-to-smooth argument needed to prove that the reconstructed field is a classical Navier–Stokes solution.
- It does make the final implication from a smooth nonzero relative-periodic profile to finite-time unboundedness explicit, with a sequence approaching the singular point.

## 6. References

1. L. Alpöge and T. Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Proposition 7.11 and §7.10, especially the physical reconstruction and DSS relation.
2. D. Chae and J. Wolf, *On the regularity of discretely self-similar solutions to the Navier–Stokes equations*, arXiv:1610.09464, Theorem 1.1: https://arxiv.org/abs/1610.09464

The numerical script accompanying this note checks only the scaling and recurrence identities on smooth synthetic profiles. It is not a PDE solver and does not certify the existence of a Navier–Stokes profile.
