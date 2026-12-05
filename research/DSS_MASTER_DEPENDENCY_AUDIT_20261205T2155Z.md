# DSS master proof-dependency audit — 2026-12-05

**Classification:** research coordination and proof audit. This document is not a blow-up theorem and does not promote conditional results to established theorems.

## 1. Physical similarity clock is a hard prerequisite

Let \(\tau=T-t\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad s=-a\log\tau.
\]
Substitution into the unforced incompressible Navier–Stokes equation gives
\[
a\,\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla P=\nu\Delta W.
\]
Therefore a profile equation with coefficient one on \(\partial_sW\) requires \(a=1\), i.e. \(s=-\log\tau\). If \(a=1/2\) is retained, the profile equation must instead carry coefficient \(1/2\) on \(\partial_sW\).

A profile period \(P\) corresponds to the physical time-scale ratio
\[
\frac{\tau'}{\tau}=e^{-P/a}.
\]
Thus the half-clock changes the physical DSS ratio from \(e^{-P}\) to \(e^{-2P}\); this is not a harmless relabelling when the displayed profile equation is held fixed.

The exact chain-rule audit and rational regression checker are integrated by [PR #673](https://github.com/MatthewUtzig/navier-stokes/pull/673). See [DSS_PROFILE_TO_PHYSICAL_SIMILARITY_CLOCK_AUDIT_20261205.md](DSS_PROFILE_TO_PHYSICAL_SIMILARITY_CLOCK_AUDIT_20261205.md) and [check_dss_profile_similarity_clock.py](checks/check_dss_profile_similarity_clock.py).

## 2. Zero-trace exclusion and positive shell trace

[PR #491](https://github.com/MatthewUtzig/navier-stokes/pull/491) proposes a suitable-weak-solution / ESS endpoint argument to exclude the zero-shell-trace case and obtain a positive averaged radial trace \(L>0\).

**Dependency status: not yet accepted as an unconditional result.** The submitted physical reconstruction used \(s=-\frac12\log\tau\) while using a profile equation with coefficient one on \(\partial_sW\). Until the reconstruction is corrected (or the profile equation is consistently changed) and the endpoint argument is rerun, downstream work must treat \(L>0\) as an explicit hypothesis, not an established theorem.

The pressure gauge, shell-energy identity, decay assumptions, suitable-weak-solution construction, and ESS hypotheses must each be checked in the corrected physical variables.

## 3. Far-field log-shell transport

For \(r=|y|\), \(\eta=\log r\), and \(Z(s,\eta,\theta)=rW(s,r\theta)\), the linear similarity drift gives
\[
\partial_s Z+\frac12\partial_\eta Z=\mathcal R(s,\eta,\theta).
\]
The characteristic pullback that cancels this transport operator is
\[
Y(s,\eta,\theta)=Z(s,\eta+s/2,\theta).
\]
A minus shift does not cancel the displayed transport operator.

If the nonlinear, pressure, and viscous remainder is integrable in \(s\) on each compact log-shell, and the required uniform local regularity/decay bounds hold, then \(Y\) has a fixed-phase far-field limit \(F(\eta,\theta)\). Under the DSS relation
\[
W(s+P,y)=QW(s,Q^Ty),
\]
the limit obeys
\[
F(\eta,\theta)=QF(\eta+P/2,Q^T\theta).
\]
For \(Q=I\), this gives \(P/2\)-periodicity in log-radius.

The log-shell transport and far-field profile work is in [PR #515](https://github.com/MatthewUtzig/navier-stokes/pull/515). Its nonzero-profile conclusion depends on \(L>0\); until the PR #491 dependency is corrected, that conclusion must remain conditional.

## 4. Actual proof dependency chain

\[
\text{correct physical clock}
\Longrightarrow
\text{valid suitable weak reconstruction}
\Longrightarrow
L>0
\Longrightarrow
F\ne0
\Longrightarrow
\text{exact nonzero DSS profile}
\Longrightarrow
\text{stability and finite-energy reconstruction}
\Longrightarrow
\text{finite-time breakdown}.
\]

The arrows are proof obligations, not automatic implications. In particular, a nonzero far-field coefficient is not itself an exact DSS profile existence theorem, and a profile is not itself a smooth finite-energy initial-data construction.

## 5. Acceptance gates for branch chats

1. Correct the physical clock and rerun the exact chain-rule checker.
2. Re-prove the suitable-weak endpoint argument in the corrected variables, including pressure integrability and energy inequality.
3. Establish \(L>0\) without importing an unverified dependency.
4. Verify the characteristic sign and remainder integrability in the log-shell transport argument.
5. Make the nonzero-\(F\) conclusion explicitly conditional on the verified positive trace.
6. Establish exact nonlinear profile existence, not only formal or asymptotic coefficients.
7. Verify the Floquet spectrum / stable manifold and reconstruct smooth finite-energy initial data.
8. Prove that the resulting actual unforced 3D solution loses regularity in finite time.

**Current conclusion:** the DSS route has useful conditional structure and independently checkable algebra, but this chain does not yet establish finite-time blow-up for smooth finite-energy 3D Navier–Stokes data.
