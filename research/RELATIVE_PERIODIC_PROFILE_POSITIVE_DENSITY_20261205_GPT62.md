# Relative-periodic profiles force positive-density Type-I times

**Research note:** 2026-12-05
**Status:** Rigorous conditional consequence of a smooth nonzero relative-periodic profile.

## 1. Setup

Use the reconstruction and notation of the companion blow-up-sequence note:
\[
W(s+S,y)=R W(s,R^{-1}y),\qquad R\in O(3),\quad S>0,
\]
\[
u(t,x)=(T-t)^{-1/2}
W\!\left(\log\frac{T}{T-t},\frac{x}{\sqrt{T-t}}\right).
\]
Assume (W) is smooth and nonzero. Choose ((s_0,y_0)) with
\(W(s_0,y_0)\ne0\). By continuity, there are
\[
0<\delta<S/2,\qquad c>0
\]
such that
\[
|W(s_0+\sigma,y_0)|\ge c
\quad\text{for every }|\sigma|\le\delta.
\tag{1}
\]

## 2. Theorem: a positive-density Type-I lower bound

For (n\ge N), define the similarity-time windows
\[
I_n=(s_0+nS-\delta,\ s_0+nS+\delta)
\]
and their physical-time images
\[
J_n=\left(
T(1-e^{-(s_0+nS-\delta)}),
T(1-e^{-(s_0+nS+\delta)})
\right).
\]
For every (t\in J_n), let
\[
s=\log\frac{T}{T-t}=s_0+nS+\sigma,
\qquad |\sigma|<\delta,
\]
and choose the spatial point
\[
x(t)=\sqrt{T-t}\,R^n y_0.
\]
Iterating the relative-periodicity identity gives
\[
W(s_0+nS+\sigma,R^n y_0)
=R^nW(s_0+\sigma,y_0).
\]
Since (R) is orthogonal, (1) implies
\[
\boxed{\sqrt{T-t}\,\|u(t)\|_{L^\infty}\ge c
\quad\text{for every }t\in\bigcup_{n\ge N}J_n.}
\tag{2}
\]
The windows are disjoint because (2\delta<S). Thus the Type-I lower bound holds on infinitely many full time intervals, not merely along a sequence.

## 3. Logarithmic density

In similarity time, the good set is the periodic union
\[
E_s=\bigcup_{n\ge N}I_n.
\]
Its asymptotic density is exactly
\[
\lim_{L\to\infty}
\frac{|E_s\cap[A,A+L]|}{L}=\frac{2\delta}{S}
\]
for any fixed (A). Since
\[
ds=\frac{dt}{T-t},
\]
this is also the logarithmic-time density of the physical intervals (J_n). In particular, the lower bound (2) recurs at a fixed positive fraction of similarity-time scales.

## 4. Ordinary physical-time density

There is also a uniform positive lower bound for the fraction of every sufficiently short terminal interval occupied by the (J_n).

Let
\[
\varepsilon>0,\qquad s_\varepsilon=\log(T/\varepsilon),
\]
and let (n_\varepsilon) be the least integer (n\ge N) such that
\[
s_0+nS-\delta\ge s_\varepsilon.
\]
All (J_n) for (n\ge n_\varepsilon) lie inside
\((T-\varepsilon,T)). Their lengths are
\[
|J_n|=2T e^{-(s_0+nS)}\sinh\delta.
\]
Summing the geometric series gives
\[
\sum_{n\ge n_\varepsilon}|J_n|
=\frac{2T\sinh\delta}{1-e^{-S}}
e^{-(s_0+n_\varepsilon S)}.
\tag{3}
\]
Minimality of (n_\varepsilon) gives
\[
s_0+n_\varepsilon S
<s_\varepsilon+S+\delta,
\]
so (3) yields
\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac{\left|\left(\bigcup_{n\ge N}J_n\right)
\cap(T-\varepsilon,T)\right|}{\varepsilon}
\ge
\frac{e^{-S}(1-e^{-2\delta})}{1-e^{-S}}>0.
}
\tag{4}
\]
The constant is below one because (2\delta<S). This is a conservative bound; the exact fraction oscillates with the phase of (s_\varepsilon).

## 5. Norm versions

The same argument can be run with continuity of the profile in (L^6) or \(\dot H^1\), rather than pointwise continuity. If, for example,
\[
\|W(s_0+\sigma)\|_6\ge c_6>0
\quad(|\sigma|\le\delta_6),
\]
then on the corresponding windows
\[
(T-t)^{1/4}\|u(t)\|_6\ge c_6.
\]
Likewise, continuity in \(\dot H^1\) gives
\[
(T-t)^{1/4}\|\nabla u(t)\|_2\ge c_1
\]
on a possibly smaller family of windows. Relative rotations preserve these norms.

## 6. Interpretation and limitations

- Nonzero relative periodicity forces a Type-I lower bound on a positive-density set of times near (T), even when (R) has infinite order.
- The ordinary-time density bound (4) is stronger than the existence of a geometric blow-up sequence.
- This conclusion is independent of the Chae–Wolf spatial-decay theorem.
- It assumes the profile is already smooth, nonzero, and relative-periodic. It does not prove profile existence, solve the certificate problem, or independently establish that the reconstructed field solves Navier–Stokes.
- The result does not assert a Type-I lower bound at every time; it identifies a quantitatively large recurrent set of times.

## 7. References

1. L. Alpöge and T. Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Proposition 7.11 and the similarity-variable reconstruction.
2. The companion blow-up-sequence note contains the pointwise blow-up sequence and exact (L^6)/\(\dot H^1\) scaling identities.

The accompanying script checks the geometric-series measure estimate and the density formulas. It does not test a Navier–Stokes solution.
