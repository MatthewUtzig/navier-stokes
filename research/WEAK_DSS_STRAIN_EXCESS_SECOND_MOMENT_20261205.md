# Weak-DSS strain-excess second moment

**Date:** 2026-12-05  
**Status:** Conditional necessary estimate derived from the weak-profile predicate; not a profile construction or blow-up theorem.

## Statement

Let a nontrivial weak discretely self-similar similarity profile satisfy the hypotheses recorded in `lean/Challenge.lean` and the weak-class enstrophy identity

\[
A+\frac14 B
=\frac1P\int_0^P\!\int_{\mathbb R^3}\Omega\cdot S\Omega,
\qquad
A=\frac1P\int_0^P\|\nabla\Omega\|_2^2 ds>0,
\quad
B=\frac1P\int_0^P\|\Omega\|_2^2 ds>0.
\]

Here \(\Omega=\nabla\times W\), \(S=(\nabla W+\nabla W^T)/2\), and \(\lambda=\lambda_{\max}(S)\). Then

\[
\boxed{
\frac1P\int_0^P\!\int_{\mathbb R^3}
(\lambda-\tfrac14)_+^2 |\Omega|^2
\;\geq\;\frac{A^2}{B}.
}
\]

The integral is interpreted in the extended nonnegative sense. The estimate is valid without a global pointwise strain cap.

## Proof

The Rayleigh quotient inequality gives
\[
\Omega\cdot S\Omega\leq\lambda|\Omega|^2
\quad\text{a.e.}
\]
Combining this with the enstrophy identity yields
\[
\frac1P\int_0^P\!\int
(\lambda-\tfrac14)|\Omega|^2\geq A.
\]
Since \((z)_+\geq z\), and \(|\Omega|^2\geq0\),
\[
M_1:=\frac1P\int_0^P\!\int
(\lambda-\tfrac14)_+|\Omega|^2\geq A.
\]
The weak-class integrability ledger for the profile gives
\(\lambda|\Omega|^2\in L^1((0,P)\times\mathbb R^3)\), since
\(|\lambda|\leq|\nabla W|\) and
\(\nabla W,\Omega\in L^4_sL^3_y\). Thus \(M_1\) is finite; allowing the extended interpretation would also make the next inequality automatic if it were infinite.

Apply Cauchy--Schwarz to the finite measure
\[
d\mu=P^{-1}|\Omega(s,y)|^2\,ds\,dy,
\qquad \mu(\mathbb R\times\mathbb R^3)=B,
\]
and the nonnegative function \(f=(\lambda-1/4)_+\):
\[
M_1^2=\left(\int f\,d\mu\right)^2
\leq\left(\int f^2\,d\mu\right)\left(\int1\,d\mu\right)
=B M_2.
\]
Consequently \(M_2\geq M_1^2/B\geq A^2/B\), as claimed. \(\square\)

## Why this is useful

The preceding weak-DSS hierarchy gives, for every \(c<1/4+A/B\) and \(p\geq1\),
\[
\frac1P\int\!\int(\lambda-c)_+^p|\Omega|^2
\geq\frac{[A+(1/4-c)B]^p}{B^{p-1}}.
\]
The present statement isolates the scale-free endpoint \(c=1/4,p=2\), making the weak-class second-moment constraint directly comparable with the smooth-profile optimized strain-excess estimate. It requires no separate finite-cap integration argument.

## Proof boundary

This is a necessary condition on any profile satisfying the stated weak predicate and enstrophy identity. It does **not** prove that such a nonzero profile exists, verify any external numerical certificate, establish a weak-to-smooth upgrade, or prove finite-time blow-up from smooth finite-energy data. The identity and its hypotheses must be independently checked in the target formalization.

## Reproducibility

Run:
`python3 -B research/check_weak_dss_strain_second_moment.py`

The companion checker verifies the finite weighted Cauchy--Schwarz inequality and the endpoint specialization using exact rational arithmetic. It is an algebra regression, not a PDE proof.
