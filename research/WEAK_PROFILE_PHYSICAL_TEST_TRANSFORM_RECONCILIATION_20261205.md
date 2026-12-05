# Weak-profile to physical weak Navier–Stokes: exact test transform

**Date:** 2026-12-05
**Status:** source-level reconciliation plus exact scaling audit. This closes the test-field/Jacobian bookkeeping for the weak physical equation; it does not prove profile existence, smoothness, or the missing certificate.

## 1. Scope and conclusion

The formal weak-profile predicate in **lean/Challenge.lean** already contains the exact similarity-time weak identity. The proof library carries it to physical time through **ScaledTestField**, **SliceIntegrand**, and **PhysicalIdentity**. This audit makes the scaling transparent and identifies the formal declarations that discharge it.

The conclusion is limited: a weak periodic similarity profile gives the corresponding physical weak evolution on compact time slabs below the terminal time. It does **not** by itself give the smooth-profile upgrade, the explicit \((T-t)^{-1/4}\) rate, or convergence to a smooth profile.

## 2. Direct PDE change of variables in three dimensions

Set
\[
\tau=1-t>0,\qquad s=-\log\tau,\qquad y=x/\sqrt{\tau},
\]
and reconstruct
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}q(s,y).
\]
For a compactly supported divergence-free profile test field \(\psi(s,y)\), take the physical test field
\[
\Phi(t,x)=\tau^{-1}\psi(s,x/\sqrt{\tau}).
\]
Then
\[
dt=\tau\,ds,\qquad dx=\tau^{3/2}dy,\qquad dx\,dt=\tau^{5/2}dy\,ds.
\]
The chain rule gives
\[
\partial_t\Phi=\tau^{-2}
\left(\partial_s\psi+\psi+\tfrac12(y\cdot\nabla)\psi\right),
\]
and
\[
\nabla_xu=\tau^{-1}\nabla_yW,\qquad
\nabla_x\Phi=\tau^{-3/2}\nabla_y\psi,\qquad
u\otimes u=\tau^{-1}W\otimes W.
\]
Thus each term in the divergence-free physical weak formulation
\[
\int\left[-u\cdot\partial_t\Phi
+\nu\nabla u:\nabla\Phi
-(u\otimes u):\nabla\Phi\right]dx\,dt=0
\]
has the common factor \(\tau^{-5/2}\), exactly cancelled by the Jacobian. Also
\[
\nabla_x\cdot\Phi=\tau^{-3/2}\nabla_y\cdot\psi=0,
\]
so the pressure term vanishes.

For viscosity \(\nu=1\), the resulting profile weak identity is
\[
\int\left[
-W\cdot\partial_s\psi-W\cdot\psi
-\tfrac12W\cdot((y\cdot\nabla)\psi)
+\nabla W:\nabla\psi
-(W\otimes W):\nabla\psi
\right]dy\,ds=0.
\]
This is precisely the integrand encoded by **weakSimilarityIntegrand** when \(G=\nabla W\). For general viscosity, the diffusion term carries the factor \(\nu\); the formal profile equation is normalized to viscosity one and the Lean README records the separate scaling to arbitrary \(\nu>0\).

## 3. Compact support and local integrability

A compact set in \((s,y)\) maps under \(t=1-e^{-s}\), \(x=e^{-s/2}y\) to a compact subset of \(t<1\), and conversely a compact physical test support bounded away from \(t=1\) maps to compact similarity support. The change of variables is a smooth diffeomorphism on every compact time slab below \(t=1\).

From the formal weak-profile bounds,
\[
\|W(s)\|_6\le C,\qquad \|\nabla W(s)\|_2\le C,
\]
the reconstructed field obeys
\[
\|u(t)\|_6=\tau^{-1/4}\|W(s)\|_6,\qquad
\|\nabla u(t)\|_2=\tau^{-1/4}\|\nabla W(s)\|_2.
\]
These are bounded on every compact time slab with \(t<1\). No time-continuity assertion for \(W\) is needed for this distributional change of variables; the stated measurability and uniform slice bounds suffice for local integrability.

## 4. Exact correspondence with the Lean source

The source-level chain is:

1. **lean/Challenge.lean:** **weakSimilarityIntegrand** has the five terms displayed above: time derivative, the coefficient \(-W\cdot\psi\), the radial-dilation term, weak-gradient pairing, and the quadratic transport term. **WeakPeriodicSimilarityProfileExists** supplies measurable \(W,G,H\), uniform \(L^6\)/\(L^2\) slice bounds, and the space-time weak identity.
2. **lean/Breakdown/Weak/Basic.lean:** **similarityScale** \(s_0,\sigma=\exp(-(\sigma-s_0)/2)\), **timeChange** \(s_0,\sigma=1-\exp(-(\sigma-s_0))\), and **physicalCurve** encode \(\lambda=\sqrt{\tau}\), \(dt/ds=\lambda^2\), and the physical dilation.
3. The same file defines **scaledTest** \(\alpha\,\lambda^2\,\mathrm{negSsp}\,\phi(\lambda y)\). This is the dualized test representative used by the abstract velocity pairing; it should not be identified pointwise with \(\Phi\) above without applying the embedding and dilation identities.
4. **lean/Breakdown/Weak/SliceIntegrand.lean:** **deriv_scaledTest** differentiates the scaled test and **pointwise** matches the profile integrand to **similarityRate**. **sliceIntegrand_holds** uses the weak-gradient and advection-by-parts identities.
5. **lean/Breakdown/Weak/PhysicalIdentity.lean:** **timeChange** has derivative \(\lambda^2\); **weakRate_timeChange** combines the pairing and trilinear dilation laws; **physicalIdentity_of_parts** obtains **IsTensorWeak (physicalCurve x s₀) (-1) 1**.
6. **lean/Breakdown/Weak/Main.lean:** **breakdownOnSpace_of_weak** composes the weak-profile orbit construction with the physical identity, good-time/mild-solution argument, and orbit breakdown theorem.

The direct \(\Phi\)-calculation above is an independent readable check of the same coefficients and Jacobian. The formal proof uses the dualized **scaledTest** representation and the **PairingDilate**/**TrilinearDilate** lemmas to implement that change of variables in its abstract state space.

## 5. Dimension check

In spatial dimension \(d\), the measure scales as \(dx\,dt=\tau^{1+d/2}dy\,ds\). If the physical test is \(\Phi=\tau^{-a}\psi\), all three weak terms have net exponent
\[
1+\frac d2-\frac12-a-1
=\frac{d-1}{2}-a.
\]
The diffusion and transport terms give the same exponent. Therefore the scale-invariant test weight is
\[
a=\frac{d-1}{2}.
\]
The integrated dilation coefficient is consequently \(-aW\cdot\psi\). In dimension three, \(a=1\), exactly the coefficient in **weakSimilarityIntegrand**. This check is useful for catching an erroneous \(3/2\) or \(1/2\) drift coefficient.

## 6. What is closed, and what remains open

**Closed by this source audit:** the 3D test-field scaling, the \(\tau^{5/2}\) Jacobian, pressure cancellation for divergence-free tests, and the coefficient \(-W\cdot\psi-\tfrac12W\cdot(y\cdot\nabla\psi)\) agree with the formal weak profile identity. The Lean library has an explicit route from the weak similarity identity to the physical tensor-weak identity and then to the qualitative **BreakdownOnSpace** conclusion.

**Not closed by this audit:**
- the actual Appendix B certificate and its interval verification;
- a fresh clean Lean rebuild at the pinned toolchain;
- the paper's Proposition 7.11 smooth-profile upgrade and Chae–Wolf decay upgrade as a separately matched theorem;
- the explicit \((T-t)^{-1/4}\) rate and convergence-to-profile conclusions, which the Lean README says are not part of the formal breakdown statements;
- any new existence result for a weak similarity profile.

In particular, do not infer \(W\in C_s\dot H^1\) from **WeakPeriodicSimilarityProfileExists**: the formal predicate states almost-everywhere strong measurability and slice bounds, not that continuity. The formal qualitative \(\mathbb R^3\) route avoids requiring the paper's smooth-profile upgrade.

## 7. Reproducibility

**research/check_weak_profile_test_scaling.py** checks the exact rational scaling exponents in dimensions 2 through 8 and asserts the 3D coefficient. It is an algebraic bookkeeping regression, not a PDE proof or a Lean build.
