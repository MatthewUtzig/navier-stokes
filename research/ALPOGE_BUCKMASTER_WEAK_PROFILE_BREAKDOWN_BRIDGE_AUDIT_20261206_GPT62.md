# Alpöge–Buckmaster formal weak-profile-to-breakdown bridge: source audit

**Date:** 2026-12-06  
**Status:** source-level proof-chain audit. The pinned Lean rebuild is running separately; no certificate data or external interval verifier have been obtained. This note does not claim the full blow-up result is independently verified.

## Main correction to the correspondence audit

The formalization's certificate theorem concludes a **weak periodic similarity profile**, not the smooth profile stated in paper Theorem 7.1. This difference is real, but it does not by itself invalidate the formal qualitative breakdown route on \(\mathbb R^3\).

The source contains a separate theorem
\[
\texttt{breakdownOnSpace\_of\_weak}:
\texttt{WeakPeriodicSimilarityProfileExists}\to\texttt{BreakdownOnSpace}.
\]
Thus the formalization does not need to prove the paper's smooth-profile upgrade in order to reach its weaker qualitative conclusion: existence of smooth compactly supported divergence-free initial data for which no global smooth bounded-energy solution exists.

The quantitative paper conclusions (the \(\dot H^1\) blow-up rate and convergence in similarity variables) are not encoded in \(\texttt{BreakdownOnSpace}\).

## Source-level proof chain

The following chain is visible in the pinned source commit \(\texttt{ad53419de079eb8f95f60313473374624a348546}\):

1. **Certificate to weak profile.** \(\texttt{Breakdown/Cert/ExtendedMain.lean}\) proves \(\texttt{extended\_certificate\_orbit\_proved}\). \(\texttt{Breakdown/Cert/Assembly.lean}\) assembles projection, coercivity, compactness, bordered invertibility, fixed-point, weak-equation and nonzero-profile obligations, then returns \(\texttt{WeakPeriodicSimilarityProfileExists}\).

2. **Weak profile to a physical orbit.** \(\texttt{Breakdown/Weak/Main.lean}\) calls \(\texttt{weakOrbitOfParts\_holds}\) with the analytic components for weak gradients, divergence, \(L^6\) velocity control, \(L^2\) gradient control, second derivatives over one period, weak similarity equation, time-change, mild formulation, and representative selection. \(\texttt{Breakdown/Weak/PhysicalIdentity.lean}\) derives the physical weak equation through the logarithmic time change \(t=1-e^{-(s-s_0)}\). \(\texttt{Breakdown/Weak/MildFromGood.lean}\) upgrades the good-time integral identity to the mild formulation on compact subintervals.

3. **Physical orbit to a smooth datum and an orbit-rate estimate.** \(\texttt{Breakdown/Weak/OrbitBreakdown.lean}\) applies \(\texttt{transferHolds\_of\_dichotomy}\) and \(\texttt{false\_of\_orbit\_rate}\) to the orbit obtained from the weak profile. The transfer machinery uses the compact-operator spectral dichotomy and the mild-solution framework to produce a smooth compactly supported divergence-free datum and a mild solution whose rescaled state approaches a nonzero periodic orbit at a positive rate.

4. **Contradiction with a global smooth bounded-energy solution.** \(\texttt{Breakdown/Uniqueness/LocalBlowup.lean}\) proves \(\texttt{false\_of\_orbit\_rate}\). Its key estimate is local \(L^6\) on a fixed ball: the rescaled restriction of a smooth solution bounded on the compact physical cylinder tends to zero because the dilation contributes a factor \(\sqrt{\mu}\), while the orbit's nonzero local \(L^6\) norm repeats under the period/isometry. The assumed positive orbit-approximation rate makes the difference tend to zero as well, contradicting nonzero orbit mass.

5. **Uniqueness bridge.** \(\texttt{Breakdown/Uniqueness/Blowup.lean}\) uses \(\texttt{agree\_of\_mildRegular}\) to show that any smooth solution with bounded energy and the same initial datum agrees with the constructed mild solution before the breakdown time. The orbit-rate contradiction therefore rules out such a global smooth bounded-energy solution.

6. **Formal statement.** \(\texttt{Breakdown/Defs.lean}\) defines \(\texttt{BreakdownOnSpace}\) using a smooth compactly supported divergence-free datum and nonexistence of a global smooth solution with uniformly bounded kinetic energy. \(\texttt{Challenge.lean}\) states the theorem with \(\texttt{sorry}\); \(\texttt{Solution.lean}\) supplies the proof from the \(\texttt{Breakdown}\) library.

## Why the weak-profile route is mathematically significant

The weak profile assumptions are not simply \(W\in L^6\). They include:
- weak spatial gradient \(G\) with uniform-in-time \(L^2\) control;
- weak second derivative \(H\), square-integrable over a similarity period;
- divergence-free condition;
- the weak similarity equation against compactly supported divergence-free space-time tests;
- nontriviality in space-time;
- exact discrete similarity recurrence up to a linear isometry.

The proof then constructs a physical mild solution, obtains a nonzero recurrent orbit in a Hilbert-space realization, and uses a spectral dichotomy to generate a positive-rate orbit approximation. This is a substantive route from weak similarity data to qualitative breakdown, not merely a restatement of the smooth-profile theorem.

## Remaining proof and certificate obligations

This source-level bridge does **not** instantiate the certificate. The external construction still requires:
1. the actual numerical certificate data matching the published SHA-256;
2. the exact outward-rounded Arb/FLINT verifier and its complete environment;
3. independent replay of all Appendix B inequalities and cell/join conditions;
4. clean pinned Lean build and comparator/axiom checks;
5. reconciliation of the paper's and Lean's differing certificate definitions and the paper's extra quantitative conclusions.

The current clone contains no file matching the published certificate digest. A source-level build cannot substitute for the missing data-to-certificate computation.

## Verification status

- [x] Pinned source and theorem declarations inspected.
- [x] Weak-profile-to-breakdown chain traced through the source modules listed above.
- [x] The qualitative conclusion is distinguished from the paper's rate/convergence conclusions.
- [ ] Full pinned lake build completed (in progress at time of this audit).
- [ ] Comparator theorem-statement checks and axiom reports completed.
- [ ] External certificate obtained and SHA-256 verified.
- [ ] Independent Arb/FLINT interval replay completed.

**Conclusion:** the apparent weak-versus-smooth mismatch is not, by itself, a blocker for the formal qualitative \(\mathbb R^3\) breakdown theorem. The decisive blocker remains instantiating the certificate hypothesis with the claimed, independently verified numerical data.