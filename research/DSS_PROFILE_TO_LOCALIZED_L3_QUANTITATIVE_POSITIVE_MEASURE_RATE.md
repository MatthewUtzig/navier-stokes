# Quantitative positive-measure-time critical-L3 transfer under a uniform radial trace bound

**Date:** 2026-12-05  
**Status:** conditional refinement; the PDE/profile input that supplies the uniform radial trace estimate must be independently checked.  
**Depends on:** the positive phase-tail theorem, the optimized annular transfer, and the finite-codimension \(\dot H^1\) tracking estimate.

## 1. Objective

The finite-block argument in `DSS_PROFILE_TO_LOCALIZED_L3_ESSENTIAL_UNBOUNDEDNESS.md` proves essential unboundedness on every terminal interval, but its finite endpoint \(M_N\) may be much larger than \(N\). It therefore gives no universal logarithmic rate on the positive-measure time sets.

A stronger conclusion follows if the profile has a uniform radial trace asymptotic. This note isolates the exact additional estimate required.

## 2. Additional radial trace hypothesis

For \(s\in[0,P)\), define
\[
S(s,r)=\int_{\mathbb S^2}|rW(s,r\omega)|^2\,d\omega.
\]
Assume there is a bounded, nonnegative, periodic function \(L(s)\) and a constant \(K<\infty\) such that
\[
\boxed{
|S(s,r)-L(s)|\le Kr^{-2}
\quad\text{for all }s\in[0,P),\ r\ge R_*.
}
\tag{2.1}
\]
The estimate must be uniform in phase \(s\). Also assume the Type-I pointwise bound
\[
|rW(s,r\omega)|\le M
\]
uniformly in \(s,r,\omega\).

Set
\[
q(s)=(4\pi)^{-1/2}L(s)^{3/2},
\qquad 0\le q(s)\le Q_{\max}.
\]
The flux calculation must establish
\[
\frac1P\int_0^P q(s)\,ds\ge b_3>0.
\tag{2.2}
\]
The current positive-measure phase argument supplies the analogous average lower bound for the annular averages. The uniform trace estimate (2.1) is the extra step that would convert that average information into a phasewise lower bound for every sufficiently large annulus.

## 3. Uniform annular lower bound

Hölder on \(\mathbb S^2\), whose area is \(4\pi\), gives
\[
\int_{\mathbb S^2}|rW(s,r\omega)|^3\,d\omega
\ge (4\pi)^{-1/2}S(s,r)^{3/2}.
\]
From (2.1),
\[
S(s,r)\ge (L(s)-Kr^{-2})_+.
\]
For \(0\le L\le4\pi M^2\), the elementary inequality
\[
(L-z)_+^{3/2}\ge L^{3/2}-\frac32\sqrt{4\pi M^2}\,z
=L^{3/2}-3\sqrt\pi M z
\qquad(z\ge0)
\]
holds. Consequently,
\[
\int_{\mathbb S^2}|rW(s,r\omega)|^3\,d\omega
\ge q(s)-C_1r^{-2},
\tag{3.1}
\]
uniformly in phase, with \(C_1=\frac32 MK\). Hence one may take \(C_2=\frac{3MK}{4R_*^2}\) after radial integration.

Using \(dy=r^2drd\omega\) and \(|W|^3r^2=r^{-1}|rW|^3\), integrate (3.1) from \(R_*\) to \(R_*e^n\):
\[
\begin{aligned}
\int_{A_n}|W(s,y)|^3\,dy
&\ge q(s)\int_{R_*}^{R_*e^n}\frac{dr}{r}
-C_1\int_{R_*}^{\infty}r^{-3}\,dr\\
&\ge q(s)n-C_2.
\end{aligned}
\]
Thus
\[
\boxed{
g_n(s)=\frac1n\int_{A_n}|W(s,y)|^3\,dy
\ge q(s)-\frac{C_2}{n}
}
\tag{3.2}
\]
for every phase and every integer \(n\ge1\).

This is stronger than a pointwise \(\limsup\) statement: it controls every sufficiently large annulus on a fixed phase set.

## 4. A fixed positive-measure phase set works for every large annulus

Fix \(0<\alpha<\beta<b_3\), and define
\[
F_\beta=\{s\in[0,P):q(s)>\beta\}.
\]
Since \(q\le Q_{\max}\) and its mean is at least \(b_3\),
\[
\boxed{
\frac{|F_\beta|}{P}
\ge\frac{b_3-\beta}{Q_{\max}-\beta}>0.
}
\tag{4.1}
\]
For every integer
\[
n\ge N_0:=
\max\left(1,\left\lfloor\frac{C_2}{\beta-\alpha}\right\rfloor+1\right),
\]
equation (3.2) implies
\[
g_n(s)>\alpha
\qquad\text{for every }s\in F_\beta.
\tag{4.2}
\]
Unlike the finite-block argument, we can now take the annulus index to be exactly \(n=N\) for every sufficiently large \(N\).

## 5. Transfer at the optimal similarity time

Fix \(0<\kappa<1/4\) and choose \(m_\kappa>0\) so that
\[
C_{\rm ann}e^{-m_\kappa}\le e^{-1}.
\]
For each integer \(N\ge N_0\), put
\[
k_N=\left\lceil
\frac{(N/2+m_\kappa)/\kappa}{P}
\right\rceil.
\]
For every \(\theta\in F_\beta\), set \(s=\theta+k_NP\). Then
\[
\frac{N/2+m_\kappa}{\kappa}
\le s<
\frac{N/2+m_\kappa}{\kappa}+2P.
\tag{5.1}
\]
The profile is discretely self-similar, so its annular \(L^3\) mass at phase \(s\) equals that at phase \(\theta\). Equations (4.2), (5.1), and the stability estimate give
\[
\|U(s)-W(s)\|_{L^3(A_N)}
\le C_{\rm ann}e^{N/2-\kappa s}
\le e^{-1}.
\]
Therefore
\[
\boxed{
\|u(1-e^{-s})\|_3
\ge(\alpha N)^{1/3}-e^{-1}
\qquad(\theta\in F_\beta).
}
\tag{5.2}
\]

## 6. Quantitative positive-measure time sets

Let
\[
\mathcal T_N=
\{1-e^{-(\theta+k_NP)}:\theta\in F_\beta\}.
\]
This is a positive-measure physical-time set, with
\[
|\mathcal T_N|
\ge |F_\beta|e^{-(k_N+1)P}
\ge
P\frac{b_3-\beta}{Q_{\max}-\beta}
e^{-(k_N+1)P}>0.
\tag{6.1}
\]
By (5.1), the similarity time is \(s=N/(2\kappa)+O(1)\), uniformly over \(\theta\in F_\beta\). Hence
\[
\boxed{
\liminf_{N\to\infty}
\inf_{t\in\mathcal T_N}
\frac{\|u(t)\|_3^3}{\log(1/(1-t))}
\ge 2\alpha\kappa.
}
\tag{6.2}
\]
Taking \(\alpha,\beta\uparrow b_3\) and \(\kappa\uparrow1/4\) yields the same limiting coefficient \(b_3/2\) on positive-measure time sets, not only on a null sequence.

This also implies essential unboundedness on every terminal time interval.

## 7. Critical verification obligation

The new conclusion is conditional on the uniform-in-phase radial trace estimate (2.1) and the mean lower bound (2.2). The following must be verified from the exact profile theorem, not inferred from pointwise decay alone:

1. The radial flux identity really controls \(S(s,r)-L(s)\) by \(Kr^{-2}\).
2. The constant \(K\) is uniform over one full DSS period.
3. The trace function \(L(s)\) is measurable and periodic.
4. The flux lower bound gives the stated mean of \(q(s)\).
5. All pressure and boundary terms used in the radial flux identity are justified by the profile's actual regularity and decay.

If any of these fail, retain the finite-block theorem instead; it does not require (2.1).

## 8. Reproducibility

`check_dss_profile_to_localized_l3_positive_measure_rate.py` checks the radial-to-annular inequality's algebraic consequences, the phase-measure bound, the annular index threshold, the optimal period-ceiling schedule, positive physical-time measure, and the limiting coefficient. It does not verify the radial flux identity or the PDE profile assumptions.
