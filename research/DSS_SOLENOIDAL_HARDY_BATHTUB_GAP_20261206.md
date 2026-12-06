# Solenoidal Hardy–Leray bathtub gap for DSS vorticity

**Date:** 2026-12-06
**Task:** NS-04-S2, supporting subtask under nonzero DSS profile existence
**Classification:** R1 conditional necessary profile inequality; not a profile construction or blow-up proof.

## Statement

Let \(W(s,y)\) be a smooth, divergence-free DSS profile on \([0,P]\times\mathbb R^3\), allowing relative periodicity up to an orthogonal rotation. Define
\[
\Omega=\nabla\times W,\qquad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
B(s)=\|\Omega(s)\|_2^2,\qquad
A(s)=\|\nabla\Omega(s)\|_2^2.
\]
Assume that, for a constant \(C_\Omega>0\),
\[
|\Omega(s,y)|\le C_\Omega(1+|y|)^{-2},
\]
and that \(A\in L^1(0,P)\). Then
\[
\boxed{
A(s)\ge \frac{25}{3264\pi^2}\,
\frac{B(s)^3}{C_\Omega^4}
\ge \kappa\,\frac{B(s)^3}{C_\Omega^4}
\quad\text{a.e.},\qquad
\kappa:=\frac{1225}{1579776}.
}
\tag{1}
\]
The second inequality uses \(\pi<22/7\). In particular, if \(B(s)\ge b_*>0\), then
\[
\boxed{
A(s)\ge \kappa\,\frac{b_*^2}{C_\Omega^4}B(s).
}
\tag{2}
\]
Averaging and Jensen also give
\[
\boxed{
\bar A\ge \frac{\kappa}{C_\Omega^4}\overline{B^3}
\ge \frac{\kappa}{C_\Omega^4}\bar B^3,
\qquad
\bar A\ge \kappa\frac{b_*^2}{C_\Omega^4}\bar B.
}
\tag{3}
\]
Here bars denote averages over one period. Relative periodicity causes no change because \(A\) and \(B\) are invariant under orthogonal rotations.

## Proof

### 1. The vorticity envelope bounds the available mass

Writing \(\rho(y)=|\Omega(s,y)|^2\), radial integration gives
\[
B=\int_{\mathbb R^3}\rho
\le 4\pi C_\Omega^2\int_0^\infty\frac{r^2}{(1+r)^4}\,dr
=\frac{4\pi}{3}C_\Omega^2.
\tag{4}
\]
Thus the radius \(R=4\pi C_\Omega^2/B\) is at least \(3\).

### 2. Weighted-tail bathtub estimate

Set
\[
J=\int_{\mathbb R^3}\frac{\rho(y)}{|y|^2}\,dy.
\]
For any \(R>0\),
\[
J-\frac{B}{R^2}
=\int_{\mathbb R^3}\left(|y|^{-2}-R^{-2}\right)\rho(y)\,dy.
\]
The integrand is nonnegative on \(|y|<R\), so that part may be discarded. On \(|y|>R\), the coefficient is negative; using \(\rho\le C_\Omega^2(1+r)^{-4}\) reverses the direction in the required way:
\[
J\ge \frac{B}{R^2}
+4\pi C_\Omega^2\int_R^\infty
\frac{1-r^2/R^2}{(1+r)^4}\,dr.
\tag{5}
\]
The remaining integral is exact:
\[
\int_R^\infty\frac{1-r^2/R^2}{(1+r)^4}\,dr
=-\frac{2R+1}{3R^2(R+1)^2}.
\]
Since
\[
\frac{2R+1}{3(R+1)^2}\le\frac{2}{3R},
\]
we obtain
\[
J\ge \frac{B}{R^2}-\frac{8\pi C_\Omega^2}{3R^3}.
\]
Taking \(R=4\pi C_\Omega^2/B\) yields
\[
\boxed{J\ge \frac{B^3}{48\pi^2C_\Omega^4}.}
\tag{6}
\]
This is a weighted-tail/bathtub estimate: it uses the full exterior density cap, rather than retaining only half the mass inside one ball.

### 3. Use the solenoidal Hardy–Leray constant

The field \(\Omega=\nabla\times W\) is divergence-free. The sharp Hardy–Leray inequality for solenoidal fields in \(\mathbb R^3\), at weight exponent \(\gamma=0\), states
\[
\int_{\mathbb R^3}|\nabla v|^2\,dy
\ge \frac{25}{68}
\int_{\mathbb R^3}\frac{|v|^2}{|y|^2}\,dy
\tag{7}
\]
for solenoidal \(v\) in the corresponding finite-energy class. The constant follows from Hamamoto's formula
\[
C_{3,0}
=\frac14+\min\left\{2,\,
2-\frac{8}{\,2+(3/2)^2\,}\right\}
=\frac14+\frac{2}{17}
=\frac{25}{68}.
\]
The theorem's best constant is not attained by a nonzero field; attainment is not needed for the inequality. At almost every phase, \(\Omega\) is smooth and divergence-free, \(\Omega\in L^2\) by (4), and \(\nabla\Omega\in L^2\) because \(A(s)<\infty\). Smoothness controls \(\Omega/|y|\) near the origin, while the stated envelope gives \(|\Omega|/|y|=O(|y|^{-3})\) at infinity; hence \(\Omega/|y|\in L^2\) and the field lies in the theorem's \(\mathcal D_0\) class. Thus (7) applies. Combining (6) and (7),
\[
A\ge\frac{25}{68}J
\ge\frac{25}{68}\frac{B^3}{48\pi^2C_\Omega^4}
=\frac{25B^3}{3264\pi^2C_\Omega^4}.
\]
Finally,
\[
\frac{25}{3264\pi^2}>
\frac{25}{3264(22/7)^2}
=\frac{1225}{1579776}=\kappa,
\]
which proves (1)–(3).

## Stronger compatibility test for the DSS decay constants

Assume in addition the hypotheses used in DSS_DECAY_CONSTANT_COMPATIBILITY_OBSTRUCTION_20261206.md, in particular
\[
|\nabla W(s,y)|_F\le C_1(1+|y|)^{-2},
\]
and the justified period-averaged enstrophy identity
\[
\int_0^P\!\int_{\mathbb R^3}\Omega\cdot S\Omega
=\nu\int_0^P A(s)\,ds+\frac14\int_0^P B(s)\,ds.
\tag{8}
\]
The pointwise production envelope gives
\[
\Omega\cdot S\Omega
\le |S|_F|\Omega|^2
\le C_1C_\Omega^2(1+|y|)^{-6},
\]
and
\[
\int_{\mathbb R^3}(1+|y|)^{-6}\,dy=\frac{2\pi}{15}<\frac{44}{105}.
\]
Equations (2) and (8) therefore imply the stronger necessary condition
\[
\boxed{
\left(\frac14+\nu\kappa\frac{b_*^2}{C_\Omega^4}\right)b_*
\le \frac{44}{105}C_1C_\Omega^2.
}
\tag{9}
\]
More generally, without using \(B\ge b_*\) until the last step,
\[
\frac14\bar B+\frac{\nu\kappa}{C_\Omega^4}\overline{B^3}
\le \frac{44}{105}C_1C_\Omega^2.
\tag{10}
\]
A certified violation of (9) rules out only profiles satisfying all of these stated decay, nontriviality, and averaged-identity hypotheses. Passing (9) is not an existence result.

### Improvement over the earlier scalar-Hardy gap

The earlier PR #783 used the scalar Hardy constant \(1/4\) and a half-mass localization radius \(R_0=(176/7)C_\Omega^2/b_*\). The envelope itself implies \(b_*\le4\pi C_\Omega^2/3\), hence \(R_0>6\) and the maximum-with-one branch is inactive. Its coefficient was
\[
\gamma_{\rm old}=\frac{49}{247808}\frac{b_*^2}{C_\Omega^4}.
\]
The rational solenoidal bathtub coefficient is
\[
\gamma_{\rm new}=\kappa\frac{b_*^2}{C_\Omega^4},
\qquad
\frac{\gamma_{\rm new}}{\gamma_{\rm old}}=\frac{200}{51}>1.
\]
Thus the certified linear enstrophy gap is improved by exactly \(200/51\) relative to that earlier rational coefficient. The exact-\(\pi\) coefficient in (1) is slightly stronger still.

The scalar bathtub constant in (6) is asymptotically sharp for the relaxation that retains only the pointwise scalar envelope: filling the outer tail \(\rho=C_\Omega^2(1+r)^{-4}\mathbf1_{r>R_*}\) gives \(J C_\Omega^4/B^3\to1/(48\pi^2)\) as \(R_*\to\infty\). No sharpness claim is made after imposing the divergence-free constraint.

## Dependencies, limitations, and next obligation

- Depends on the pointwise vorticity envelope and the solenoidal Hardy–Leray theorem cited below.
- The period-averaged identity (8) still requires its own pressure/cutoff/flux justification; smoothness alone is not a substitute.
- No profile is constructed, no certificate is replayed, and no actual Navier–Stokes trajectory is produced.
- The next decisive obligation remains obtaining certified profile data (or proving the required envelopes analytically), then connecting a nonzero exact profile to pressure reconstruction, Floquet stability, finite-energy initial data, and actual finite-time breakdown.

## References

- N. Hamamoto, *Sharp Hardy-Leray inequality for solenoidal fields*, arXiv:2305.12177 (2023), Theorem 1.1 and formula (1.6); published in *Journal of Functional Analysis* 287 (2024), Article 110461, DOI: 10.1016/j.jfa.2024.110461.
- Prior DSS tail-localized scalar-Hardy estimate: DSS_TAIL_LOCALIZED_HARDY_ENSTROPHY_GAP_20261206.md (merged PR #783).
- Prior decay-constant compatibility test: DSS_DECAY_CONSTANT_COMPATIBILITY_OBSTRUCTION_20261206.md (merged PR #785).
