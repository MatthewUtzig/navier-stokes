# DSS trace-to-localized-data dependency graph

**Snapshot:** 2026-12-05  
**Status:** conditional analytic research chain; no blow-up theorem is certified by this graph.

## Dependency map

\[
\begin{array}{c}
\text{DSS profile equation + first-order tails}\\
\downarrow\\
\text{uniform log-annular spatial bounds}\\
\downarrow\\
\text{uniform }H^{-1}\text{ time derivative and }H^1\text{ annular bounds}\\
\downarrow\\
\text{log-annular }C_s^{1/5}\text{ modulus for }Z(s,\rho,\theta)
\end{array}
\]

In parallel:
\[
\begin{array}{c}
\text{spherical energy-flux identity}\\
\downarrow\\
S(R)=L+O(R^{-2}),\quad L\ge0\\
\downarrow\\
\text{assume }L=0\\
\downarrow\\
\text{improved }W=O(r^{-11/9})\text{ tail}\\
\downarrow\\
\text{canonical pressure tail and local-energy extension}\\
\downarrow\\
\text{Escauriaza--Seregin--Sverak local regularity contradiction}\\
\downarrow\\
L>0
\end{array}
\]

The positive trace then supports two complementary phase-selection routes:

1. **Compactness route:** \(F_R(s)=R^{-1}\int_{B_R}|W(s)|^2\) is uniformly bounded and \(1/5\)-Hölder in \(s\); its period average tends to \(L>0\). Arzelà--Ascoli selects a fixed phase with linearly growing mass along a radius subsequence.
2. **Tangent-aligned route:** the nonzero transported tangent gives a positive-measure phase set with repeated high-value log-annuli. A diagonal selection gives one fixed phase with both linearly growing truncated \(L^2\) mass and divergent critical \(L^3\) norm.

For either selected phase:
\[
\text{cutoff } \chi_R W
\quad+\quad
\text{Bogovskii annular correction}
\quad\longrightarrow\quad
V_R\in H^1_{\rm div}\cap L^2_c,
\]
with
\[
\|V_R\|_2^2\asymp R,\qquad
\|\nabla(V_R-W)\|_2=O(R^{-1/2}).
\]
After physical scaling \(\tau_R=\delta^2/R^2\), this gives smooth compactly supported divergence-free data with
\[
0<c\delta\le\|U_R\|_2^2\le C\delta,
\qquad
\|\nabla(U_R-U_R^{\rm prof})\|_2=O(\delta^{-1/2}).
\]

## Quantitative certificate bridge

If the validated profile certificate supplies \(S(R_0)\in[s_-,s_+]\) and the analytic trace theorem supplies \(|S(R)-L|\le C_+/R^2\), then
\[
L\ge L_0:=s_- - C_+/R_0^2.
\]
When \(L_0>0\), the compactness route gives an explicit phase-mass constant \(L_0/(2P)\). The tangent-aligned route gives its own constant from the certified high-value set.

## Remaining theorem-level gap

The cutoff construction is not itself a blow-up proof. The exact perturbation norm in the unforced DSS stability theorem must be audited.

- A \(\dot H^1\) stability neighborhood may be compatible with the \(O(\delta^{-1/2})\) physical cutoff error by taking \(\delta\) large.
- A small \(L^3\) or finite-\(L^{3,q}\) neighborhood is not supplied: the tangent-aligned sequence has divergent critical \(L^3\) norm.
- An \(L^2\)-neighborhood of the untruncated profile trace is unavailable when that trace has a \(1/r\)-scale tail and infinite global kinetic energy.

The next mathematical decision is therefore determined by the exact norm and hypotheses of the profile stability theorem. The certificate audit and independent theorem review must resolve that before any claim of smooth finite-energy blow-up is made.
