# Exact period-sum classification for physical DSS mixed norms

**Date:** 2026-12-05  
**Parent:** Navier–Stokes master research programme; complements the physical/profile mixed-norm scaling audit.  
**Status:** exact measure-and-scaling lemma under a stated relative-periodicity hypothesis. Not a profile-existence or blow-up theorem.

## 1. Similarity change of variables

Let \(\tau=T-t=e^{-s}\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(s,y).
\]
For a spatial derivative of order \(k\), dimension \(d\), and finite exponents \(1\le a,m<\infty\),
\[
\|D_x^ku(t)\|_{L^m_x}^a\,dt
=e^{\gamma s}\|D_y^kW(s)\|_{L^m_y}^a\,ds,
\qquad
\gamma=\frac a2\left(k+1-\frac dm\right)-1.
\]
Thus the physical mixed norm on a terminal interval is exactly the weighted similarity-time integral
\[
\int_{t(s_0)}^T\|D_x^ku(t)\|_m^a\,dt
=\int_{s_0}^{\infty}e^{\gamma s}F(s)\,ds,
\quad F(s)=\|D_y^kW(s)\|_m^a.
\]
The critical line is \(2/a+d/m=k+1\), equivalently \(\gamma=0\).

## 2. Relative periodicity is enough

Suppose
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(d),
\]
for a fixed orthogonal map \(Q\). Since Lebesgue measure and derivative norms are invariant under orthogonal changes of variables,
\[
F(s+P)=F(s)
\]
for every derivative order \(k\) for which the norm is defined. No pointwise periodicity of the vector field in a fixed spatial frame is needed.

Assume \(F\in L^1_{\rm loc}\), is nonnegative and periodic, and has positive period mass
\[
M=\int_{s_0}^{s_0+P}F(s)\,ds>0.
\]
For \(\gamma\in\mathbb R\), define
\[
A_\gamma=\int_{s_0}^{s_0+P}e^{\gamma(s-s_0)}F(s)\,ds.
\]
Then \(A_\gamma>0\), and exact period decomposition gives, for every integer \(N\ge1\),
\[
\boxed{
\int_{s_0}^{s_0+NP}e^{\gamma s}F(s)\,ds
=e^{\gamma s_0}A_\gamma
\sum_{n=0}^{N-1}e^{\gamma nP}.
}
\]
Consequently:
- \(\gamma=0\): the integral equals \(NM\), so it diverges linearly in the number of similarity periods;
- \(\gamma>0\): it diverges geometrically at rate \(e^{\gamma NP}\);
- \(\gamma<0\): the infinite tail is finite, with exact value \(e^{\gamma s_0}A_\gamma/(1-e^{\gamma P})\).

The conclusion needs positive period mass. Periodicity plus finiteness alone does not imply divergence if \(F=0\) almost everywhere.

## 3. Interpretation for regularity criteria

At a critical physical mixed-norm exponent, a nonzero DSS or relative-DSS profile necessarily contributes a fixed positive amount on every similarity period. The corresponding physical terminal-time norm is therefore infinite. This is expected behavior for a nonzero critical DSS candidate, not a contradiction to a blow-up construction.

A regularity contradiction would require proving that the *physical solution* belongs to the exact finite mixed-norm class and time interval required by a valid continuation theorem. A finite profile norm on one similarity period does not provide that membership.

For \(k=0,d=3\), the critical line is the velocity Serrin line \(2/a+3/m=1\). For \(k=1,d=3\), it is the derivative critical line \(2/a+3/m=2\). Endpoints involving \(a=\infty\) or \(m=\infty\) require separate norm/measure formulations and are not included in this finite-exponent statement.

## 4. Proof boundary

This note proves only the change-of-variables identity and the weighted periodic-sum classification. It does not establish:
1. existence of a profile with the required relative periodicity;
2. the profile's positive period mass at any selected exponent;
3. the smoothness or decay needed for the similarity representation;
4. membership or nonmembership in any theorem's full hypothesis class beyond the displayed norm identity;
5. finite-time blow-up.

**Classification:** exact conditional DSS scaling lemma; no singularity construction.
