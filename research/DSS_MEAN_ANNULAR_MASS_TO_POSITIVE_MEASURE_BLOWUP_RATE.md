# Direct transfer from mean annular mass to positive-measure blowup rate

**Date:** 2026-12-05  
**Status:** conditional theorem; no phase equicontinuity or pointwise radial trace limit is required.  
**Key question:** does the existing DSS radial-flux argument give a positive phase-averaged annular lower bound along an unbounded sequence of annulus indices?

## 1. Setup

Let
\[
g_n(s)=\frac1n\int_{A_n}|W(s,y)|^3dy,
\qquad
A_n=\{R_*<|y|<R_*e^n\},
\]
be the phase-periodic annular averages. Assume
\[
0\le g_n(s)\le C_U
\]
uniformly in \(n,s\), and suppose there is an unbounded set of integers \(\mathcal N\) such that
\[
\boxed{
\frac1P\int_0^P g_n(s)\,ds\ge b_3>0
\qquad(n\in\mathcal N).
}
\tag{1.1}
\]
This is weaker than requiring the bound for every large \(n\). It is also weaker than a uniform phasewise radial trace limit.

## 2. Each annulus has a uniformly large phase set

Fix \(0<\alpha<\beta<b_3\). For \(n\in\mathcal N\), define
\[
F_n=\{s\in[0,P):g_n(s)>\beta\}.
\]
Let \(\delta_n=|F_n|/P\). The envelope and mean bound imply
\[
b_3
\le\frac1P\int_0^P g_n(s)ds
\le\beta(1-\delta_n)+C_U\delta_n.
\]
Therefore
\[
\boxed{
\frac{|F_n|}{P}
\ge\delta:=
\frac{b_3-\beta}{C_U-\beta}>0
\qquad(n\in\mathcal N).
}
\tag{2.1}
\]
The phase set is allowed to depend on \(n\). No fixed phase set, Arzelà–Ascoli subsequence, or equicontinuity estimate is needed.

## 3. Similarity-time transfer

Assume the annular stability estimate
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s},
\qquad 0<\kappa<\frac14.
\]
Choose \(m_\kappa>0\) with \(C_{\rm ann}e^{-m_\kappa}\le e^{-1}\), and for each \(n\in\mathcal N\) put
\[
k_n=\left\lceil
\frac{(n/2+m_\kappa)/\kappa}{P}
\right\rceil.
\]
For every \(\theta\in F_n\), set \(s=\theta+k_nP\). Then
\[
\frac{n/2+m_\kappa}{\kappa}
\le s<
\frac{n/2+m_\kappa}{\kappa}+2P.
\tag{3.1}
\]
DSS recurrence preserves the radial annulus mass, so
\[
\|W(s)\|_{L^3(A_n)}> (\beta n)^{1/3}.
\]
The stability error is at most \(e^{-1}\), giving
\[
\boxed{
\|u(1-e^{-s})\|_3
\ge(\beta n)^{1/3}-e^{-1}
\qquad(\theta\in F_n).
}
\tag{3.2}
\]

## 4. Positive physical-time sets with uniform shell density

Define
\[
\mathcal T_n=
\{1-e^{-(\theta+k_nP)}:\theta\in F_n\}.
\]
The time map has derivative \(e^{-(\theta+k_nP)}\), hence
\[
|\mathcal T_n|
=e^{-k_nP}\int_{F_n}e^{-\theta}d\theta
\ge |F_n|e^{-(k_n+1)P}>0.
\tag{4.1}
\]
For the full logarithmic-time shell
\[
I_{k_n}=\{1-e^{-s}:s\in[k_nP,(k_n+1)P)\},
\]
one has \(|I_{k_n}|=e^{-k_nP}(1-e^{-P})\). Therefore
\[
\boxed{
\frac{|\mathcal T_n|}{|I_{k_n}|}
\ge\frac{P\delta e^{-P}}{1-e^{-P}}
=\frac{P\delta}{e^P-1}
\ge\delta e^{-P}>0.
}
\tag{4.2}
\]
Thus each selected logarithmic shell contains a uniform positive fraction of times on which the transferred lower bound holds.

## 5. Quantitative logarithmic coefficient

By (3.1), \(s=n/(2\kappa)+O(1)\), uniformly over \(\theta\in F_n\). Cubing (3.2) gives
\[
\boxed{
\liminf_{\substack{n\to\infty\\n\in\mathcal N}}
\inf_{t\in\mathcal T_n}
\frac{\|u(t)\|_3^3}{\log(1/(1-t))}
\ge2\beta\kappa.
}
\tag{5.1}
\]
Let \(\beta\uparrow b_3\) and \(\kappa\uparrow1/4\). The resulting coefficient approaches \(b_3/2\).

## 6. Why this route is preferable if (1.1) is available

This direct mean-to-time-set argument is shorter and uses fewer profile hypotheses than the equicontinuity route:

- No uniform radial trace limit.
- No \(\partial_sW\) or pressure-gradient estimate.
- No Arzelà–Ascoli extraction.
- No fixed phase set across annuli.
- Only a positive phase-averaged annular mass along an unbounded sequence, a uniform envelope, DSS recurrence, and the existing tracking estimate.

The critical remaining task is to check whether the current radial-flux argument really proves (1.1), rather than only a positive integral of the pointwise \(\limsup_n g_n(s)\). These statements are not interchangeable.

## 7. Reproducibility

`check_dss_mean_annular_mass_to_positive_measure_rate.py` checks the phase-set measure bound, similarity-time ceiling, positive time-shell density, and limiting coefficient with exact rational arithmetic. It does not verify the PDE-derived hypothesis (1.1) or the profile stability theorem.
