# Exact weighted-tail identity for periodic similarity profiles

**Date:** 2026-12-05
**Status:** exact measure-theoretic identity conditional on periodicity and integrability; not a Navier–Stokes profile-existence or blow-up theorem.

Let \(P>0\), let \(f\in L^1(0,P)\) be nonnegative and \(P\)-periodic, and set
\[
M=\int_0^P f(r)\,dr,\qquad
C_\gamma=\int_0^P e^{\gamma r}f(r)\,dr.
\]
If \(M>0\), then \(C_\gamma>0\) for every finite real \(\gamma\). For every integer \(N\geq1\), periodicity and the substitution \(s=nP+r\) give the exact block identity
\[
\int_{nP}^{(n+1)P}e^{\gamma s}f(s)\,ds
=e^{\gamma nP}C_\gamma.
\]
Summing the blocks yields
\[
\boxed{
\int_0^{NP}e^{\gamma s}f(s)\,ds=
\begin{cases}
NM,&\gamma=0,\\[2mm]
C_\gamma\dfrac{e^{\gamma NP}-1}{e^{\gamma P}-1},&\gamma\ne0.
\end{cases}}
\]
Consequently:

- If \(\gamma<0\), the infinite weighted tail is finite and equals \(C_\gamma/(1-e^{\gamma P})\).
- If \(\gamma=0\), the integral grows exactly linearly as \(NM\).
- If \(\gamma>0\), it grows geometrically, with exact block ratio \(e^{\gamma P}>1\).

For a discretely self-similar profile, take \(f(s)=\|D_y^kW(s)\|_{L^m_y}^a\), when this is nonnegative, integrable over one period, and periodic. The physical mixed-norm change of variables supplies
\[
\gamma=\frac a2\left(k+1-\frac dm\right)-1.
\]
This gives a sharp trichotomy for the accumulated physical mixed norm. At criticality, a nonzero periodic profile has infinite terminal physical mixed norm by linear accumulation of identical period masses. This does not contradict a regularity criterion unless the criterion's hypotheses are established for the reconstructed physical solution; in particular, a finite one-period profile norm is not a finite terminal physical-time norm.

The identity is independent of the PDE. Its use in a Navier–Stokes argument remains conditional on the similarity representation, the relevant Bochner measurability/integrability, and actual profile periodicity (or an appropriately norm-invariant relative periodicity).

**Classification:** exact periodic weighted-integral lemma; no singularity construction and no proof of profile existence.
