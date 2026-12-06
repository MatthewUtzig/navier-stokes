# Cancellation-free residual Betchov peak-strain certificate

**Date:** 2026-12-05
**Status:** exact algebraic refinement of a conditional necessary estimate.
**Parent:** [BETCHOV_L2_PERIOD_AVERAGED_RESIDUAL_FLOOR.md](BETCHOV_L2_PERIOD_AVERAGED_RESIDUAL_FLOOR.md).
**Scope:** certificate-ready screening of smooth approximate similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Setup and inherited estimate

Let \(W(s,y)\) be a smooth divergence-free approximate backward profile on
\(\mathbb T_P\times\mathbb R^3\), with enough decay to justify the period
enstrophy identity and the fractional-Betchov estimate. Define
\[
X(s)=\|\nabla W(s)\|_2,\quad
B=\overline{X^2}>0,\quad
R_2=\left(\overline{\|\mathcal R(s)\|_2^2}\right)^{1/2},
\quad \eta=R_2/\sqrt B.
\]
Here \(\mathcal R\) is the full residual in the profile equation, and the
overbar is the normalized average over one similarity period. Let
\(X_*=\operatorname*{ess\,sup}_{s\in[0,P]}X(s)\).

The parent estimate, using
\(C_f=(3\sqrt6\pi)^{-1}\), gives for \(0\le\eta<\sqrt\nu\)
\[
X_*\ge C_f^{-1}
\frac{4\nu z_*-2\eta}{3\sqrt{z_*}},
\qquad
z_*=\frac{\sqrt{\eta^2+3\nu}-\eta}{2\nu}.
\tag{1}
\]
This note rewrites (1) to avoid subtracting nearly equal positive terms
when the residual approaches its admissible threshold.
## 2. Closed form and cancellation-free identity

Put \(\sigma=\sqrt{\eta^2+3\nu}\). Since
\(4\nu z_*=2(\sigma-\eta)\), the numerator in (1) is
\(2(\sigma-2\eta)\). Also \(z_*=3/(2(\sigma+\eta))\). Thus the scalar minimum in
(1), before multiplication by \(C_f^{-1}\), is
\[
f_{\min}=\frac23\sqrt{\frac23}\,(\sigma-2\eta)\sqrt{\sigma+\eta}.
\]
Squaring and using \(C_f^{-2}=54\pi^2\) gives
\[
\boxed{
X_*^2\ge16\pi^2 F(\nu,\eta),\qquad
F(\nu,\eta)=
(\eta^2+3\nu)^{3/2}+\eta^3-9\nu\eta.
}
\tag{2}
\]

For \(0\le\eta<\sqrt\nu\), define
\[
a=(\eta^2+3\nu)^{3/2},\qquad
b=\eta(9\nu-\eta^2).
\]
Then \(F=a-b\), while direct expansion gives
\[
a^2-b^2
=(\eta^2+3\nu)^3-\eta^2(9\nu-\eta^2)^2
=27\nu(\nu-\eta^2)^2.
\]
Because \(a+b>0\), rationalization yields the equivalent positive-term
formula
\[
\boxed{
F(\nu,\eta)=
\frac{27\nu(\nu-\eta^2)^2}
{(\eta^2+3\nu)^{3/2}+\eta(9\nu-\eta^2)}.
}
\tag{3}
\]
Consequently,
\[
\boxed{
X_*\ge
4\pi\,
\frac{\sqrt{27\nu}\,(\nu-\eta^2)}
{\sqrt{(\eta^2+3\nu)^{3/2}+\eta(9\nu-\eta^2)}}.
}
\tag{4}
\]
Formula (3) avoids the cancellation in \(a-b\), especially as
\(\eta^2\uparrow\nu\). It is algebraically identical to (2), not a new
PDE estimate.
## 3. Dimensionless form and a simple conservative bound

Let \(\rho=\eta/\sqrt\nu\in[0,1)\), and set
\[
D(\rho)=(\rho^2+3)^{3/2}+\rho(9-\rho^2).
\]
Then (4) becomes
\[
\boxed{
\frac{X_*}{4\pi\nu^{3/4}}
\ge
\frac{\sqrt{27}(1-\rho^2)}{\sqrt{D(\rho)}}.
}
\tag{5}
\]
On \([0,1]\),
\[
D'(\rho)=3\rho\sqrt{\rho^2+3}+9-3\rho^2\ge6,
\qquad D(1)=16.
\]
Hence \(D(\rho)\le16\), giving the simpler but weaker certificate bound
\[
\boxed{
X_*\ge3\sqrt3\,\pi\nu^{3/4}
\left(1-\frac{\eta^2}{\nu}\right).
}
\tag{6}
\]
Also \(D(\rho)\ge D(0)=3\sqrt3\), so the exact dimensionless factor
in (5) is at most \(3^{3/4}(1-\rho^2)\). The lower estimate (6) is
asymptotically sharp in its linear vanishing order as \(\rho\uparrow1\).

At zero residual, (4) recovers
\(X_*\ge4\pi\,3^{3/4}\nu^{3/4}
=12\pi\,3^{-1/4}\nu^{3/4}\), exactly the parent result.
At \(\eta^2=\nu\), the positive floor degenerates to zero; the theorem
does not give a positive bound beyond that threshold.
## 4. Monotonicity and robust interval inputs

On the open region \(\nu>0\), \(0\le\eta<\sqrt\nu\),
\[
\partial_\nu F
=\frac92\left(\sqrt{\eta^2+3\nu}-2\eta\right)>0,
\]
because \(\eta^2+3\nu>4\eta^2\). Also
\[
\partial_\eta F
=3\left(\eta\sqrt{\eta^2+3\nu}+\eta^2-3\nu\right)<0.
\]
For the latter sign, \(3\nu-\eta^2>0\) and
\[
(3\nu-\eta^2)^2-\eta^2(\eta^2+3\nu)
=9\nu(\nu-\eta^2)>0.
\]
Thus the residual floor increases with viscosity and decreases with the
normalized residual budget.

Suppose a validated computation supplies outward enclosures
\[
\nu\in[\nu_-,\nu_+],\quad
R_2\in[R_-,R_+],\quad B\in[B_-,B_+],\quad
X_*\in[X_-,X_+],
\]
with \(\nu_->0\) and \(B_->0\). Set
\[
\eta_-=\frac{R_-}{\sqrt{B_+}},\qquad
\eta_+=\frac{R_+}{\sqrt{B_-}}.
\]
The whole input box is in the positive-floor regime only if
\[
\eta_+^2<\nu_-.
\tag{7}
\]
When (7) holds, monotonicity gives the rigorous lower and upper bounds
\[
F(\nu_-,\eta_+)\le F(\nu,\eta)\le F(\nu_+,\eta_-).
\tag{8}
\]
Use directed-rounding interval arithmetic (e.g. Arb/FLINT) for the
square roots and \(\pi\); do not evaluate (2) by ordinary floating-point
subtraction near the threshold.
## 5. Three-way certificate decision

Let \(\pi_-\le\pi\le\pi_+\) be certified bounds. With all quantities
positive and (7) established:

- **Certified rejection of the candidate:** if
  \[
  X_+^2<
  16\pi_-^2F(\nu_-,\eta_+),
  \]
  then even the largest possible peak-strain value is below the
  smallest required floor. The assumed profile/residual hypotheses
  cannot all hold.
- **This necessary gate is certified as satisfied:** if
  \[
  X_-^2\ge
  16\pi_+^2F(\nu_+,\eta_-),
  \]
  then every value in the input box satisfies this particular necessary
  inequality. This does not prove profile existence or stability.
- **Inconclusive:** otherwise, refine the interval enclosure or report
  that this scalar necessary condition does not decide the candidate.

If (7) fails, report **outside positive-floor regime** rather than
silently returning zero or rejecting the candidate.

The residual norm \(R_2\), period enstrophy \(B\), and peak strain \(X_*\)
must be certified over the complete spatial domain and full similarity
period. A finite-box computation needs rigorous exterior-tail and
between-time-node error bounds. A finite list of sampled times is not an
upper bound for an essential supremum.
## 6. Exact-rational regression and limitations

Run:

    python3 -B research/check_residual_betchov_cancellation_free_certificate.py

The companion checker uses rational triples for which
\(\sqrt{\eta^2+3\nu}\) is rational. It verifies the rationalization
identity, the zero-residual and threshold limits, the dimensionless
normalization, and the algebra behind the monotonicity signs. It does
not implement outward-rounded interval arithmetic.

For interval-valued rational inputs, use the independent exact-rational gate in
`residual_betchov_interval_gate.py`; its regression suite is
`test_residual_betchov_interval_gate.py`. It avoids floating-point and Arb
comparison semantics, but still requires certified whole-space/time input bounds.

The result inherits every analytic hypothesis of
BETCHOV_L2_PERIOD_AVERAGED_RESIDUAL_FLOOR.md: the period enstrophy
identity, vanishing boundary fluxes, the fractional-Betchov inequality,
and the whole-space residual norm. It is a necessary screening condition
for approximate profiles. It does not verify the Alpöge–Buckmaster
certificate, construct a DSS profile, establish the perturbative
profile-to-solution theorem, or prove finite-time blow-up.
