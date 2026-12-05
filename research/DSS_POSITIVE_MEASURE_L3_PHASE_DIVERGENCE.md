# Positive-measure phase divergence of the critical \(L^3\) norm

**Date:** 2026-12-05
**Status:** conditional profile theorem; it strengthens the period-averaged \(L^3\) tail divergence, but does not construct a profile or prove blow-up.

## 1. Hypotheses and notation

Let \(W(s,y)\) be a smooth backward discretely self-similar profile with similarity period \(P>0\), periodic up to a fixed orthogonal isometry. Thus for some \(Q\in O(3)\),
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the uniform Type-I profile bound
\[
|W(s,y)|\le \frac{C_W}{1+|y|},
\qquad C_W>0,
\]
and the positive every-sphere trace bound
\[
S(R):=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds
\ge \frac L2,\qquad R\ge R_*\ge1,
\]
for some \(L>0\).

Set
\[
c_3=(4\pi P)^{-1/2}(L/2)^{3/2}
=\frac{L^{3/2}}{4\sqrt{2\pi P}},
\qquad
b_3=\frac{c_3}{P},
\qquad
C_U=4\pi C_W^3.
\]
The quantity \(b_3\) is the lower bound on the period-mean logarithmic \(L^3\)-tail growth, while \(C_U\) is a uniform phasewise upper bound for that normalized growth.

## 2. Sphere and annulus estimates

Define
\[
M_2(R)=\int_0^P\int_{\mathbb S^2}|W(s,R\theta)|^2\,d\theta\,ds.
\]
Since \(S(R)=R^2M_2(R)\),
\[
M_2(R)\ge \frac{L}{2R^2}.
\]
Hölder on the finite-measure space \([0,P]\times\mathbb S^2\), of measure \(4\pi P\), gives
\[
\int_0^P\int_{\mathbb S^2}|W(s,R\theta)|^3\,d\theta\,ds
\ge (4\pi P)^{-1/2}M_2(R)^{3/2}
\ge c_3R^{-3}.
\]

For \(R\ge R_*\), put
\[
A_R(s)=\int_{R_*<|y|<R}|W(s,y)|^3\,dy.
\]
Integrating the sphere estimate radially,
\[
\int_0^P A_R(s)\,ds
\ge c_3\log(R/R_*).
\tag{2.1}
\]
On the other hand, the Type-I bound gives, phase by phase,
\[
\begin{aligned}
A_R(s)
&\le 4\pi C_W^3\int_{R_*}^{R}\frac{r^2}{(1+r)^3}\,dr\\
&\le 4\pi C_W^3\log(R/R_*)
=C_U\log(R/R_*),
\end{aligned}
\tag{2.2}
\]
because \(r^2/(1+r)^3\le r^{-1}\).

Equations (2.1)–(2.2) imply the consistency condition
\[
0<b_3\le C_U.
\tag{2.3}
\]
If (2.3) fails, the assumed positive trace and Type-I upper bound cannot both hold.

## 3. Positive-measure phase theorem

**Theorem.** Under the hypotheses above, there exists a measurable, \(P\)-periodic set \(E\subset[0,P)\) such that
\[
\boxed{
\frac{|E|}{P}\ge
\frac{b_3}{2C_U-b_3}
=
\frac{c_3}{2PC_U-c_3}>0
}
\tag{3.1}
\]
and
\[
\boxed{
\int_{|y|>R_*}|W(s,y)|^3\,dy=\infty
\quad\text{for every }s\in E.
}
\tag{3.2}
\]

### Proof

Take \(R_n=R_*e^n\) and define
\[
g_n(s)=\frac{A_{R_n}(s)}{n},\qquad n=1,2,\ldots.
\]
Equations (2.1)–(2.2) show
\[
0\le g_n(s)\le C_U,
\qquad
\frac1P\int_0^P g_n(s)\,ds\ge b_3.
\tag{3.3}
\]

Let \(h(s)=\limsup_{n\to\infty}g_n(s)\). Since \(C_U-g_n\ge0\), Fatou's lemma applied to \(C_U-g_n\) gives the reverse-Fatou inequality
\[
\frac1P\int_0^P h(s)\,ds
\ge \limsup_{n\to\infty}\frac1P\int_0^P g_n(s)\,ds
\ge b_3.
\tag{3.4}
\]
Also \(0\le h\le C_U\).

Set
\[
E=\{s\in[0,P):h(s)\ge b_3/2\},
\qquad
\delta=|E|/P.
\]
Using \(h<b_3/2\) off \(E\) and \(h\le C_U\) on \(E\), (3.4) yields
\[
b_3
\le \frac1P\int_0^P h(s)\,ds
\le \frac{b_3}{2}(1-\delta)+C_U\delta.
\]
Rearranging proves (3.1).

For every \(s\in E\), the definition of limsup implies that \(g_n(s)\ge b_3/4\) for infinitely many \(n\). Along that subsequence,
\[
A_{R_n}(s)\ge \frac{b_3}{4}n\longrightarrow\infty.
\]
Since \(A_R(s)\) is nondecreasing in \(R\), its limit is infinite. This proves (3.2).

Finally, relative periodicity up to \(Q\in O(3)\) preserves radial annuli and \(|W|\), so every \(A_R\), every \(g_n\), and \(E\) are \(P\)-periodic. \(\square\)

## 4. Sharpness of the measure estimate

The factor \(b_3/(2C_U-b_3)\) is the optimal lower bound obtainable from only
\[
0\le h\le C_U,\qquad P^{-1}\int_0^P h\ge b_3.
\]
At the extremal two-level configuration, \(h=b_3/2\) off \(E\) and \(h=C_U\) on \(E\), equality holds in the measure inequality. This establishes sharpness of the measure-theoretic step, not sharpness among Navier–Stokes profiles.

## 5. Physical-time consequence

For the backward similarity representation
\[
u(t,x)=(T-t)^{-1/2}
W\!\left(s(t),\frac{x-x_0}{\sqrt{T-t}}\right),
\qquad
s(t)=s_0-\\log(T-t),
\]
critical scaling gives
\[
\|u(t)\|_{L^3_x}=\|W(s(t))\|_{L^3_y}.
\]
The set \(E\) repeats every similarity period and has positive measure in each period. The physical similarity representation uses the same logarithmic clock as the backward profile equation. With `tau = T-t`, `s = s_0 - log(tau)`, and `y = (x-x_0)/sqrt(tau)`, one has `ds/dt = 1/tau` and `dy/dt = y/(2 tau)`. These are exactly the coefficients that produce the profile drift `partial_s W + (W + y dot grad W)/2`. A factor `1/2` in front of `log(tau)` would instead produce `(partial_s W)/2` and is incompatible with the profile equation used here.

The monotone smooth map \(s\mapsto t\) therefore sends it to positive-measure time sets in every logarithmic time period, accumulating at \(T\). Thus the exact DSS profile solution fails the \(L^\infty_tL^3_x\) endpoint bound on positive-measure time sets, not merely at an exceptional set of phases.

This is consistent with the Escauriaza–Seregin–Šverák endpoint continuation criterion: a singular candidate cannot have a bounded critical \(L^\infty_tL^3_x\) norm.

## 6. Scope and next obligations

This theorem:
1. strengthens period-averaged \(L^3\)-tail divergence to a quantitative positive-measure set of phases with infinite spatial \(L^3\) norm;
2. uses only the positive spherical trace, the uniform Type-I pointwise bound, finite-measure Hölder, and reverse Fatou;
3. does not prove that every phase has infinite \(L^3\) norm;
4. does not construct the DSS profile, verify the Alpöge–Buckmaster numerical certificate, transfer the profile estimate to the localized finite-energy solution, or prove blow-up.

The next PDE-level question is whether the quantitative phase set and its annular mass lower bounds can be propagated through the finite-window localization/stable-slice construction without losing the critical \(L^3\) information.
