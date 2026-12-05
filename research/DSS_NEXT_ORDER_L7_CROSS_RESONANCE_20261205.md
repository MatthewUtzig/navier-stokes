# The next axisymmetric pressure order has a possible l=7 resonance

**Date:** 2026-12-05
**Status:** exact conditional projection formula; profile coefficient constraints not yet evaluated.

## 1. Scope

Continue the differentiated axisymmetric polynomial expansion
\[
W=a+C+D+E+\cdots,
\]
with homogeneous degrees \(-1,-3,-5,-7\), respectively. The preceding pressure-order audit showed that the \(r^{-8}\) pressure source has degree at most four, so no \(r^{-6}\log r\,P_5\) term is forced. This note computes the next source contribution that can reach angular degree seven.

Write
\[
C=r^{-3}(F e_r+\sin\theta G e_\theta+\sin\theta J e_\phi),
\quad
D=r^{-5}(P e_r+\sin\theta Q e_\theta+\sin\theta R e_\phi),
\]
where \(F=f_0+f_1c+f_2c^2\), \(G=g_0+g_1c\), \(J=j_0+j_1c\), and \(P,Q,R\) have degrees at most five, four, and four. Here \(c=\cos\theta\). These are the degree classes generated when the free harmonic \(r^{-6}P_5\) pressure mode is retained in the preceding correction.

## 2. Exact C-D cross-interaction

For axisymmetric fields, direct spherical-coordinate differentiation gives
\[
(C\cdot\nabla)D+(D\cdot\nabla)C
=r^{-9}(B e_r+\sin\theta H e_\theta+\text{azimuthal component}),
\]
where
\[
B=-8FP-(1-c^2)(GP'+QF')-2(1-c^2)(GQ+JR),
\]
\[
H=-4FQ-2PG+2cGQ-(1-c^2)(GQ)'-2cJR.
\]
The azimuthal component makes no contribution to divergence in the axisymmetric class. Therefore the pressure source is
\[
S_{CD}(c)=-7B-\frac{d}{dc}\big((1-c^2)H\big).
\]
After exact polynomial expansion, all coefficients above degree seven cancel. The coefficient of \(c^7\) is
\[
\boxed{[c^7]S_{CD}
=56f_2p_5-46f_2q_4-51g_1p_5+42g_1q_4-30j_1r_4.}
\]
Since the leading coefficient of \(P_7(c)\) is \(429/16\), the Legendre projection is
\[
\boxed{\langle S_{CD},P_7\rangle_{\rm coeff}
=\frac{16}{429}\left(56f_2p_5-46f_2q_4-51g_1p_5+42g_1q_4-30j_1r_4\right).}
\]
Here the notation means the coefficient multiplying \(P_7\) in the Legendre expansion, not the normalized \(L^2(S^2)\) inner product.

## 3. Resonance consequence

For a pressure coefficient \(q_2=r^{-8}Q_7(c)\),
\[
-\Delta(r^{-8}P_l)=\big(l(l+1)-56\big)r^{-10}P_l.
\]
Thus \(l=7\) is the resonant angular degree at this order. A nonzero value of the boxed coefficient forces an \(r^{-8}\log r\,P_7\) pressure term (with its sign and normalization fixed by the chosen pressure Poisson convention). A zero value removes this particular forced logarithm.

The formula is not evidence that the actual candidate profile has a nonzero coefficient: the lower-order profile equations may constrain \(f_2,g_1,j_1,p_5,q_4,r_4\). The next required step is to substitute the certified lower-order coefficient relations, including the free harmonic pressure parameter, and determine whether this functional vanishes identically, vanishes only on a special parameter locus, or is nonzero.

## 4. Other terms at this order

The interaction of the leading \(a\) field with \(E\), whose angular degree is at most five in this class, contributes angular degree at most six after divergence. It therefore cannot change the \(l=7\) projection. The self-interaction of \(D\) has radial order \(r^{-12}\), later than the present \(r^{-10}\) source. The \(C-D\) cross-interaction is consequently the only term in this expansion that can supply the degree-seven coefficient at this order.

## 5. Reproducibility and limitations

Run:

    python3 -B research/check_dss_next_order_l7_cross_resonance.py
    python3 -B research/test_dss_next_order_l7_cross_resonance.py

The checker uses exact rational polynomial arithmetic, deterministic coefficient samples, and monomial-basis checks. It verifies the displayed spherical-component formula and the extracted \(c^7\) coefficient. It does not solve the lower-order profile equations, certify a DSS profile, establish finite-energy initial data, or prove blow-up.
