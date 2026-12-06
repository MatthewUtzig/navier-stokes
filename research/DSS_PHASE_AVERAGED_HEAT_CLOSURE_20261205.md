# Phase-averaged start-time optimization for the homogeneous-H1 heat/DSS closure

**Date:** 2026-12-05
**Task:** Master-assigned supporting subtask NS-04-S1 (profile a priori estimates; does not complete NS-04).
**Initial base SHA:** c2e137fcadfa4fb8f3297f1500997c16046aae23; **synchronized main:** 85a045ea62636b95a8a523124b95e4629bfaf426.
**Dependency:** merged PR #768, merge commit 7065fc04db503b798f2f1114f7b0ae0392ed9e72.
**Evidence class:** R1 — conditional analytic estimate with a reproducible numerical regression. No profile existence or blow-up theorem is claimed.

## 1. Result

The homogeneous-\(\dot H^1\) heat/DSS closure in PR #768 chooses a phase \(s_0\) with a small initial Laplacian and then bounds the nonlinear forcing over the shifted period by the worst-case exponential factor \(e^{P/2}\). A phase-averaging argument gives one **common** starting phase that balances both terms and improves that factor.

Let \(P>0\) be the relative-DSS period and \(L=1-e^{-P}\). Set
\[
Y(s)=\|\Delta W(s)\|_2,\qquad
g(s)=\|W(s)\cdot\nabla W(s)\|_2,
\]
\[
D_2=\|Y\|_{L^2(0,P)},\qquad
G_4=\|g\|_{L^4(0,P)}.
\]
Relative periodicity up to an orthogonal rotation implies that the scalar functions \(Y\) and \(g\) are \(P\)-periodic.

For a starting phase \(a\), define
\[
A(a)=\int_0^P e^{2\tau}g(a+\tau)^4\,d\tau.
\]
Under the hypotheses of PR #768, the shifted physical solution \(u_a\) satisfies
\[
\|\partial_tu_a\|_{L^4(0,L;L^2)}
\le \nu L^{1/4}Y(a)+C_{\rm MR}(\nu,4)A(a)^{1/4}.
\tag{1}
\]
There exists a single phase \(a\), valid for both terms in (1), such that
\[
\boxed{
\|\partial_tu_a\|_{L^4_tL^2_x}
\le
\nu L^{1/4}\frac{D_2}{\sqrt P}
+
C_{\rm MR}(\nu,4)
\left(\frac{e^{2P}-1}{2P}\right)^{1/4}G_4.
}
\tag{2}
\]
Using the Sobolev/interpolation estimate already established in PR #768,
\[
G_4\le C_S^{1/2}M_6X_*^{1/2}D_2^{1/2},
\tag{3}
\]
where \(M_6=\|W\|_{L^\infty_sL^6_y}\) and
\(X_*=\|\nabla W\|_{L^\infty_sL^2_y}\), gives a profile-data-only bound.

The similarity-transport norm from PR #768 obeys the exact identity
\[
Z_3^3
=\int_0^L(1-t)^{5/4}\|\partial_tu_a(t)\|_2^3\,dt.
\]
Weighted Hölder, rather than the unweighted estimate used there, yields
\[
\boxed{
Z_3
\le
\left(\frac{1-e^{-6P}}6\right)^{1/12}
\left[
\nu L^{1/4}\frac{D_2}{\sqrt P}
+
C_{\rm MR}(\nu,4)
C_S^{1/2}M_6X_*^{1/2}D_2^{1/2}
\left(\frac{e^{2P}-1}{2P}\right)^{1/4}
\right].
}
\tag{4}
\]

## 2. Common-phase selection lemma

Let \(Y\in L^2(\mathbb R/P\mathbb Z)\) and \(g\in L^4(\mathbb R/P\mathbb Z)\) be nonnegative. For
\[
A(a)=\int_0^P e^{2\tau}g(a+\tau)^4\,d\tau,
\]
periodicity and Fubini give
\[
\begin{aligned}
\frac1P\int_0^P A(a)\,da
&=\frac1P\int_0^P e^{2\tau}\,d\tau
                 \int_0^P g(s)^4\,ds\\
&=\frac{e^{2P}-1}{2P}\,G_4^4.
\end{aligned}
\tag{5}
\]
Cauchy–Schwarz and Jensen's inequality for the concave map \(x\mapsto x^{1/4}\) imply
\[
\frac1P\int_0^P Y(a)\,da\le \frac{D_2}{\sqrt P},
\qquad
\frac1P\int_0^P A(a)^{1/4}\,da
\le
\left(\frac{e^{2P}-1}{2P}\right)^{1/4}G_4.
\tag{6}
\]
For any \(\alpha,\beta\ge0\), average the **sum**
\(\alpha Y(a)+\beta A(a)^{1/4}\). There is a Lebesgue phase \(a\) for which
\[
\boxed{
\alpha Y(a)+\beta A(a)^{1/4}
\le
\alpha\frac{D_2}{\sqrt P}
+
\beta\left(\frac{e^{2P}-1}{2P}\right)^{1/4}G_4.
}
\tag{7}
\]
This common-phase formulation is important: separately minimizing \(Y(a)\) and \(A(a)\) would not guarantee that the two estimates hold at the same starting phase. Taking
\(\alpha=\nu L^{1/4}\) and \(\beta=C_{\rm MR}(\nu,4)\) in (7), then applying (1), proves (2).

For completeness, the forcing term in (1) is bounded by \(A(a)^{1/4}\): the physical change of variables gives
\[
\|F_a\|_{L^4_tL^2_x}^4
\le \int_0^P e^{2\tau}g(a+\tau)^4\,d\tau=A(a),
\]
and the Leray projection is an \(L^2\)-contraction.

## 3. Weighted transport estimate

Write \(f(t)=\|\partial_tu_a(t)\|_2\). Hölder with exponents \(4\) and \(4/3\) gives
\[
\begin{aligned}
Z_3^3
&=\int_0^L (1-t)^{5/4}f(t)^3\,dt\\
&\le
\left(\int_0^L(1-t)^5\,dt\right)^{1/4}
\left(\int_0^L f(t)^4\,dt\right)^{3/4}.
\end{aligned}
\]
Since \(1-L=e^{-P}\),
\[
\int_0^L(1-t)^5\,dt=\frac{1-e^{-6P}}6.
\]
Taking cube roots proves the prefactor in (4).

## 4. Strict comparison with the previous constants

For every \(P>0\),
\[
\frac{
\left((e^{2P}-1)/(2P)\right)^{1/4}
}{e^{P/2}}
=
\left(\frac{1-e^{-2P}}{2P}\right)^{1/4}<1,
\tag{8}
\]
using \(1-e^{-x}<x\) for \(x>0\). Thus the common-phase estimate strictly improves the \(e^{P/2}\) factor in PR #768.

Also,
\[
\frac{
\left((1-e^{-6P})/6\right)^{1/12}
}{L^{1/12}}
=
\left(\frac{1+e^{-P}+e^{-2P}+e^{-3P}+e^{-4P}+e^{-5P}}6\right)^{1/12}<1.
\tag{9}
\]
Thus the weighted Hölder step strictly improves the \(L^{1/12}\) factor in PR #768. Both ratios tend to \(1\) as \(P\downarrow0\). As \(P\to\infty\), the first ratio is asymptotic to \((2P)^{-1/4}\), and the second tends to \(6^{-1/12}\).

## 5. Effect on the strain-excess bound

Keep the definitions in PR #768:
\[
B_0=\int_0^P X(s)^2\,ds>0,\qquad
X(s)=\|\nabla W(s)\|_2,\qquad X_*=\|X\|_{L^\infty}.
\]
The existing conditional estimate is
\[
Q_{\rm exc}
\le
\frac{C_S^3X_*}{3B_0}
\left[
\frac{2}{\nu}Z_3+
\frac{C_S^3}{\nu^2}P^{1/3}X_*^3
\right]^3.
\tag{10}
\]
Substituting (4) into (10) gives a strictly sharper certificate-ready upper bound whenever the \(Z_3\) contribution is nonzero. The additive \(X_*^3\) term is unchanged. This is a constant/phase-selection improvement to a conditional closure; it does not turn the strain-excess estimate into an unconditional contradiction.

## 6. Reusable generalization

For \(p\ge1\), \(q>0\), and \(g\in L^p(\mathbb R/P\mathbb Z)\), define
\[
A_{p,q}(a)=\int_0^P e^{q\tau}|g(a+\tau)|^p\,d\tau.
\]
Then
\[
\frac1P\int_0^P A_{p,q}(a)\,da
=
\frac{e^{qP}-1}{qP}\|g\|_{L^p(0,P)}^p,
\]
and Jensen gives
\[
\frac1P\int_0^P A_{p,q}(a)^{1/p}\,da
\le
\left(\frac{e^{qP}-1}{qP}\right)^{1/p}
\|g\|_{L^p(0,P)}.
\]
This phase-averaging lemma applies to other relative-periodic similarity estimates with an exponentially weighted physical-time norm.

## 7. Dependencies, validation, and limitations

**Dependencies**
- PR #768, merged as 7065fc04db503b798f2f1114f7b0ae0392ed9e72.
- The weak relative-DSS profile hypotheses and the one-period quantities \(M_6,X_*,D_2\) specified in PR #768.
- The standard \(L^4_tL^2_x\) heat maximal-regularity estimate and the whole-space Leray \(L^2\)-contraction used there.

**Validation**
- The companion checker numerically tests the periodic Fubini identity, the common-phase/Jensen bound, and the strict comparison of constants for several smooth periodic test functions and period lengths.
- The proof of (5)–(9) is analytic; numerical tests are regression checks only.
- Run: python3 research/check_dss_phase_averaged_heat_closure.py.
- Run: python3 -m py_compile research/check_dss_phase_averaged_heat_closure.py.
- Run: git diff --check.

**Limitations**
- This is conditional on the weak relative-DSS profile and the hypotheses of PR #768.
- It does not construct a nonzero exact profile, supply the missing Appendix B certificate, verify the external interval verifier, establish smooth finite-energy initial data, or prove finite-time breakdown.
- It is evidence level R1, not a validated numerical certificate or formal Lean theorem.

**Next obligation:** certify the one-period profile quantities on an actual nonzero exact profile and combine the improved \(Z_3\) estimate with the existing lower-bound route without assuming the profile's existence.
