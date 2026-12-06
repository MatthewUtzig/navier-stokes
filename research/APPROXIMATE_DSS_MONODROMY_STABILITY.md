# Approximate-DSS monodromy stability for vorticity tangents

**Date:** 2026-12-05
**Status:** quantitative perturbation lemma for numerical or approximate DSS profiles.
**Scope:** this is a stability estimate for a candidate profile's vorticity tangent; it is not a blow-up construction.

## 1. Setting

Let \(A=\{1<|z|<2\}\) and let \(\mathcal H=H^{-1}(A;\mathbb R^3)\). Let \(Q\in O(3)\), and define the unitary curl action
\[
(T_Qf)(z)=\det(Q)Qf(Q^{-1}z).
\]
Suppose \(\Omega\in L^\infty((s,s+S);\mathcal H)\) and
\[
\partial_s\Omega+\lambda\Omega=g,\qquad
\lambda=\frac{1-\alpha}{2},
\]
holds distributionally in \(\mathcal H\), with
\(g\in L^\infty((s,s+S);\mathcal H)\). Then
\(\partial_s\Omega=g-\lambda\Omega\in L^\infty\), so \(\Omega\) has a
\(W^{1,\infty}((s,s+S);\mathcal H)\) representative. Use its continuous
representative for the endpoint values in the closure defect.

Do not assume exact discrete-similarity closure. Instead define the one-period closure defect
\[
d(s)=\Omega(s+S)-T_Q\Omega(s).
\]
The defect is measured in the same \(H^{-1}\) norm as the vorticity tangent. A velocity-level mismatch is not interchangeable with this quantity without an additional curl estimate.

## 2. Stability theorem

**Theorem.** If \(\lambda\ne0\), then
\[
\boxed{
\|\Omega(s)\|_{\mathcal H}
\le
\frac{\|g\|_{L^\infty(s,s+S;\mathcal H)}}{|\lambda|}
+
\frac{\|d(s)\|_{\mathcal H}}{|1-e^{-\lambda S}|}.
}
\tag{1}
\]
The first term is the residual contribution. The second is the loss caused by imperfect DSS closure.

**Proof.** Set \(a=e^{-\lambda S}>0\), \(a\ne1\). Variation of constants gives
\[
\Omega(s+S)=a\Omega(s)+
\int_s^{s+S}e^{-\lambda(s+S-\tau)}g(\tau)\,d\tau.
\]
By the definition of \(d(s)\),
\[
(T_Q-aI)\Omega(s)=
\int_s^{s+S}e^{-\lambda(s+S-\tau)}g(\tau)\,d\tau-d(s).
\]
Since \(T_Q\) is unitary and \(a\) is positive and off the unit circle,
\[
\|(T_Q-aI)^{-1}\|_{\mathcal H\to\mathcal H}
\le\frac{1}{|1-a|}.
\]
Also,
\[
\int_0^S e^{-\lambda(S-r)}\,dr
=\frac{1-e^{-\lambda S}}{\lambda}.
\]
Taking norms and dividing by \(|1-a|\) proves (1).

For exact DSS closure, \(d(s)=0\), and (1) reduces to the period-independent residual bound \( \|\Omega\|\le\|g\|_\infty/|\lambda|\). For an exact profile, \(g=0\) as well, so \(\Omega=0\) whenever \(\alpha\ne1\).

## 3. Explicit closure-defect amplification

The defect amplification is
\[
\Gamma(\alpha,S)=
\frac{1}{|1-\exp(-(1-\alpha)S/2)|}.
\]
For \(x=|\lambda|S>0\), elementary exponential inequalities give
\[
\Gamma(\alpha,S)\le
\begin{cases}
1+\dfrac{1}{x},&\lambda>0\quad(\alpha<1),\\[6pt]
\dfrac{1}{x},&\lambda<0\quad(\alpha>1).
\end{cases}
\]
Thus closure errors become ill-conditioned as \(\alpha\to1\) or \(S\to0\). The critical exponent \(\alpha=1\) is not covered: \(a=1\), and \(T_Q-I\) may have a nontrivial invariant subspace. It requires a separate transport/Liouville analysis.

## 4. Numerical acceptance criterion and limitations

For a validated approximate profile, let
\[
G_\infty=\|g\|_{L^\infty_sH^{-1}(A)},\qquad
D_\infty=\|d\|_{L^\infty_sH^{-1}(A)}.
\]
A requested vorticity-tangent tolerance \(\varepsilon_\Omega\) is consistent with this estimate only if
\[
\frac{G_\infty}{|\lambda|}
+\Gamma(\alpha,S)D_\infty
\le\varepsilon_\Omega.
\]
This separates two independent numerical errors: failure to solve the profile equation and failure to close after one DSS period. Near \(\alpha=1\), a small raw closure defect may still be too large after amplification.

For a finite-radius computation, first derive rigorous bounds that transfer the computed profile residual and period mismatch to \(g\) and \(d\) in \(H^{-1}(A)\). A grid norm or floating-point residual is not automatically such a bound. The estimate controls vorticity in \(H^{-1}\), not the full velocity or its higher derivatives; it is a necessary consistency test, not a proof of profile existence or blow-up.

## 5. Relation to exact-DSS tangent selection

The exact-DSS weak-\(L^2\) tangent theorem corresponds to \(D_\infty=0\). This note makes the monodromy argument robust to a measured period defect, which is relevant when a numerical candidate is only approximately recurrent. It does not remove the critical \(\alpha=1\) degeneracy and does not replace the separate log-periodic critical-tangent analysis.


## 6. Velocity-level certificate norms

The theorem is stated in \(H^{-1}(A)\), but a numerical or interval certificate will more naturally report \(L^2(A)\) bounds for velocity mismatch and PDE residual. These norms are sufficient.

For \(e\in L^2(A;\mathbb R^3)\), define \(\nabla\times e\) distributionally. With \(H^{-1}(A)\) the dual of \(H_0^1(A)\), equipped with its usual full \(H^1\) norm,
\[
\boxed{\quad
\|\nabla\times e\|_{H^{-1}(A)}\le \|e\|_{L^2(A)}.
\quad}
\tag{4}
\]
Indeed, for every \(\phi\in H_0^1(A;\mathbb R^3)\),
\[
|\langle\nabla\times e,\phi\rangle|
=\left|\int_A e\cdot(\nabla\times\phi)\,dz\right|
\le \|e\|_2\|\nabla\times\phi\|_2
\le \|e\|_2\|\phi\|_{H^1}.
\]
The last inequality follows by extending \(\phi\) by zero to \(\mathbb R^3\) and applying Plancherel:
\[
|\xi\times\widehat\phi(\xi)|^2
\le |\xi|^2|\widehat\phi(\xi)|^2.
\]
Taking the dual supremum proves (4), with constant one.

Let \(G(s,z)\) and \(D(s,z)\) be velocity-level fields whose curls are, respectively, the forcing \(g\) in the tangent vorticity equation and the one-period vorticity closure defect \(d(s)\):
\[
g=\nabla\times G,\qquad
d(s)=\nabla\times D(s).
\]
For
\[
G_\infty=\|G\|_{L^\infty((s,s+S);L^2(A))},\qquad
D_\infty=\|D\|_{L^\infty((s,s+S);L^2(A))},
\]
the stability theorem and (4) give the directly checkable estimate
\[
\boxed{
\|\Omega(s)\|_{H^{-1}(A)}
\le \frac{G_\infty}{|\lambda|}
+\frac{D_\infty}{|1-e^{-\lambda S}|}.
}
\tag{5}
\]
For a candidate profile, \(G\) is the *rescaled* profile-equation residual and \(D\) is the rescaled velocity mismatch after one DSS period, provided the annular limiting argument has been certified. Any finite-radius diffusion, convection, truncation, or interpolation errors must be included in the residual budget; an unvalidated grid residual is not enough.

This removes the need to estimate a curl directly from noisy velocity samples. It also gives a simple acceptance rule for a validated computation: report the two \(L^\infty_sL^2_z(A)\) bounds separately, apply the gains in (5), and compare their sum with the desired vorticity-tangent tolerance. The result remains an \(H^{-1}\) consistency bound only; it does not control higher derivatives or prove a blow-up solution.
