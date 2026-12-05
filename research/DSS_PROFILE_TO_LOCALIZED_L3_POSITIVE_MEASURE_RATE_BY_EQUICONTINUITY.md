# Positive-measure-time critical-L3 rate from annular phase equicontinuity

**Date:** 2026-12-05  
**Status:** conditional analytic improvement; the profile and pressure derivative bounds must be verified against the exact DSS profile theorem.  
**Depends on:** the phase-averaged annular lower bound, Type-I profile decay, and the finite-codimension \(\dot H^1\) tracking estimate.

## 1. Main observation

The finite-block argument proves essential \(L^3\) unboundedness without a rate. A stronger positive-measure-time rate can be obtained without a pointwise radial trace limit if the annular averages are equi-Lipschitz in the DSS phase.

The key compactness step is Arzelà–Ascoli: a uniformly bounded, equi-Lipschitz sequence of phase functions has a uniformly convergent subsequence. The phase-average lower bound then passes to its limit and produces one fixed positive-measure phase set on which every sufficiently late annulus in that subsequence has large mass.

## 2. Profile hypotheses imply a uniform phase-Lipschitz bound

Let \(W\) solve the backward DSS profile equation
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume uniformly over one DSS period
\[
|W(s,y)|\le\frac{C_0}{1+|y|},\qquad
|\nabla W(s,y)|\le\frac{C_1}{(1+|y|)^2},
\]
\[
|\nabla^2W(s,y)|\le\frac{C_2}{(1+|y|)^3},\qquad
|\nabla q(s,y)|\le\frac{C_3}{1+|y|}.
\tag{2.1}
\]
The profile equation then gives
\[
|\partial_sW(s,y)|
\le |\Delta W|+\frac12|W|
+\frac12|y||\nabla W|+|W||\nabla W|+|\nabla q|
\le\frac{C_4}{1+|y|}.
\tag{2.2}
\]

For \(A_n=\{R_*<|y|<R_*e^n\}\), define
\[
g_n(s)=\frac1n\int_{A_n}|W(s,y)|^3\,dy.
\]
Differentiating on the finite annulus and using (2.1)–(2.2),
\[
\begin{aligned}
|g_n'(s)|
&\le\frac3n\int_{A_n}|W|^2|\partial_sW|\,dy\\
&\le\frac{C}{n}\int_{R_*}^{R_*e^n}
\frac{r^2}{(1+r)^3}\,dr\\
&\le C_*,
\end{aligned}
\tag{2.3}
\]
where \(C_*\) is independent of \(n\). More explicitly, if \(|\Delta W|\le C_\Delta(1+r)^{-3}\), one may take
\[
C_4=C_\Delta+\tfrac12C_0+\tfrac12C_1+C_0C_1+C_3,
\qquad C_*=16\pi C_0^2C_4.
\]
The last integral bound follows by splitting at \(r=1\): the bounded inner contribution is at most \(1/3\), and for \(r\ge1\), \(r^2/(1+r)^3\le1/r\).

Thus \(\{g_n\}\) is equi-Lipschitz on \([0,P]\). The Type-I bound also gives a uniform upper bound
\[
0\le g_n(s)\le C_U.
\tag{2.4}
\]

## 3. A fixed positive-measure phase set for a subsequence of all large annuli

Assume the phase-tail estimate from `DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md`:
\[
\frac1P\int_0^P g_n(s)\,ds\ge b_3>0
\qquad(n\ge n_0).
\tag{3.1}
\]
By Arzelà–Ascoli, there are integers \(n_j\to\infty\) and a Lipschitz periodic function \(g_\infty\) such that
\[
g_{n_j}\longrightarrow g_\infty
\quad\text{uniformly on }[0,P].
\tag{3.2}
\]
Passing to the limit in (3.1) and (2.4),
\[
0\le g_\infty\le C_U,
\qquad
\frac1P\int_0^P g_\infty(s)\,ds\ge b_3.
\]
Fix \(0<\alpha<\beta<b_3\), and define
\[
F_\beta=\{s\in[0,P):g_\infty(s)>\beta\}.
\]
The scalar envelope inequality yields
\[
\boxed{
\frac{|F_\beta|}{P}
\ge\frac{b_3-\beta}{C_U-\beta}>0.
}
\tag{3.3}
\]
Uniform convergence in (3.2) implies that, for all sufficiently large \(j\),
\[
\boxed{
g_{n_j}(s)>\alpha
\quad\text{for every }s\in F_\beta.
}
\tag{3.4}
\]
This gives one fixed positive-measure phase set working for every annulus in the extracted subsequence. No pointwise radial trace limit is required.

## 4. Transfer to positive-measure physical-time sets

Assume the finite-codimension tracking estimate yields
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s},
\qquad 0<\kappa<1/4.
\]
Choose \(m_\kappa>0\) so that \(C_{\rm ann}e^{-m_\kappa}\le e^{-1}\). For each large \(j\), put
\[
k_j=\left\lceil
\frac{(n_j/2+m_\kappa)/\kappa}{P}
\right\rceil.
\]
For \(\theta\in F_\beta\), set \(s=\theta+k_jP\). Then
\[
\frac{n_j/2+m_\kappa}{\kappa}
\le s<
\frac{n_j/2+m_\kappa}{\kappa}+2P.
\tag{4.1}
\]
By DSS recurrence, the radial annulus mass at phase \(s\) equals that at phase \(\theta\). Equation (3.4) gives
\[
\|W(s)\|_{L^3(A_{n_j})}>(\alpha n_j)^{1/3}.
\]
The tracking error is at most \(e^{-1}\), so
\[
\boxed{
\|u(1-e^{-s})\|_3
\ge(\alpha n_j)^{1/3}-e^{-1}
\quad(\theta\in F_\beta).
}
\tag{4.2}
\]

Define
\[
\mathcal T_j=
\{1-e^{-(\theta+k_jP)}:\theta\in F_\beta\}.
\]
It has positive physical-time measure:
\[
\boxed{
|\mathcal T_j|
\ge |F_\beta|e^{-(k_j+1)P}>0.
}
\tag{4.3}
\]
By (4.1), \(s=n_j/(2\kappa)+O(1)\) uniformly on this set. Hence
\[
\boxed{
\liminf_{j\to\infty}
\inf_{t\in\mathcal T_j}
\frac{\|u(t)\|_3^3}{\log(1/(1-t))}
\ge2\alpha\kappa.
}
\tag{4.4}
\]
Letting \(\alpha,\beta\uparrow b_3\) and \(\kappa\uparrow1/4\) gives the conditional coefficient \(b_3/2\) on positive-measure time sets.

This is stronger than the fixed-phase sequence result: the same limiting logarithmic coefficient is realized on positive-measure time sets, not only on a null sequence.

## 5. Exact verification obligations

The compactness and transfer argument is rigorous once the following profile inputs are established with constants uniform over one DSS period:

1. The velocity derivative bounds in (2.1) and the decaying pressure normalization; the separate [pressure-kernel lemma](DSS_PRESSURE_GRADIENT_DECAY_FROM_PROFILE_TAILS.md) derives the required pressure decay under that normalization.
2. Differentiability of \(g_n\) in \(s\) and validity of differentiation under the finite-annulus integral.
3. The phase-average lower bound (3.1) for all sufficiently large \(n\).
4. The exact DSS recurrence preserving radial annuli.
5. The finite-codimension \(\dot H^1\) tracking estimate with \(\kappa<1/4\).

The pressure-gradient decay must not be assumed merely from the velocity decay; it must be derived from the pressure equation and the profile's actual regularity.

## 6. Reproducibility

`check_dss_profile_to_localized_l3_equi_continuity.py` checks the exact-rational measure, subsequence-uniformity margin, period-ceiling schedule, positive physical-time measure, and limiting coefficient. It does not prove the PDE derivative bounds, Arzelà–Ascoli compactness, or the profile/stability hypotheses.
