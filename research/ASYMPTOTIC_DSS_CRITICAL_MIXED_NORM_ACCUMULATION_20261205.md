# Asymptotically DSS profiles force accumulation of critical physical mixed norms

**Date:** 2026-12-05
**Status:** conditional functional-analytic lemma; no profile construction and no blow-up theorem.
**Parent:** three-dimensional Navier–Stokes DSS physical/profile scaling audit.

## 1. Similarity variables and the physical mixed-norm identity

Let \(\tau=T-t=e^{-s}\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(s,y).
\]
For spatial dimension \(d\), derivative order \(k\geq0\), and finite exponents \(1\leq a,m<\infty\),
\[
\|D_x^ku(t)\|_{L^m_x}
=e^{\frac12(k+1-d/m)s}\|D_y^kW(s)\|_{L^m_y}.
\]
Since \(dt=e^{-s}ds\),
\[
\int_{t(s_0)}^T\|D_x^ku(t)\|_m^a\,dt
=\int_{s_0}^{\infty}e^{\gamma s}F(s)^a\,ds,\qquad
F(s)=\|D_y^kW(s)\|_m,
\]
where
\[
\gamma=\frac a2\left(k+1-\frac dm\right)-1.
\]
The physical mixed norm is critical exactly when \(2/a+d/m=k+1\), equivalently \(\gamma=0\).

## 2. Asymptotic-periodicity hypothesis

Fix a similarity-time period \(P>0\), and define the period translates
\[
W_n(\sigma,y)=W(\sigma+nP,y),\qquad 0\leq\sigma<P.
\]
Assume that, for some profile \(W_\infty\),
\[
D_y^kW_n\longrightarrow D_y^kW_\infty
\quad\hbox{in }L^a((0,P);L^m(\mathbb R^d))
\]
as \(n\to\infty\), with
\[
c:=\|D_y^kW_\infty\|_{L^a_\sigma L^m_y}>0.
\]
This is a strong asymptotic DSS assumption in the indicated Bochner norm. It is not implied by boundedness of a weaker norm, nor by numerical visual similarity.

By norm continuity,
\[
c_n:=\|D_y^kW_n\|_{L^a_\sigma L^m_y}\longrightarrow c.
\]
Consequently, there is \(n_0\) such that \(c_n\geq c/2\) for all \(n\geq n_0\).

## 3. Critical accumulation theorem

At criticality \(\gamma=0\), the physical integral over the \(n\)-th similarity-time period is exactly
\[
\int_{nP}^{(n+1)P}F(s)^a\,ds=c_n^a.
\]
Therefore, for every \(N>n_0\),
\[
\boxed{
\int_{n_0P}^{NP}F(s)^a\,ds
=\sum_{n=n_0}^{N-1}c_n^a
\geq (N-n_0)(c/2)^a.
}
\]
Letting \(N\to\infty\) proves
\[
\int_{t(n_0P)}^T\|D_x^ku(t)\|_m^a\,dt=\infty.
\]

Thus a nonzero asymptotic DSS limit in the critical profile Bochner norm forces divergence of the corresponding physical critical mixed norm. Exact periodicity is unnecessary.

## 3a. Weaker recurrent-mass hypothesis

The proof above uses profile convergence only to obtain an eventual positive lower bound for the scalar period masses. In fact, the minimal hypothesis for this conclusion is simply
\[
\boxed{\liminf_{n\to\infty}c_n>0.}
\]
If \(c_*:=\tfrac12\liminf_n c_n\), then \(c_n\geq c_*\) for all sufficiently large \(n\), and the same linear lower bound follows. No convergence of the period-translated profiles, no limiting profile, and no asymptotic phase alignment are needed. This covers recurrent or oscillatory profile dynamics whenever the critical period mass does not decay to zero.

Conversely, if \(c_n\to0\), this argument alone gives no conclusion: the series \(\sum_n c_n^a\) may converge or diverge. The exact criterion at criticality is the divergence of that period-mass series; a positive liminf is a convenient sufficient condition, not a necessary one.

This scalar formulation is the sharper statement to use when a PDE argument supplies only periodwise norm lower bounds rather than strong profile convergence.

This conclusion is a norm-accumulation statement. It is compatible with a singularity and does not itself prove blow-up. To derive a contradiction from a continuation theorem, one must separately establish that the physical solution satisfies all hypotheses of that theorem on the relevant interval and domain.

## 4. Noncritical weights

For general \(\gamma\), the \(n\)-th period contributes
\[
e^{\gamma nP}
\int_0^P e^{\gamma\sigma}
\|D_y^kW_n(\sigma)\|_m^a\,d\sigma.
\]
Because \(e^{\gamma\sigma}\) is bounded above and below by positive constants on \([0,P]\), norm convergence to a nonzero limit gives two-sided positive bounds on the period factor for all sufficiently large \(n\). Hence:

- \(\gamma=0\): contributions are bounded below by a positive constant; the sum diverges linearly.
- \(\gamma>0\): contributions grow geometrically; the sum diverges.
- \(\gamma<0\): if the period norms \(c_n\) are uniformly bounded, the weighted tail is summable.

The \(\gamma<0\) conclusion uses boundedness of the sequence of period norms, which follows from convergence in the stated Bochner space.

## 5. Relative-periodic profiles

The argument is unchanged if the limiting profile is periodic only up to a fixed orthogonal spatial transformation, provided the transformation preserves the \(L^m\) norm of the \(k\)-th derivative. More generally, the theorem only needs convergence of the scalar period norms \(c_n\) to a strictly positive finite limit; profile convergence is one sufficient condition.

## 6. Verification boundary

The accompanying exact-rational checker tests the discrete lower-bound and geometric-weight implications on rational sequences. It does not prove Bochner convergence, solve the profile PDE, establish pressure compatibility, or construct a Navier–Stokes solution.

**Classification:** conditional functional-analytic strengthening of the exact DSS accumulation lemma; not a finite-time blow-up result.
