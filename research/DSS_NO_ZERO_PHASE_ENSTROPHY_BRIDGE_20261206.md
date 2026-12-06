# No-zero-phase to uniform vorticity-enstrophy bridge

**Date:** 2026-12-06
**Task:** NS-04-S3
**Classification:** R1 conditional bridge; no profile construction and no finite-energy blow-up theorem.

## 1. Purpose

The solenoidal Hardy–Leray bathtub estimate in DSS_SOLENOIDAL_HARDY_BATHTUB_GAP_20261206.md gives
\[
A(s)\ge \kappa\,\frac{B(s)^3}{C_\Omega^4},
\qquad
\kappa=\frac{1225}{1579776}.
\tag{1.1}
\]
Its linear form had used a separate phase-uniform lower bound \(B(s)\ge b_*>0\).

The weighted-\(L^2\) no-zero-phase lemma in DSS_PROFILE_WEIGHTED_L2_NO_ZERO_PHASE_LEMMA_20261206.md (merged PR #786) supplies a conditional way to obtain that lower bound from nontriviality of the profile. The missing link is the homogeneous div-curl identity, which remains valid even when \(W\notin L^2(\mathbb R^3)\).

## 2. Homogeneous div-curl identity

Assume \(W(s,\cdot)\) is smooth and divergence-free, with
\[
|W(s,y)|\le C_W(1+|y|)^{-1},
\qquad
|\nabla W(s,y)|\le C_G(1+|y|)^{-2}.
\tag{2.1}
\]
Then \(\nabla W\in L^2(\mathbb R^3)\) and \(\Omega=\nabla\times W\in L^2(\mathbb R^3)\), although \(W\) itself need not be in \(L^2\).

For each ball \(B_R\), the pointwise identity
\[
|\nabla W|^2-|\nabla\times W|^2
=\sum_{i,j}\partial_iW_j\,\partial_jW_i
\]
and integration by parts give, using \(\nabla\cdot W=0\),
\[
\int_{B_R}\left(|\nabla W|^2-|\nabla\times W|^2\right)\,dy
=\int_{\partial B_R}n_iW_j\partial_jW_i\,dS.
\tag{2.2}
\]
The boundary term satisfies
\[
\left|\int_{\partial B_R}n_iW_j\partial_jW_i\,dS\right|
\le 4\pi R^2\sup_{|y|=R}|W|\,\sup_{|y|=R}|\nabla W|
\le \frac{4\pi C_WC_G R^2}{(1+R)^3}
\longrightarrow0.
\tag{2.3}
\]
Both volume integrals converge as \(R\to\infty\). Therefore
\[
\boxed{
\|\nabla W(s)\|_2^2
=\|\nabla\times W(s)\|_2^2
=B(s).
}
\tag{2.4}
\]
No unweighted \(L^2\) assumption on \(W\) is used.

## 3. Bridge from PR #786

Under all hypotheses of the weighted-\(L^2\) no-zero-phase lemma, a nontrivial relative-periodic profile has
\[
F(s):=\|\nabla W(s)\|_2>0
\quad\text{for every }s,
\]
and continuity plus relative periodicity gives
\[
m_*:=\min_{s\in[0,S]}F(s)>0.
\tag{3.1}
\]
Combining (2.4) and (3.1) gives the phase-uniform vorticity lower bound
\[
\boxed{B(s)\ge m_*^2\quad\text{for every phase }s.}
\tag{3.2}
\]
Thus, conditional on PR #786's weighted uniqueness argument, the \(b_*>0\) hypothesis in (1.1)'s linear consequence is not an independent assumption: one may set \(b_*=m_*^2\).

Substitution into the NS-04-S2 estimate yields
\[
\boxed{
A(s)\ge
\kappa\,\frac{m_*^4}{C_\Omega^4}B(s).
}
\tag{3.3}
\]

## 4. Combined decay-constant compatibility

Assume also the hypotheses needed for the period-averaged enstrophy identity and the strain envelope used in DSS_DECAY_CONSTANT_COMPATIBILITY_OBSTRUCTION_20261206.md:
\[
\int_0^P\!\int_{\mathbb R^3}\Omega\cdot S\Omega
=\nu\int_0^P A(s)\,ds+\frac14\int_0^P B(s)\,ds,
\tag{4.1}
\]
\[
\Omega\cdot S\Omega
\le C_1C_\Omega^2(1+|y|)^{-6}.
\tag{4.2}
\]
Then
\[
\frac14\bar B+\frac{\nu\kappa}{C_\Omega^4}\overline{B^3}
\le \frac{44}{105}C_1C_\Omega^2.
\tag{4.3}
\]
Using \(B(s)\ge m_*^2\) gives the explicit necessary polynomial constraint
\[
\boxed{
\frac14m_*^2+
\nu\kappa\frac{m_*^6}{C_\Omega^4}
\le \frac{44}{105}C_1C_\Omega^2.
}
\tag{4.4}
\]
The left side is strictly increasing as a function of \(m_*^2\ge0\). Thus (4.4) gives an upper bound on the qualitative phase minimum in terms of the assumed decay constants. It does not provide a positive numerical lower enclosure for \(m_*\).

## 5. Important finite-energy limitation

PR #791, recorded in DSS_POSITIVE_TRACE_PHASE_MEASURE_OBSTRUCTION_20261206.md, proves a separate measure-theoretic obstruction: under the Type-I envelope \(|W|\le C_0(1+|y|)^{-1}\) and a positive averaged energy trace
\[
\lim_{R\to\infty}\frac1R
\int_0^P\int_{B_R}|W|^2\,dy\,ds=L>0,
\]
a positive-measure set of phases has infinite spatial \(L^2\) energy. An exact global DSS profile with that positive trace therefore cannot itself generate a finite-energy physical solution at every \(t<T\).

This bridge uses only \(\nabla W\in L^2\) and \(\Omega\in L^2\); it does not require \(W\in L^2\), so it remains compatible with that obstruction. But it does not repair it. For a finite-energy blow-up construction, the global-profile route must either avoid the positive-trace hypothesis or be replaced by a localized DSS core with a non-DSS finite-energy outer region. The latter requires a uniform-in-time core-to-tail gluing theorem controlling the cutoff commutator, pressure, and nonlinear flux.

## 6. Audit boundary and remaining obligations

- The div-curl identity (2.4) is proved here from the stated spatial decay and divergence-free condition.
- The positive minimum (3.1) is conditional on the weighted energy/pressure uniqueness argument in PR #786. Its cutoff limits, canonical pressure normalization, and weighted Calderón–Zygmund hypotheses still require independent verification for the exact profile class.
- The period-averaged enstrophy identity (4.1) still requires its own pressure, cutoff, and flux justification.
- The decay envelopes \(C_\Omega,C_1,C_W,C_G\) must be proved for a candidate profile, not inferred from this note.
- No exact profile is constructed, no finite-energy initial data are produced, and no finite-time blow-up is proved.

## References

- DSS_PROFILE_WEIGHTED_L2_NO_ZERO_PHASE_LEMMA_20261206.md (merged PR #786).
- DSS_SOLENOIDAL_HARDY_BATHTUB_GAP_20261206.md (merged PR #788).
- DSS_DECAY_CONSTANT_COMPATIBILITY_OBSTRUCTION_20261206.md (merged PR #785).
- DSS_POSITIVE_TRACE_PHASE_MEASURE_OBSTRUCTION_20261206.md (merged PR #791).
