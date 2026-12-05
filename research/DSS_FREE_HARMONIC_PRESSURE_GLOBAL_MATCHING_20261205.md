# Global matching of the free r^-6 P5 pressure mode

**Date:** 2026-12-05
**Status:** exact multipole identity for compactly supported data; tail scaling is conditional.

## 1. Why the local expansion leaves a free coefficient

The local pressure Poisson equation determines a particular solution but cannot determine an added harmonic term \(\gamma r^{-6}P_5(\cos\theta)\). For a globally defined decaying pressure, that coefficient is not an arbitrary gauge: it is fixed by the global velocity stress, subject to the existence of the required moments. The following identity makes the matching datum explicit.

## 2. Multipole formula

Let \(u\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) be divergence-free and set \(T_{ij}=u_i u_j\). Let pressure solve
\[
-\Delta p=\partial_i\partial_jT_{ij},\qquad p(x)\to0\quad(|x|\to\infty).
\]
With \(G(x)=1/(4\pi|x|)\), integration by parts gives
\[
p(x)=\int_{\mathbb R^3}\partial_i\partial_jG(x-y)T_{ij}(y)\,dy.
\]
For \(|x|\) outside the support, Taylor expansion yields
\[
p(x)=\sum_{m\ge0}\frac{(-1)^m}{m!}
M^{(m)}_{ij k_1\cdots k_m}
\partial_{ij k_1\cdots k_m}G(x),
\]
where
\[
M^{(m)}_{ij k_1\cdots k_m}
=\int y_{k_1}\cdots y_{k_m}u_i(y)u_j(y)\,dy.
\]
The \(m\)-th term is homogeneous of degree \(-3-m\). Therefore the \(r^{-6}\) pressure term comes exactly from \(m=3\), and its degree-five spherical-harmonic part is determined by the fully symmetric trace-free rank-five moment
\[
\mathsf M_{a_1\cdots a_5}
=\operatorname{STF}\operatorname{Sym}_{a_1\cdots a_5}
\int y_{a_3}y_{a_4}y_{a_5}u_{a_1}u_{a_2}\,dy.
\]
Using
\[
\partial_{a_1\cdots a_5}G(x)
=-\frac{9!!}{4\pi}r^{-6}
\widehat x_{\langle a_1\cdots a_5\rangle},
\]
the degree-five pressure multipole is
\[
\boxed{
p_{l=5}(x)=\frac{315}{8\pi}r^{-6}
\mathsf M_{a_1\cdots a_5}
\widehat x_{\langle a_1\cdots a_5\rangle}.
}
\]
The brackets denote the symmetric trace-free projection. This formula fixes the free harmonic coefficient from a global stress moment whenever that moment exists.

For an axisymmetric moment tensor, write \(\mathsf M=A\,e_{z\langle a_1}\cdots e_{z a_5\rangle}\). Since
\[
e_{z\langle a_1}\cdots e_{z a_5\rangle}
\widehat x_{\langle a_1\cdots a_5\rangle}
=\frac{8}{63}P_5(\cos\theta),
\]
the coefficient of \(r^{-6}P_5\) is \(5A/\pi\).

## 3. Consequence for a 1/r profile tail

If the candidate profile has \(|W(y)|\sim |y|^{-1}\), then \(T\sim |y|^{-2}\). The absolute size of the third stress moment has radial weight
\[
\int_0^R r^3\,r^{-2}\,r^2\,dr
=\frac{R^4}{4}.
\]
Thus the third moment is not controlled uniformly by the \(1/r\) tail alone. Angular cancellation may reduce or remove its STF component, but that must be proved from the actual profile; it cannot be inferred from the local pressure equation. A finite-energy cutoff at radius \(R\) can change the global \(l=5\) matching coefficient on the natural \(R^4\) scale unless additional cancellations or weighted bounds hold.

This explains why the local no-forced-log selection rule does not set the free \(r^{-6}P_5\) coefficient to zero. The coefficient is a global matching datum, and the non-finite-energy formal tail does not supply the required moment by itself.

## 4. Limitations and next task

The multipole identity is exact for smooth compactly supported velocity fields. Extending it to a noncompact profile requires sufficient weighted integrability and control of boundary terms. The \(1/r\) estimate alone is insufficient for the third moment. The next task is to compute the STF moment for the actual divergence-free finite-energy approximants, including the annular cutoff correction, and determine whether its degree-five component converges, cancels, or depends on the cutoff.

This is a pressure-matching calculation, not a DSS profile construction or a blow-up proof.

## 5. Reproducibility

Run:

    python3 -B research/check_dss_free_harmonic_pressure_multipole.py
    python3 -B research/test_dss_free_harmonic_pressure_multipole.py

The exact-rational checks verify the rank-five derivative coefficient, STF-to-Legendre normalization, and cutoff radial exponent. They do not evaluate the unknown profile moment.
