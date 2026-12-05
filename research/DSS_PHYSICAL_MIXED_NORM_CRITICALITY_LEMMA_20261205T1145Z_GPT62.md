# DSS physical mixed-norm criticality lemma

**Date:** 2026-12-05
**Parent:** master Navier–Stokes blow-up research; extends the physical/profile change-of-variables audit.
**Status:** exact scaling lemma conditional on the stated similarity representation. Not a profile-existence or blow-up theorem.

Let \(\tau=T-t=e^{-s}\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(s,y).
\]
In spatial dimension \(d\), for an integer \(k\geq0\),
\[
D_x^k u(t,x)=\tau^{-(k+1)/2}(D_y^kW)(s,y).
\]
The spatial Jacobian \(dx=\tau^{d/2}dy\) gives, for finite \(1\leq m<\infty\),
\[
\|D_x^ku(t)\|_{L^m_x}
=\tau^{-(k+1)/2+d/(2m)}
\|D_y^kW(s)\|_{L^m_y}.
\]
For finite \(1\leq a<\infty\), since \(dt=\tau ds\),
\[
\boxed{
\int_{t(s_0)}^T\|D_x^ku(t)\|_m^a\,dt
=
\int_{s_0}^{\infty}
e^{\gamma_{a,m,k,d}s}
\|D_y^kW(s)\|_m^a\,ds,
\quad
\gamma_{a,m,k,d}=\frac a2\left(k+1-\frac dm\right)-1.
}
\]
Thus the physical mixed norm is scale-critical precisely when
\[
\boxed{\frac2a+\frac dm=k+1.}
\]
For \(d=3\), this recovers the velocity Serrin line at \(k=0\), and the first-derivative critical line at \(k=1\). The same derivation works in other dimensions; it is a scaling identity, not a claim that the corresponding regularity theorem is known in every dimension.

**DSS consequence.** Suppose \(W\) is periodic in similarity time with period \(P>0\), and
\[
0<M:=\int_0^P\|D_y^kW(s)\|_m^a\,ds<\infty.
\]
At criticality, each similarity period contributes exactly \(M\) to the physical integral, so the terminal-time physical mixed norm diverges linearly with the number of periods. If \(\gamma>0\), the weighted integral diverges at least exponentially along periods. If \(\gamma<0\), periodic boundedness makes the weighted tail integrable.

The same conclusion holds for relative periodicity under a fixed orthogonal spatial transformation whenever the derivative norm is invariant under that transformation.

This is a scaling/measure statement, not a contradiction to regularity criteria: a nonzero DSS candidate at a critical exponent naturally fails the corresponding finite critical norm. A regularity contradiction requires proving that the reconstructed physical solution belongs to the exact function class and interval required by the relevant theorem. The lemma does not supply that membership.

A rational-arithmetic regression checker accompanies this note. It verifies the exponent identities on representative rational points of the velocity and derivative critical lines in three dimensions, general dimensions, and either side of criticality. It does not verify the continuum PDE or construct a blow-up solution.
