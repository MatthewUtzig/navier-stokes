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

## 3. Optimal phase-measure / tail-growth tradeoff

Take \(R_n=R_*e^n\) and define
\[
g_n(s)=\frac{A_{R_n}(s)}{n},\qquad n=1,2,\ldots,
\qquad
h(s)=\limsup_{n\to\infty}g_n(s).
\]
Equations (2.1)–(2.2) give
\[
0\le g_n(s)\le C_U,
\qquad
\frac1P\int_0^P g_n(s)\,ds\ge b_3.
\tag{3.1}
\]
Applying Fatou's lemma to \(C_U-g_n\ge0\) yields
\[
\frac1P\int_0^P h(s)\,ds
\ge \limsup_{n\to\infty}\frac1P\int_0^P g_n(s)\,ds
\ge b_3,
\qquad 0\le h\le C_U.
\tag{3.2}
\]

**Theorem.** For every threshold \(0\le\alpha<b_3\), define the measurable phase set
\[
E_\alpha=\{s\in[0,P):h(s)>\alpha\},
\qquad \delta_\alpha=|E_\alpha|/P.
\]
Then
\[
\boxed{
\delta_\alpha\ge
\frac{b_3-\alpha}{C_U-\alpha}.
}
\tag{3.3}
\]
For every \(s\in E_\alpha\),
\[
\limsup_{n\to\infty}
\frac{1}{n}
\int_{R_*<|y|<R_*e^n}|W(s,y)|^3\,dy
>\alpha.
\tag{3.4}
\]
Consequently,
\[
\boxed{
\int_{|y|>R_*}|W(s,y)|^3\,dy=\infty
\quad\text{for every }s\in E_\alpha.
}
\tag{3.5}
\]

In particular, the positive-divergence set \(E_0=\{h>0\}\) satisfies the stronger measure bound
\[
\boxed{
\frac{|E_0|}{P}\ge\frac{b_3}{C_U}
=\frac{c_3}{PC_U}>0.
}
\tag{3.6}
\]
The choice \(\alpha=b_3/2\) recovers the earlier quantitative-growth bound
\[
\frac{|E_{b_3/2}|}{P}\ge
\frac{b_3}{2C_U-b_3}.
\]
Thus (3.3) gives a continuum of measure-versus-growth tradeoffs: smaller positive thresholds yield larger guaranteed phase sets, while larger thresholds guarantee faster logarithmic annular growth on a smaller set.

### Proof

For \(E_\alpha\), one has \(h\le\alpha\) on its complement and \(h\le C_U\) on \(E_\alpha\). Combining this with (3.2),
\[
b_3
\le \frac1P\int_0^P h(s)\,ds
\le \alpha(1-\delta_\alpha)+C_U\delta_\alpha.
\]
Rearranging proves (3.3).

If \(s\in E_\alpha\), then \(\limsup_n g_n(s)>\alpha\). For \(\alpha>0\), infinitely many \(n\) satisfy \(g_n(s)>\alpha\), so \(A_{R_n}(s)>\alpha n\) along that subsequence. For \(\alpha=0\), \(h(s)>0\) gives infinitely many \(n\) with \(g_n(s)>h(s)/2\), again forcing \(A_{R_n}(s)\to\infty\) along a subsequence. Since \(A_R(s)\) is nondecreasing in \(R\), its limit is infinite, proving (3.5).

Relative periodicity up to \(Q\in O(3)\) preserves radial annuli and \(|W|\). Hence every \(A_R\), \(g_n\), \(h\), and \(E_\alpha\) is \(P\)-periodic. \(\square\)

## 4. Optimality of the tradeoff

The bound (3.3) is optimal using only the scalar information
\[
0\le h\le C_U,\qquad P^{-1}\int_0^P h\ge b_3.
\]
For a fixed \(0\le\alpha<b_3\), take \(h=\alpha\) off a set of normalized measure
\[
\delta_\alpha=\frac{b_3-\alpha}{C_U-\alpha},
\]
and \(h=C_U\) on that set. Then the mean is exactly \(b_3\), \(E_\alpha\) is precisely the high-value set, and equality holds in (3.3). At \(\alpha=0\), this extremizer is \(h=0\) off \(E_0\) and \(h=C_U\) on \(E_0\), giving the optimal positive-divergence-set bound \(b_3/C_U\).

This is sharpness among abstract scalar envelopes, not sharpness among Navier–Stokes profiles. The earlier factor \(b_3/(2C_U-b_3)\) is the \(\alpha=b_3/2\) member of the tradeoff family; it is not the strongest measure bound for the set of all divergent phases.

## 5. Physical-time consequence

Use the Alpöge–Buckmaster similarity convention
\[
u(t,x)=(T-t)^{-1/2}
W\!\left(s(t),\frac{x-x_0}{\sqrt{T-t}}\right),
\qquad
s(t)=\log\frac{T}{T-t}.
\]
Critical scaling gives
\[
\|u(t)\|_{L^3_x}=\|W(s(t))\|_{L^3_y}.
\]
The positive-divergence set \(E_0=\{h>0\}\) repeats every similarity period and has normalized measure at least \(b_3/C_U\). Each \(E_\alpha\) with \(0<\alpha<b_3\) also repeats every period and has the sharper tail-growth property (3.4). Since \(s\mapsto t=T(1-e^{-s})\) is smooth and strictly increasing, it sends each positive-measure phase set to a positive-measure time set in every logarithmic time period, accumulating at \(T\). Thus the exact DSS profile solution fails the \(L^\infty_tL^3_x\) endpoint bound on positive-measure time sets, not merely at an exceptional set of phases.

This is consistent with the Escauriaza–Seregin–Šverák endpoint continuation criterion: a singular candidate cannot have a bounded critical \(L^\infty_tL^3_x\) norm.

## 6. Scope and next obligations

This theorem:
1. improves the guaranteed measure of the set of all divergent phases to \(b_3/C_U\);
2. gives the full optimal scalar-envelope tradeoff \((b_3-\alpha)/(C_U-\alpha)\) between phase measure and a positive logarithmic annular-growth threshold;
3. uses only the positive spherical trace, the uniform Type-I pointwise bound, finite-measure Hölder, and reverse Fatou;
4. does not prove that every phase has infinite \(L^3\) norm;
5. does not construct the DSS profile, verify the Alpöge–Buckmaster numerical certificate, or independently prove blow-up.

The finite-energy transfer gap is addressed conditionally in DSS_PROFILE_TO_LOCALIZED_L3_BLOWUP_TRANSFER.md. That note uses the exponential \(\dot H^1\) convergence in Theorem 1.1 and a diagonal annulus/time selection to obtain a logarithmic \(L^3\) lower bound along a sequence. The remaining major obligation is to verify the profile and its certificate, including the strong-profile tail hypotheses needed for automatic trace positivity.

## 7. Automatic trace positivity for nonzero strong profiles

The assumption \(S(R)\ge L/2\) is not an independent hypothesis if the stronger decay bounds
\[
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2},
\qquad
|\nabla q(s,y)|\le C_q(1+|y|)^{-3}
\]
hold in addition to the Type-I velocity bound and the profile equation.

The companion radial-flux identity and the quantitative spherical-trace theorem give
\[
|S(R)-L|\le \frac{K}{R^2},
\qquad
K=6\nu C_G+\frac32C_{\mathcal R},
\]
where
\[
C_G=4\pi P C_\nabla^2,
\quad
C_{q,*}=(\pi+\tfrac12)C_q,
\]
\[
C_{\mathcal R}
=8\pi P C_W^3
+16\pi P C_W C_{q,*}
+16\pi\nu P C_W C_\nabla.
\]
The corrected finite-part expansion and the endpoint-criterion closure in DSS_POSITIVE_TRACE_ESS_CLOSURE_20261206.md show that every nonzero profile in this strong class has \(L>0\).

For such a nonzero profile, one may choose
\[
R_*=\max\left(1,\sqrt{\frac{2K}{L}}\right),
\]
which guarantees \(S(R)\ge L/2\) for every \(R\ge R_*\). The positive-measure theorem therefore applies to every nonzero strong profile in this class.

Combining \(b_3=c_3/P\), \(c_3=L^{3/2}/(4\sqrt{2\pi P})\), and \(C_U=4\pi C_W^3\), the positive-divergence set has the explicit lower bound
\[
\boxed{
\frac{|E_0|}{P}
\ge\frac{b_3}{C_U}
=\frac{L^{3/2}}{16\sqrt2\,\pi^{3/2}P^{3/2}C_W^3}.
}
\]
The exact no-log pressure-gradient estimate in this section is stronger than necessary and may require additional cancellation. Section 8.1 derives the weaker logarithmic bound from the profile's second-derivative decay, and Section 8 shows that this is already sufficient for automatic positive-trace activation.


## 8. Logarithmic pressure-tail robustness

The automatic-trace argument survives a logarithmic loss in the pressure-gradient decay. Keep the velocity and derivative bounds
\[
|W|\le C_W(1+|y|)^{-1},
\qquad
|\nabla W|\le C_\nabla(1+|y|)^{-2},
\]
but weaken the pressure hypothesis to
\[
|\nabla q(s,y)|
\le C_q(1+|y|)^{-3}\log(2+|y|),
\]
uniformly in similarity time.

Radial integration gives a time-dependent pressure gauge \(c(s)\) with
\[
|q(s,y)-c(s)|
\le C_{q,\log}(1+|y|)^{-2}\log(2+|y|).
\]
The pressure boundary flux is therefore \(O(R^{-1}\log R)\); the viscous and convective boundary terms remain \(O(R^{-1})\). Hence the exact radial energy identity has
\[
\mathcal R(R)=O(R^{-1}\log R).
\]
Since the derivative bound gives \(G_\infty-G(R)=O(R^{-1})\), the same finite-part argument yields
\[
E(R)=LR+4\nu G_\infty
+O\!\left(\frac{\log R}{R}\right),
\]
and
\[
\boxed{
S(R)=L+O\!\left(\frac{\log R}{R^2}\right).
}
\]
As before, \(L\ge0\). If \(L=0\), the corrected expansion gives \(E(R)\to4\nu G_\infty<\infty\); nonnegativity alone does not force \(G_\infty=0\). Instead, the similarity-time \(L^2\) energy inequality and the Escauriaza--Seregin--Sverak endpoint criterion in DSS_POSITIVE_TRACE_ESS_CLOSURE_20261206.md exclude \(L=0\) for a nonzero profile. Thus \(L>0\), and (3.2) gives \(S(R)\ge L/2\) for all sufficiently large \(R\).

Section 8.1 derives this logarithmic pointwise pressure-gradient bound from the profile equation, pressure Poisson equation, and the velocity/first-/second-derivative decay. Thus within the paper's strong profile class, positive trace is automatic for every nonzero profile; the remaining gate is profile and certificate existence.


### 8.1. The logarithmic pressure-gradient bound follows from the profile decay

The logarithmic pressure hypothesis in Section 8 can be derived from the profile's velocity and derivative bounds. Let
\[
f_{ij}=W_iW_j,\qquad g_{kij}=\partial_k f_{ij}.
\]
The profile bounds
\[
|W|\lesssim(1+r)^{-1},\quad
|\nabla W|\lesssim(1+r)^{-2},\quad
|\nabla^2W|\lesssim(1+r)^{-3}
\]
give, uniformly in similarity time,
\[
|g|\lesssim(1+r)^{-3},\qquad
|\nabla g|\lesssim(1+r)^{-4}.
\]
Taking the divergence of the profile equation gives the usual pressure Poisson equation
\[
-\Delta q=\partial_i\partial_j f_{ij},
\]
hence, modulo the harmless sign convention,
\[
\nabla q=R_iR_j(\nabla f_{ij}),
\]
where \(R_iR_j\) is a Calderón–Zygmund operator with kernel \(K_{ij}(z)\) satisfying
\[
|K_{ij}(z)|\lesssim |z|^{-3},
\qquad
\int_{\mathbb S^2}K_{ij}(\theta)\,d\theta=0.
\]

Fix \(x\) with \(R=|x|\ge4\), and split the singular integral into \(|x-y|<R/2\) and its complement.

- **Near region.** The mean-zero property permits subtraction of \(g(x)\). Since \(|y|\simeq R\) there, the derivative bound gives
  \[
  |g(y)-g(x)|\lesssim R^{-4}|x-y|.
  \]
  Integrating \(|x-y|^{-3}\cdot R^{-4}|x-y|\) over a ball of radius \(R/2\) gives \(O(R^{-3})\). The local delta contribution, if present in the Riesz kernel representation, is also \(O(R^{-3})\).

- **Far region with \(|y|\le2R\).** The kernel is \(O(R^{-3})\) away from its singularity. Since \(g(y)=O((1+|y|)^{-3})\),
  \[
  \int_{|y|\le2R}|g(y)|\,dy=O(1+\log R),
  \]
  so this contribution is \(O(R^{-3}\log R)\).

- **Far region with \(|y|>2R\).** Here \(|x-y|\simeq|y|\), and the absolute integral is bounded by
  \[
  C\int_{2R}^{\infty}r^{-3}r^{-3}r^2\,dr
  =O(R^{-3}).
  \]

Combining the regions, and absorbing the bounded core \(R<4\) into the constant, yields
\[
\boxed{
|\nabla q(s,y)|
\le C_q(1+|y|)^{-3}\log(2+|y|).
}
\]
The constant is uniform in \(s\) when the profile decay bounds are uniform in \(s\).

Consequently the logarithmic pressure-tail hypothesis of Section 8 follows from the velocity, first-derivative, and second-derivative decay stated for the DSS profile (in particular, the second-derivative consequence recorded in Alpöge–Buckmaster, Remark 1.2). The pressure gauge then satisfies \(q-c(s)=O(r^{-2}\log r)\), the radial boundary remainder is \(O(r^{-1}\log r)\), and the corrected finite-part expansion plus similarity-time \(L^2\)/ESS closure in DSS_POSITIVE_TRACE_ESS_CLOSURE_20261206.md establishes \(L>0\).

**Conclusion:** within the paper's strong profile class, positive spherical trace is automatic for every nonzero profile. The remaining issue is verifying the exact profile and its numerical certificate; the trace argument is conditional on the stated strong-profile decay and pressure estimates.
