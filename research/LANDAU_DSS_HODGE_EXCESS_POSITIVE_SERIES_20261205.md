# Exact Landau-tail Hodge defect and its positive series

**Date:** 2026-12-05  
**Status:** exact calculation for the Landau family; conditional application to a DSS far-field coefficient. Not a profile-existence or blow-up theorem.

## 1. Why the Landau family is the relevant comparison

A stationary homogeneous degree-(-1) leading tail solves the stationary incompressible Navier–Stokes equations on the punctured space, provided the differentiated far-field limits exist. The classical Landau family supplies explicit smooth angular solutions of precisely this homogeneous stationary system.

Korolev and Šverák record the explicit family and the classification of smooth ((-1))-homogeneous stationary solutions in their 2011 paper, *On the large-distance asymptotics of steady state solutions of the Navier–Stokes equations in 3D exterior domains*, especially the discussion around equations (1.4)–(1.10) and the cited classification result. Their formulas are also consistent with the original Landau solutions. Reference: https://doi.org/10.1016/j.anihpc.2011.01.003

For viscosity one and parameter (a>1), the axisymmetric no-swirl Landau solution has spherical components
[
U_r=\frac2r\left(\frac{a^2-1}{(a-\cos\theta)^2}-1\right),
\qquad
U_\theta=-\frac{2\sin\theta}{r(a-\cos\theta)},
\qquad U_\varphi=0.
]
It is smooth on \(\mathbb R^3\setminus\{0\}\), homogeneous of degree (-1), and solves the unforced stationary equations pointwise there. Distributionally on all of \(\mathbb R^3\), it carries a point force at the origin; that point force is not part of the far-field coefficient equation on the punctured domain.

For viscosity \(\nu>0\), multiply velocity by \(\nu\) and pressure by \(\nu^2\).

## 2. Angular kinetic and vorticity coefficients

Put (c=\cos\theta), (s=\sin\theta), and write (U=r^{-1}A_a(\theta)). Then
[
A_r=2\left(\frac{a^2-1}{(a-c)^2}-1\right),
\qquad A_\theta=-\frac{2s}{a-c}.
]
For an axisymmetric swirl-free degree-(-1) field, the only vorticity component is
[
(\nabla\times U)_\varphi
=\frac1r\left(\partial_r(rU_\theta)-\partial_\theta U_r\right)
=\frac{C_\varphi(\theta)}{r^2},
]
where
[
C_\varphi=\frac{4(a^2-1)s}{(a-c)^3}.
]
Define the angular masses
[
L_a=\int_{S^2}|A_a|^2\,dS,
\qquad
M_a=\int_{S^2}|C_a|^2\,dS.
]
Since the integrands are axisymmetric, the integrals reduce to (2\pi\int_{-1}^1(\cdot)\,dc). Direct integration gives
[
L_a=2\pi I_L(a),\qquad
I_L(a)=\frac8{3(a^2-1)}
\left[
3a(a^2-1)\log\frac{a+1}{a-1}-6a^2+10
\right],
]
and
[
M_a=2\pi I_M(a),\qquad
I_M(a)=\frac{64(5a^2+1)}{15(a^2-1)^2}.
]

## 3. Positive exact series for the Hodge defect

Set (x=a^{-1}\in(0,1)). Expanding
[
\log\frac{a+1}{a-1}
=2\sum_{n=0}^\infty\frac{x^{2n+1}}{2n+1}
]
and the rational factors as geometric series gives
[
I_L(a)=\sum_{n=1}^\infty
\left(\frac{16}{2n+1}+\frac{32}{3}\right)x^{2n},
]
[
I_M(a)=\frac{64}{15}\sum_{n=1}^\infty(6n-1)x^{2n}.
]
Subtracting term by term yields the exact positive series
[
\boxed{
I_M(a)-\frac43I_L(a)
=\frac{256}{45}\sum_{n=2}^\infty
\frac{(n-1)(9n+7)}{2n+1}a^{-2n}>0.
}
]
Consequently every finite-parameter Landau profile satisfies the strict Hodge inequality
[
\boxed{\frac{M_a}{L_a}>\frac43.}
]
This is sharper than merely knowing that equality is impossible: the full defect is an explicit positive series.

The first terms are
[
I_M-\frac43I_L
=\frac{256}{9}a^{-4}
+\frac{17408}{315}a^{-6}
+\frac{11008}{135}a^{-8}+\cdots.
]
As (a\to\infty),
[
I_L=16a^{-2}+\frac{208}{15}a^{-4}+O(a^{-6}),
\qquad
I_M=\frac{64}{3}a^{-2}+\frac{704}{15}a^{-4}+O(a^{-6}),
]
so
[
\frac{M_a}{L_a}
=\frac43+\frac{16}{9a^2}+O(a^{-4}).
]
The sharp Hodge constant is approached only in the zero-amplitude limit (a\to\infty), not by any nonzero Landau profile.

## 4. Amplitude and viscosity normalization

For viscosity \(\nu\), the angular masses scale by \(\nu^2\). The kinetic amplitude (L_a\) is strictly decreasing in (a), because its series has strictly positive coefficients in (x=a^{-1}). It ranges from (+\infty) as (a\downarrow1) to (0) as (a\to\infty). Thus a prescribed nonzero angular kinetic mass uniquely determines the Landau parameter (a), and therefore determines the exact positive Hodge defect.

For a DSS period (P) with a stationary leading angular coefficient, the period-integrated coefficients are simply (P\nu^2L_a) and (P\nu^2M_a); their ratio is unchanged.

## 5. Research use and evidence boundary

If a candidate DSS profile has a differentiated far-field expansion whose leading coefficient is stationary, smooth on the sphere, and solves the homogeneous stationary coefficient equation, the known classification reduces that leading coefficient to the Landau family. The formulas above then give exact consistency checks for its kinetic and vorticity tails.

This does **not** prove that the Alpöge–Buckmaster profile has such an expansion, nor does it establish that its leading coefficient is stationary. The (r^{-1}) and (r^{-2}) pointwise envelopes alone do not imply convergence of (rW) or (r^2\omega). Establishing the differentiated asymptotics remains a separate proof obligation.

**Classification:** exact Landau-family integral and positive-series identity; conditional application to DSS far-field profiles only.
