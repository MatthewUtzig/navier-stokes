# Weak DSS profile to finite-time classical breakdown: Lean proof-chain audit

**Snapshot:** 2026-12-05
**Upstream source:** \`tristanbuckmaster/navier-stokes\`, commit prefix \`1e1b2c5\`
**Purpose:** audit the logical route from a weak discretely self-similar profile to the whole-space no-global-smooth-solution conclusion, and make explicit what this implies for a classical solution from smooth data.

## 1. Main finding

The Lean development has a direct **weak-profile route** to whole-space breakdown. It does not need to establish the paper's smooth-profile regularity upgrade as an intermediate theorem.

The source-level chain is:

\[
\texttt{WeakPeriodicSimilarityProfileExists}
\Longrightarrow
\texttt{PeriodicLerayProfileExists}
\Longrightarrow
\texttt{BreakdownOnSpace}.
\]

The first implication is implemented by
\`Breakdown/Weak/OrbitBreakdown.lean\`; the final implication is assembled in
\`Breakdown/Weak/Main.lean\` and its statement wrapper in
\`Breakdown/Weak/StatementsOrbit.lean\`.

Separately, the certificate route is assembled in
\`Breakdown/Cert/Assembly.lean\` and closed in
\`Breakdown/Cert/Main.lean\`. The certificate theorem is conditional: the source proves what follows **if** a \`Certificate\` is supplied. The numerical certificate artifact and its external interval-arithmetic run are not supplied by the theorem declaration itself.

This distinction matters. A missing smoothness-upgrade step in the paper's prose is not automatically a missing step in the Lean weak-profile proof. The Lean proof takes a different route. That route still requires the weak-profile theorem and certificate hypotheses to be correct and the certificate to be instantiated.

## 2. What the formal conclusion says

\`Breakdown/Defs.lean\` defines \`BreakdownOnSpace\` for the unforced whole-space problem. Its data include smooth compactly supported divergence-free initial data, and its conclusion excludes a global smooth solution with bounded kinetic energy.

For a smooth solution of unforced Navier–Stokes, the energy identity gives
\[
\frac12\|u(t)\|_2^2+
\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=
\frac12\|u_0\|_2^2.
\tag{1}
\]
Thus every global smooth solution from the constructed finite-energy datum is automatically a global smooth bounded-energy solution. The formal conclusion therefore excludes a global smooth continuation for that datum.

The weak-profile class used by the Lean route is substantially weaker than a pointwise-smooth profile class. The definitions and supporting modules impose the weak periodic/DSS equation and divergence constraint together with the relevant space-time Sobolev bounds (including \(L^\infty_sL^6_y\), \(L^\infty_s\dot H^1_y\), and an \(L^2_s\dot H^2_y\)-type bound). The exact hypotheses are the Lean definitions, not a paraphrase of the paper's smooth-profile assumptions.

## 3. Classical finite-time blow-up consequence

Let \(u_0\in C_c^\infty(\mathbb R^3)\) be the datum supplied by \`BreakdownOnSpace\`, and let \(u\) be the maximal classical solution on \([0,T_*)\).

1. Local well-posedness for smooth divergence-free data gives \(T_*>0\) and a classical solution on \([0,T_*)\).
2. If \(T_*=\infty\), (1) makes this a global smooth bounded-energy solution, contradicting \`BreakdownOnSpace\`. Hence \(T_*<\infty\).
3. If \(\sup_{t<T_*}\|\nabla u(t)\|_2<\infty\), then the energy bound and Sobolev embedding give \(u\in L^\infty_tL^6_x\) up to \(T_*\). The Serrin continuation criterion (here \(p=\infty,q=6\), so \(2/p+3/q=1/2<1\)) extends the solution past \(T_*\), a contradiction.

Consequently,
\[
\boxed{T_*<\infty,\qquad
\limsup_{t\uparrow T_*}\|\nabla u(t)\|_{L^2(\mathbb R^3)}=\infty.}
\tag{2}
\]
The weak-profile route therefore implies finite-time classical breakdown from smooth compactly supported data, provided its profile-existence hypotheses are actually met.

**What (2) does not give:** it does not by itself establish the quantitative rate
\(\|\nabla u(t)\|_2\asymp(T_*-t)^{-1/4}\). That rate belongs to the paper's stronger smooth-profile/tracking statement and must not be attributed to the weak-profile route unless its additional hypotheses and estimates are separately established.

## 4. Theorem dependency ledger

| Layer | Lean source | Role | Remaining external obligation |
|---|---|---|---|
| Weak profile definition | \`Breakdown/Defs.lean\` | Defines the weak periodic similarity-profile proposition | Confirm exact correspondence with the intended PDE and paper |
| Weak profile to Leray profile | \`Breakdown/Weak/OrbitBreakdown.lean\` | Converts the weak DSS object to the periodic Leray-profile object | Independently audit all integrability, trace, and distributional steps |
| Leray profile to space breakdown | \`Breakdown/Weak/Main.lean\`, \`StatementsOrbit.lean\` | Produces \`BreakdownOnSpace\` | Audit localization, energy inequality, and weak–strong uniqueness |
| Certificate to profile | \`Breakdown/Cert/Assembly.lean\` | Converts the finite certificate hypotheses to a profile-existence statement | Obtain and reproduce the missing certificate and interval computation |
| Certificate to breakdown | \`Breakdown/Cert/Main.lean\` | Composes certificate-to-profile with breakdown | No concrete certificate inhabitant is supplied by this conditional theorem |

## 5. Source-integrity observations

A source scan of the relevant \`Breakdown\` modules at the pinned upstream snapshot found no explicit \`sorry\`, \`admit\`, \`axiom\`, or \`opaque\` declarations. This is only a text-level scan of the audited files; it does not inspect transitive imports or establish kernel acceptance.

A clean Lean build was **not** completed in this audit. The upstream checkout did not have the relevant compiled \`.lake/build\` artifacts available, and no large full-project build was launched. Do not describe this source audit as a Lean kernel replay.

The paper's human-readable proof and the Lean proof should be compared theorem by theorem. The weak-profile route may be a valid alternative proof route, but source presence alone does not establish that every formal definition exactly matches the intended theorem or that the numerical certificate satisfies those definitions.

## 6. Reproducible static source check

From a checkout of the upstream repository at the audited revision:

\`\`\`sh
python3 -B -W error research/check_alpoge_weak_profile_chain.py \\
  --lean-root /path/to/navier-stokes/lean
# Optional: append --expected-commit with the exact prefix from git rev-parse HEAD.
\`\`\`

The checker confirms that the named declarations occur in their expected source files and that the audited files contain no obvious placeholder/axiom markers. It is deliberately not a Lean parser, a proof checker, a certificate verifier, or a substitute for \`lake build\`.

## 7. Priority next steps

1. Obtain the certificate blob whose hash is referenced by the paper and verify the hash before parsing it.
2. Reproduce the 128-bit Arb/FLINT interval computation from a clean, pinned environment.
3. Compare every paper certificate inequality with the Lean \`Certificate\` fields, including norm conventions, quantifiers, symmetry, truncation, and tail bounds.
4. Independently audit the weak-profile-to-Leray-profile proof and the weak–strong uniqueness argument.
5. Run a clean targeted Lean build of \`Breakdown.Weak.Main\` and \`Breakdown.Cert.Main\` on a scratch filesystem with the toolchain and dependencies pinned.
6. Keep the quantitative \((T_*-t)^{-1/4}\) rate in a separate claim ledger from the weaker finite-time-breakdown conclusion (2).

## References

- Upstream Lean source, pinned repository: https://github.com/tristanbuckmaster/navier-stokes/tree/main/lean/Breakdown
- \`Breakdown/Defs.lean\`: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/Breakdown/Defs.lean
- \`Breakdown/Weak/OrbitBreakdown.lean\`: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/Breakdown/Weak/OrbitBreakdown.lean
- \`Breakdown/Weak/Main.lean\`: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/Breakdown/Weak/Main.lean
- \`Breakdown/Cert/Assembly.lean\`: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/Breakdown/Cert/Assembly.lean
- \`Breakdown/Cert/Main.lean\`: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/Breakdown/Cert/Main.lean
- Alpöge–Buckmaster paper, revision \`ad53419\`: https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/paper/finite-time-blow-up-navier-stokes.pdf
