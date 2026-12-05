# Two-sided moving-torus DSS rigidity

**Date:** 2026-12-05
**Status:** conditional kinematic obstruction; not a statement about whole-space DSS profiles.

## 1. Hypotheses

Let \(\Lambda\subset\mathbb R^3\) be a full-rank lattice and set
\[
\Lambda_s=e^{s/2}\Lambda,\qquad s\in\mathbb R.
\]
Suppose \(U:\mathbb R\times\mathbb R^3\to\mathbb R^3\) is continuous in
space and satisfies:

1. For every \(s\in\mathbb R\), \(U(s,\cdot)\) is periodic with every
   period in \(\Lambda_s\).
2. There are \(P>0\) and \(Q\in O(3)\) such that the exact relative-DSS
   identity
   \[
   U(s+P,y)=Q\,U(s,Q^{-1}y)
   \tag{1}
   \]
   holds for every \(s\in\mathbb R\) and \(y\in\mathbb R^3\).

The full-line condition is essential: it permits iteration of (1)
backwards while retaining the moving-lattice periodicity at every
earlier similarity time.

## 2. Arbitrarily fine period lattices

Iterating (1) backwards \(n\) times gives
\[
U(s,y)=Q^nU(s-nP,Q^{-n}y).
\tag{2}
\]
At time \(s-nP\), the profile has period lattice
\[
\Lambda_{s-nP}=e^{-nP/2}\Lambda_s.
\]
If \(\lambda\in\Lambda_{s-nP}\), then (2) shows that
\(Q^n\lambda\) is a period of \(U(s,\cdot)\). Hence \(U(s,\cdot)\)
has the full-rank period lattice
\[
\Gamma_{n,s}=Q^n e^{-nP/2}\Lambda_s.
\tag{3}
\]
Because \(Q\) is orthogonal, its action preserves the covering radius.
If \(\rho(\Lambda_s)\) denotes the covering radius of \(\Lambda_s\),
then
\[
\rho(\Gamma_{n,s})
=e^{-nP/2}\rho(\Lambda_s)\longrightarrow0.
\tag{4}
\]

## 3. Rigidity theorem

**Theorem.** Under hypotheses 1--2, \(U(s,\cdot)\) is spatially
constant for every \(s\).

**Proof.** Fix \(s\), \(y\), and an arbitrary displacement
\(h\in\mathbb R^3\). Since \(\Gamma_{n,s}\) is a full-rank lattice,
there is \(\lambda_n\in\Gamma_{n,s}\) such that
\[
|h-\lambda_n|\le \rho(\Gamma_{n,s})\longrightarrow0.
\]
Each \(\lambda_n\) is a period of \(U(s,\cdot)\), so
\(U(s,y+\lambda_n)=U(s,y)\). By continuity and
\(\lambda_n\to h\),
\[
U(s,y+h)=\lim_{n\to\infty}U(s,y+\lambda_n)=U(s,y).
\]
Since \(h\) is arbitrary, \(U(s,\cdot)\) is constant. \(\square\)

No arithmetic assumption on \(e^{P/2}\) is needed. In particular, the
one-step rational-commensurability exception disappears when the
two-sided DSS orbit and moving-lattice periodicity are both available:
even for \(e^{P/2}=2\), the backward iterates give the arbitrarily fine
lattices \(2^{-n}\Lambda_s\).

## 4. Navier--Stokes consequence

For a periodic-domain Navier--Stokes reconstruction, spatially constant
velocity has zero gradient, zero vorticity, and zero nonlinear
transport. With periodic pressure and no external forcing, the physical
velocity is constant in time as well. Such a profile cannot produce
finite-time blow-up.

Therefore a nontrivial periodic-domain DSS blow-up construction cannot
satisfy all of the following simultaneously:

- a profile defined on the full similarity-time line;
- a full-rank moving period lattice \(\Lambda_s=e^{s/2}\Lambda\) at
  every similarity time;
- exact relative DSS closure (1) with a fixed orthogonal \(Q\) and
  positive period \(P\).

At least one of these hypotheses must fail.

## 5. Scope and non-claims

- This is a kinematic period-group obstruction; it does not use the
  Navier--Stokes PDE, Betchov's identity, or an energy estimate.
- It applies to the periodic moving-lattice branch only. It does not
  apply to whole-space profiles on \(\mathbb R^3\) without a full-rank
  spatial period lattice.
- It does not apply to a one-sided profile on \(s\ge s_0\) unless the
  moving-lattice periodicity is also established on its full
  two-sided DSS extension.
- It does not apply if the DSS relation includes additional translations
  or if the spatial period lattice does not scale exactly as stated.
- It does not contradict the existence of a whole-space DSS profile;
  it rules out this particular full-line moving-torus realization.

**Research implication.** Before spending compute on a periodic moving-
torus blow-up ansatz, verify whether its profile and lattice conditions
really hold on the full DSS orbit. If they do, the ansatz is
kinematically trivial and should be abandoned rather than numerically
optimized.
