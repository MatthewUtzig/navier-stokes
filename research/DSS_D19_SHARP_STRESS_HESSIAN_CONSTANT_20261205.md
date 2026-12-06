# Sharp Frobenius bound for the D19 pressure harmonic Hessian

**Date:** 2026-12-05

**Classification:** exact maximization of the Frobenius norm of the fixed harmonic Hessian used in the D19 stress-multipole tail estimate. This improves the explicit tail constant; it does not change the coefficient fields or establish a nonzero resonance.

Let
\[
H(x,y,z)=z(x+iy)^{38}=z\,w^{38},\qquad w=x+iy.
\]
The nonzero Cartesian Hessian entries are
\[
H_{xx}=1406zw^{36},\quad H_{xy}=i1406zw^{36},\quad
H_{yy}=-1406zw^{36},
\]
\[
H_{xz}=38w^{37},\qquad H_{yz}=i38w^{37},
\]
and their symmetric counterparts. On \(S^2\), put \(t=|z|^2\), so \(|w|^2=1-t\). Then
\[
\|D^2H\|_F^2
=4\left(A\,t(1-t)^{36}+B(1-t)^{37}\right),
\qquad A=1406^2,\quad B=38^2.
\]
Define \(f(t)=A t(1-t)^{36}+B(1-t)^{37}\). Its derivative is
\[
f'(t)=(1-t)^{35}\left(A(1-37t)-37B(1-t)\right).
\]
The bracket is strictly decreasing and has its unique zero at
\[
t_*=\frac{A-37B}{37(A-B)}=\frac1{38}.
\]
Since \(f'(0)>0\) and \(f'(t)<0\) for \(t>1/38\), this is the global maximum (the endpoint values are smaller). At \(t_*=1/38\),
\[
f(t_*)=38^2\cdot37\left(\frac{37}{38}\right)^{36}.
\]
Consequently the exact supremum of the Frobenius norm is
\[
\boxed{
\sup_{\omega\in S^2}\|D^2H(\omega)\|_F
=76\sqrt{37}\left(\frac{37}{38}\right)^{18}
=:C_H^{\rm sharp}.
}
\]
In particular, exact integer comparison gives
\[
\boxed{C_H^{\rm sharp}<287.}
\]
The same constant applies to \(\overline H\), and
\[
|F_jG_i\,\partial_i\partial_j\overline H|
\leq C_H^{\rm sharp}|F||G|.
\]
Thus every angular and log-periodic Fourier tail estimate in the stress-multipole truncation theorem improves by replacing the former coarse constant \(76\sqrt{1370}\) with \(C_H^{\rm sharp}\) (or the convenient rational upper bound 287). The improvement is uniform across P-P, T-T, P-T and T-P sectors.

The coefficient-field Sobolev norms and the finite truncated stress sum are still required. A sharper constant reduces the certified tail but does not by itself establish nonvanishing for the exact profile.
