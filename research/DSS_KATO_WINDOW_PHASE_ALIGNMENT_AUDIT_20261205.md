# DSS Kato-window phase-alignment correction

**Date:** 2026-12-05
**Task:** NS-22
**Source audited:** PR #721, head \`5712ec\`
**Classification:** R1 coordinate/proof correction; the underlying curl-floor lemma remains conditional.

## 1. Finding

The local curl-floor lemma in PR #721 selects a positive-measure phase window from the periodic profile \(W\). Its quantitative curl lower bound is consistent. The subsequent Kato-window alignment, however, mixes an absolute phase window with a relative-time window.

The source first defines
\[
A(\theta)=\int_\theta^{\theta+\ell}g(s)\,ds,
\qquad g(s)=\|W(s)\|_6^6,
\]
but later uses the shifted interval
\[
J_\theta=[\theta+\delta/2,\theta+\delta],
\qquad \ell=\delta/2.
\]
It then sets \(s_n=nP+\theta\) and writes the trajectory limit against \(W(h)\) on the relative Kato window \(h\in[\delta/2,\delta]\).

There are two related coordinate issues:

1. \(A(\theta)\) as first defined controls \([\theta,\theta+\delta/2]\), not \(J_\theta\).
2. With \(s_n=nP+\theta\), the profile phase seen by \(U(s_n+h)\) is \(W(\theta+h)\), up to the DSS spatial rotation, not the unshifted \(W(h)\).

The proof is repaired by putting the phase shift into the profile and using a fixed relative Kato window.

## 2. Correct phase-selection identity

Let \(g\geq0\) be \(P\)-periodic and integrable, with
\[
G_P=\int_0^P g(s)\,ds>0.
\]
Let \(\ell=\delta/2\leq P\), and define the offset-window average
\[
A_\delta(\theta)
=\int_{\theta+\delta/2}^{\theta+\delta}g(s)\,ds.
\]
Fubini and periodicity give
\[
\begin{aligned}
\int_0^P A_\delta(\theta)\,d\theta
&=\int_{\delta/2}^{\delta}
  \left(\int_0^P g(\theta+r)\,d\theta\right)dr\\
&=\ell G_P.
\end{aligned}
\]
Thus some \(\theta\in[0,P)\) has \(A_\delta(\theta)>0\). This selects positive \(L^6\) spacetime mass in exactly the phase window that will be used for Kato smoothing.

Define the phase-translated profile on the fixed relative window
\[
J_0=[\delta/2,\delta],\qquad
\widetilde W_\theta(h,y)=W(h+\theta,y).
\]
Then
\[
\int_{J_0}\|\widetilde W_\theta(h)\|_6^6\,dh
=A_\delta(\theta)>0.
\]
## 3. Apply the local curl-floor lemma in the translated phase

Apply the existing local curl-floor lemma to \(\widetilde W_\theta\) on \(J_0\). With
\[
\ell=|J_0|=\delta/2,\qquad
A_J=A_\delta(\theta),\qquad
M_J=\operatorname*{ess\,sup}_{h\in J_0}
\|\widetilde W_\theta(h)\|_6,
\]
it supplies a finite radius \(R\) and a measurable set \(E_R\subset J_0\) such that
\[
|E_R|\geq\frac{A_J}{4M_J^6}
\]
and
\[
\int_{E_R}
\|\nabla\times\widetilde W_\theta(h)\|_{L^2(B_{2R})}^2\,dh
\geq
\frac{A_J^{4/3}}
{16\,2^{1/3}C_S^2\ell^{1/3}M_J^6}.
\tag{3.1}
\]
The local Sobolev/div-curl argument and its constants are unchanged; only the time coordinate is translated.

## 4. Correct trajectory tracking and Kato windows

Set
\[
s_n=nP+\theta.
\]
The tracking hypothesis must be stated in the same phase gauge as the selected profile:
\[
\left\|
\nabla\times U(s_n+\cdot)
-\nabla\times\widetilde W_\theta(\cdot)
\right\|_{L^2(J_0\times B_{2R})}
\longrightarrow0,
\tag{4.1}
\]
or in the corresponding rotated gauge for a twisted DSS profile.

Indeed, \(s_n+h=nP+\theta+h\), so the comparison profile is \(W(\theta+h)\), not \(W(h)\). If \(W(s+P)=\mathcal Q W(s)\) for a fixed spatial rotation \(\mathcal Q\), then the \(n\)-th period carries \(\mathcal Q^n\widetilde W_\theta\). Rotations preserve \(B_{2R}\) and the curl \(L^2\) norm; the convergence statement must use the same rotation convention on both sides.

Now the Kato window is exactly
\[
s_n+J_0
=[nP+\theta+\delta/2,\ nP+\theta+\delta].
\]
Since \(|J_0|=\delta/2\leq P\), these windows are disjoint up to endpoints. The selected set \(E_R\subset J_0\) is therefore aligned with the actual Kato smoothing interval on every period.

If the local Kato/Caccioppoli estimate supplies
\[
\operatorname*{ess\,sup}_{h\in E_R}
\|\nabla\times U(s_n+h)\|_{L^2(B_{2R})}\leq C_R
\]
and (4.1) holds, then for all sufficiently large \(n\),
\[
\int_{E_R}\|\nabla\times U(s_n+h)\|_{L^2(B_{2R})}^2\,dh
\geq \frac14\,\mathcal E_J,
\]
where \(\mathcal E_J\) is the right side of (3.1). Hence
\[
\int_{E_R}\|\nabla\times U(s_n+h)\|_{L^2(B_{2R})}\,dh
\geq\frac{\mathcal E_J}{4C_R}.
\]
The corresponding BKM contribution is bounded below by
\[
\int_{s_n+E_R}\|\nabla\times U(s)\|_\infty\,ds
\geq
\frac{\mathcal E_J}
{4C_R|B_{2R}|^{1/2}}.
\]
This is the same conditional BKM transfer as in PR #721, now with a consistent phase coordinate.

## 5. What is and is not repaired

This correction fixes the phase-window mismatch. It does not prove:

- the existence of a nonzero exact DSS profile;
- the trajectory-to-profile curl convergence in (4.1);
- the uniform local curl bound \(C_R\) on every selected window;
- the finite-energy initial-data reconstruction;
- finite-time blow-up for the unforced 3D Navier–Stokes equations.

The original positive-measure local curl-floor estimate remains valid after replacing \(W\) by \(\widetilde W_\theta\). The correction is a coordinate/gauge repair, not a new profile-existence theorem.
