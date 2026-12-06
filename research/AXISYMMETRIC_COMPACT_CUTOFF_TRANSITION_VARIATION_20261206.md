# Quantitative transition debt for compact radial localization

Date: 2026-12-06 UTC
Status: exact cutoff identity and variation lower bound; not a Navier–Stokes counterexample or blow-up criterion.

## 1. Weighted flux identity

For the axisymmetric swirl quotient \(\xi=u^\theta/r\), the recombined radial term is
\[
-\xi^2-2r\xi\partial_r\xi=-\partial_r(r\xi^2).
\]
With cylindrical radial measure and a radial weight \(\varphi\), integration by parts gives
\[
\int_0^\infty \varphi(r)r[-\partial_r(r\xi^2)]\,dr
=\int_0^\infty (r^2\varphi(r))'\xi^2\,dr,
\]
when the boundary terms vanish. Put \(q=r^2\varphi\). The localized coefficient is \(q'\), not a positive multiple of \(\varphi\).

## 2. A quantitative transition lower bound

Suppose \(\varphi\in C_c^1([0,\infty))\), \(\varphi\ge0\), and \(\varphi(r)=1\) on \([0,R]\). Then \(q(R)=R^2\), while \(q\) vanishes for sufficiently large \(r\). For any \(S>R\) beyond the support,
\[
\int_R^S q'(r)\,dr=q(S)-q(R)=-R^2.
\]
Writing \((q')_-:=\max\{-q',0\}\), we obtain the exact unavoidable transition-debt bound
\[
\boxed{\int_R^S (q')_-(r)\,dr\ge R^2.}
\tag{2}
\]
Equality holds if and only if \(q'\le0\) almost everywhere on the transition interval. Thus a plateau-preserving compact localization must carry at least \(R^2\) of negative coefficient mass outside its core. This strengthens the qualitative sign-change observation by quantifying the negative variation independently of the cutoff's detailed shape.

For a scaled cutoff \(\varphi_R(r)=\chi(r/R)\), with \(\chi=1\) on \([0,1]\) and compact support, the same bound scales as \(R^2\). It is therefore dimensionally consistent with the radial flux coefficient.

## 3. Explicit smooth-transition witness

Let \(s=r-1\) on \(1\le r\le2\), and choose
\[
\chi(r)=1-3s^2+2s^3.
\]
Extend \(\chi=1\) for \(r\le1\) and \(\chi=0\) for \(r\ge2\). This is a nonnegative \(C^1\) plateau cutoff. At \(r=3/2\), exact arithmetic gives
\[
\chi=\tfrac12,\qquad \chi'=-\tfrac32,\qquad
(r^2\chi)'=2r\chi+r^2\chi'=-\tfrac{15}{8}<0.
\]
The fundamental-theorem estimate (2) gives negative variation at least one on \([1,2]\), regardless of any additional oscillations in the transition.

## 4. What this does and does not prove

- **Proved:** every compact plateau cutoff incurs a quantitatively nonzero negative transition coefficient.
- **Not proved:** that the weighted PDE contribution \(\int (q')_-\xi^2\,dr\,dz\) is large along any Navier–Stokes solution. The swirl quotient may be small on the transition annulus.
- **Next PDE obligation:** control the transition-weighted swirl mass by transport, pressure, or a scale-consistent tail estimate without assuming the desired regularity bound.
- **No blow-up conclusion:** this is an obstruction to a sign-only localization argument, not evidence of an actual singularity.

## 5. Verification

The companion checker uses exact rational arithmetic for the plateau values, transition value, derivative sign, and the endpoint variation identity. It checks the algebraic lower bound, not a PDE estimate.
