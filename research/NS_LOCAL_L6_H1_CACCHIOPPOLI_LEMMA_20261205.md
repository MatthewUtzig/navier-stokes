# Explicit local \(L^6\)-to-\(H^1\) interpolation by a Caccioppoli cutoff

**Date:** 2026-12-05  
**Classification:** R1 analytic lemma with an exact-rational coefficient checker.  
**Target:** the bounded-domain interpolation obligation in PR #597, without changing that open branch.

## 1. Statement

Let \(R>0\), \(m\geq1\), and
\[
f\in W^{2,2}(B_{2R};\mathbb R^m)\cap L^6(B_{2R};\mathbb R^m).
\]
Use the Frobenius norm for \(D^2f\). Then
\[
\boxed{
\begin{aligned}
\|\nabla f\|_{L^2(B_R)}^2
\leq {}&
\frac{56}{5}R\,
\|f\|_{L^6(B_{2R})}
\|D^2f\|_{L^2(B_{2R})}\\
&+42\|f\|_{L^6(B_{2R})}^2 .
\end{aligned}}
\tag{1}
\]
The constants are convenient rational upper bounds, not claimed to be optimal.

## 2. Proof

Define the radial Lipschitz cutoff
\[
\eta(x)=
\begin{cases}
1,& |x|\leq R,\\
2-|x|/R,&R<|x|<2R,\\
0,&|x|\geq2R.
\end{cases}
\]
Then \(\eta\in W^{1,\infty}_0(B_{2R})\), \(0\leq\eta\leq1\), and
\(\|\nabla\eta\|_\infty\leq R^{-1}\). Put
\[
A=\|\eta\nabla f\|_2,\qquad B=\|f\nabla\eta\|_2.
\]
Integration by parts, valid by density for the stated Sobolev class, gives
\[
A^2=-\int\eta^2 f\cdot\Delta f
-2\int\eta f\cdot((\nabla f)\nabla\eta).
\]
By Cauchy--Schwarz and \(2AB\leq A^2/2+2B^2\),
\[
A^2\leq2\|f\|_2\|\Delta f\|_2+4B^2
\leq2\sqrt3\|f\|_2\|D^2f\|_2
+4R^{-2}\|f\|_2^2.
\tag{2}
\]
Here \(\|\Delta f\|_2\leq\sqrt3\|D^2f\|_2\), componentwise.

Hölder on \(B_{2R}\) yields
\[
\|f\|_2\leq |B_{2R}|^{1/3}\|f\|_6
=(32\pi/3)^{1/3}R\|f\|_6.
\]
Substitution into (2), and \(A^2\geq\|\nabla f\|_{L^2(B_R)}^2\), gives the exact real coefficients
\[
2\sqrt3(32\pi/3)^{1/3}R,\qquad
4(32\pi/3)^{2/3}.
\tag{3}
\]

## 3. Exact rational upper bounds

Use the classical Archimedean estimate \(\pi<22/7\) and
\(\sqrt3<26/15\). Thus
\[
(32\pi/3)<704/21.
\]
The exact rational comparisons
\[
704/21<(42/13)^3,\qquad
704/21<(81/25)^3
\]
give
\[
2\sqrt3(32\pi/3)^{1/3}
<\frac{52}{15}\frac{42}{13}
=\frac{56}{5},
\]
and
\[
4(32\pi/3)^{2/3}
<4(81/25)^2
=\frac{26244}{625}<42.
\]
This proves (1). The companion checker verifies all rational comparisons and
the scaling identity; it treats \(\pi<22/7\) as the stated classical input.

## 4. Time-integrated consequence

Let \(J\) be an interval of length \(L\), and let \(f_n(s)\) satisfy
\[
\epsilon_n:=\|f_n\|_{L^\infty(J;L^6(B_{2R}))},\qquad
K_n:=\|D^2f_n\|_{L^2(J;L^2(B_{2R}))}<\infty.
\]
Applying (1) for almost every \(s\) and then Cauchy--Schwarz in time gives
\[
\|\nabla f_n\|_{L^2(J;L^2(B_R))}^2
\leq \frac{56}{5}R\,L^{1/2}\epsilon_nK_n
+42L\epsilon_n^2.
\tag{4}
\]
Consequently, if \(\epsilon_n\leq C e^{-\kappa s_n}\) and \(K_n\leq K\)
uniformly, then
\[
\|\nabla f_n\|_{L^2(J;L^2(B_R))}
=O(e^{-\kappa s_n/2}).
\tag{5}
\]
No pointwise-in-\(s\) convergence of \(\nabla f_n\) is asserted.

## 5. Application to the conditional DSS bridge

For the notation in PR #597, take \(f_n=U-W\) and
\(J_n=[s_n+\delta/2,s_n+\delta]\), with \(\delta\leq P\).
If the proposed Kato interior estimate is independently established, it gives
\[
\|D^2U\|_{L^\infty(J_n;L^6)}
\leq K_U:=
\frac{C_2M}{\nu}
\frac{e^{-5\delta/8}}{1-e^{-\delta/2}}.
\]
Hence
\[
K_n\leq
|J_n|^{1/2}|B_{2R}|^{1/3}K_U+
\|D^2W\|_{L^2([0,P]\times\mathbb R^3)}.
\]
The last term bounds each \(J_n\) by the assumed (possibly rotation-twisted)
periodicity. Thus \(K_n\) is uniform, and (4)--(5) rigorously complete the
bounded-domain interpolation step, conditional on the other inputs.

## 6. Scope and unresolved obligations

This note proves only the local interpolation lemma and its time-integrated
consequence. It does **not** prove:
- the Kato/Giga \(L^6\) lifespan or the stated \(D^2\) smoothing constant;
- pointwise-in-similarity-time \(L^6\) tracking for an actual Navier--Stokes solution;
- existence, nontriviality, regularity, or twisted periodicity of the weak DSS profile;
- the missing numerical certificate or its interval verification;
- an unconditional blow-up theorem.

The positive local curl-energy and BKM conclusions in PR #597 remain conditional
on those separate hypotheses. The result here is suitable as a supporting lemma,
not as evidence that any missing profile or certificate exists.

## 7. Validation record

Run:

    python3 -B research/checks/check_dss_l6_local_interpolation.py

The checker uses Python Fraction only. It verifies the rational coefficient
enclosures and a representative exact scaling identity; it does not numerically
test the functional inequality or replace the integration-by-parts proof above.
