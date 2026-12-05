# DSS master proof-dependency audit — 2026-12-05

**Classification:** research coordination and proof audit. This document is not a blow-up theorem and does not promote conditional results to established theorems.

**Refresh:** incorporates merged PRs #491, #673, #748, and #515. Earlier statements in this audit that PR #491 remained blocked by a half-clock mismatch are superseded.

## 1. Physical similarity clock

Let \(\tau=T-t\), \(y=x/\sqrt{\tau}\), and use
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}P(s,y),\qquad s=-\log\tau.
\]
Then
\[
\frac{ds}{dt}=\frac1{\tau},\qquad \frac{dy}{dt}=\frac{y}{2\tau},
\]
and
\[
\partial_tu=\tau^{-3/2}
\left(W_s+\frac12y\cdot\nabla W+\frac12W\right).
\]
The unforced incompressible Navier–Stokes equation becomes
\[
W_s+W\cdot\nabla W+\frac12y\cdot\nabla W
+\frac12W+\nabla P=\nu\Delta W,\qquad \nabla\cdot W=0.
\]
Thus a profile equation with coefficient one on \(\partial_sW\) is consistent with \(s=-\log\tau\). A period \(P\) in \(s\) corresponds to physical scale ratio \(e^{-P}\).

The alternative coordinate \(\eta=-\log\sqrt{\tau}\) satisfies \(s=2\eta\). If the profile is reparameterized by \(\eta\), its time derivative, coefficients, integration measure, and period must all be transformed together. The exact chain-rule audit is merged in [PR #673](https://github.com/MatthewUtzig/navier-stokes/pull/673); the general \(s\)-versus-\(\eta\) and phase-uniformity audit is merged in [PR #748](https://github.com/MatthewUtzig/navier-stokes/pull/748).

The earlier draft's claim that PR #491 used \(s=-\tfrac12\log\tau\) with the coefficient-one profile equation is stale. The merged PR #491 reconstruction uses \(s=-\log(1-t)\) for \(T=1\), consistently with the profile equation.

## 2. Zero-trace exclusion and positive shell trace

[PR #491](https://github.com/MatthewUtzig/navier-stokes/pull/491) is **merged** (merge commit **181dedf1b4b0ddb16b3f2b9b661e4943bc5106b6**). Its proof is recorded in [DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md](DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md).

The result is conditional, not unconditional. It assumes the candidate smooth DSS profile, the stated profile and pressure decay, the canonical pressure gauge, the local energy identity and its boundary-flux limits, the manuscript's profile-to-physical reconstruction, and the asserted physical gradient blow-up. Under those hypotheses, the argument excludes zero period-averaged shell trace \(L_{\rm av}=0\): that case yields a physical suitable weak solution in \(L^\infty_tL^3_x\), contradicting the claimed endpoint singularity by the Escauriaza–Seregin–Šverák criterion. Hence the candidate class has \(L_{\rm av}>0\).

### Phase upgrade actually used in PR #491

The PR #491 proof does not require a common equicontinuity modulus for the infinite-radius energy. Its upgrade is an upper-bound argument using finite-radius continuous approximants.

Write
\[
E_R(s)=\int_{B_R}|W(s,y)|^2\,dy,\qquad
E_\infty(s)=\sup_{R>0}E_R(s).
\]
The periodic energy ODE gives \(E_\infty(s)\le C\) for almost every \(s\), with one constant \(C\). Fix any phase \(s_0\). Choose \(s_j\to s_0\) from that full-measure set. For each fixed finite \(R\),
\[
E_R(s_j)\le E_\infty(s_j)\le C.
\]
Smoothness of the profile makes \(E_R\) continuous in \(s\), so \(E_R(s_0)\le C\). This holds for every finite \(R\); monotone convergence as \(R\to\infty\) gives \(E_\infty(s_0)\le C\). Thus the upper bound holds at every phase.

This is distinct from the general a.e.-to-every-phase **lower-liminf** lemma in PR #748. That lemma correctly requires a common equicontinuity modulus for arbitrary lower-liminf bounds; it is not an additional hypothesis for the finite-radius continuity/monotone-limit upper bound above. Fatou alone is not being used to upgrade a lower bound.

**Dependency status:** zero-trace exclusion is a merged conditional theorem; positive trace is a conditional necessary property of an already existing profile. It is not a profile-existence theorem.

## 3. Far-field log-shell transport and critical-\(L^3\) consequences

For \(r=|y|\), \(\eta=\log r\), and \(Z(s,\eta,\theta)=rW(s,r\theta)\), the linear similarity drift gives
\[
\partial_sZ+\frac12\partial_\eta Z=\mathcal R(s,\eta,\theta).
\]
The characteristic pullback is
\[
Y(s,\eta,\theta)=Z(s,\eta+s/2,\theta).
\]
A minus shift does not cancel the displayed transport operator.

[PR #515](https://github.com/MatthewUtzig/navier-stokes/pull/515) is **merged** (merge commit **4c711c96e3ea2b697f3a83d94f15d96186041f30**). Under its stated profile, pressure, and remainder bounds, it derives a nonzero log-periodic far-field coefficient \(F\), fixed-phase log-shell mass bounds, the orthogonal relative-return extension, and the candidate's half-period \(\pi/19\) rotational enhancement of the explicit critical-\(L^3\) shell-density lower bound.

These are conditional properties of an existing profile. The nonzero-\(F\) and shell-density conclusions depend on the positive-trace result in Section 2 and the stated far-field estimates. They do not construct an exact DSS profile. The identity-period far-field note uses the period-averaged coefficient \(L_{\rm av}\); the fixed-phase and relative-\(H^{-1}\) notes use the period-integrated coefficient \(L_{\rm int}=P L_{\rm av}\).

The exact-rational checker for the half-period coefficient verifies the algebraic constants and shrinking-ball exponent. It does not verify the profile hypotheses, the numerical certificate, or the full PDE theorem.

## 4. Corrected proof-dependency graph

\[
\boxed{\text{exact nonzero smooth DSS profile existence}}\quad\text{(open)}
\]
\[
\begin{array}{c}
\downarrow\\[-2pt]
\text{profile regularity, pressure/decay bounds, exact symmetries}\\
\downarrow\\[-2pt]
\text{consistent profile-to-physical reconstruction and gradient blow-up}
\end{array}
\]
\[
\begin{array}{ccc}
\downarrow && \searrow\\
\text{zero-trace ESS exclusion} && \text{Floquet spectrum / stable manifold}\\
\downarrow && \downarrow\\
L_{\rm av}>0 && \text{smooth finite-energy data reconstruction}\\
\downarrow && \downarrow\\
F\ne0\text{ and critical-}L^3\text{ shell lower bounds} && \text{actual unforced solution}\\
&&\downarrow\\
&&\text{finite-time breakdown}
\end{array}
\]

The arrows denote separate conditional proof obligations. In particular, \(L_{\rm av}>0\), \(F\ne0\), and the critical-\(L^3\) shell lower bounds are necessary consequences of a profile satisfying the hypotheses; they are not steps that establish exact profile existence. A nonzero far-field coefficient is not an exact profile, and a profile is not by itself a smooth finite-energy initial-data construction.

## 5. Remaining acceptance gates

1. Establish exact nonzero smooth DSS profile existence, or independently reproduce the complete certificate and its formal theorem correspondence.
2. Verify all profile regularity, pressure gauge, decay, symmetry, and physical reconstruction hypotheses in the same similarity-time convention.
3. Preserve the conditional zero-trace/ESS exclusion and its positive-trace conclusion; do not promote it to profile existence.
4. Verify the characteristic sign, remainder integrability, far-field limit, and fixed-phase shell estimates.
5. Establish the required Floquet spectrum and stable-manifold result.
6. Reconstruct smooth finite-energy initial data and prove the actual unforced solution follows the required trajectory.
7. Prove finite-time loss of regularity for that actual solution.
8. Independently reproduce the complete end-to-end argument.

**Current conclusion:** the DSS route now has a corrected clock, a merged conditional positive-trace theorem, and merged conditional far-field/critical-\(L^3\) consequences. The exact profile/certificate, stability, finite-energy reconstruction, and final breakdown chain remain unclosed. This audit does not establish finite-time blow-up for smooth finite-energy 3D Navier–Stokes data.
