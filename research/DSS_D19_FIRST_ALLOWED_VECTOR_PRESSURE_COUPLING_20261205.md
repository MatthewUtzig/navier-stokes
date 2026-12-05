# First D19-allowed vector pressure coupling

**Date:** 2026-12-05

**Classification:** exact Gaussian-rational model calculation. It proves that the first symmetry-allowed resonant pressure channel is not annihilated by incompressibility or D19/Floquet selection alone for the stated pair. It does not evaluate the exact Alpöge–Buckmaster profile coefficients, the complete order-19 source, or establish blow-up.

## 1. Model divergence-free poloidal modes

Write c=cos(theta), s=sin(theta), and use unnormalized harmonics

\[
Y_{19,19}=s^{19}e^{i19\phi},\qquad
Y_{20,19}=c s^{19}e^{i19\phi}.
\]

For a scalar spherical harmonic Y_{ell,m}, define

\[
U_{ell,m,lambda}
=r^{-lambda}\left(Y_{ell,m}e_r+
\frac{2-lambda}{ell(ell+1)}\nabla_{S^2}Y_{ell,m}\right).
\]

Since Delta_{S^2}Y=-ell(ell+1)Y, direct divergence calculation gives div U=0.

Choose the first symmetry-compatible radial orders a=9 and b=10, so

\[
lambda_1=1+2a=19,\qquad lambda_2=1+2b=21,
\]

with tangential coefficients

\[
t_1=\frac{2-19}{19\cdot20}=-\frac{17}{380},
\qquad
t_2=\frac{2-21}{20\cdot21}=-\frac{19}{420}.
\]

The two modes have (ell,m,n)=(19,19,1) and (20,19,-1). Each obeys m=19j and n congruent to j modulo 2.

## 2. Exact pressure-source contraction

Let G_i be the spherical-orthonormal gradient matrix after factoring out
r^{-lambda_i-1}e^{i19phi}. The exact checker constructs all nine entries from the spherical covariant-gradient formulas and verifies

\[
\operatorname{tr}G_1=\operatorname{tr}G_2=0.
\]

The cross contribution to tr((grad U)^2) is

\[
\operatorname{tr}(G_1G_2+G_2G_1)
=2\operatorname{tr}(G_1G_2).
\]

Exact Gaussian-rational arithmetic gives the canonical representation

\[
\frac{6403}{210}
\left(c-2c^3+c^5\right)s^{34}e^{i38\phi}
=\boxed{\frac{6403}{210}c s^{38}e^{i38\phi}}.
\]

The full radial factor is r^{-42}, because the gradients scale as r^{-20} and r^{-22}. With the convention

\[
-\Delta p=\partial_i u_j\,\partial_j u_i,
\]

this is the corresponding positive cross-source coefficient. Reversing the Poisson sign convention reverses its sign but not its nonvanishing.

## 3. Projection onto the first resonant pressure harmonic

The first allowed mean resonance is (ell,m,n)=(39,38,0). Its unnormalized angular harmonic is

\[
Y_{39,38}=c s^{38}e^{i38\phi}.
\]

Thus the model cross source is already proportional to the target harmonic. The unnormalized polar projection, excluding the azimuthal factor 2pi, is

\[
J=\frac{6403}{210}
\int_{-1}^{1}c^2(1-c^2)^{38}\,dc
=\boxed{\frac{60474625179628676606590976}
{550302524703764553262917375}}>0.
\]

The full spherical inner product is 2pi J. The exact checker independently obtains the same value by combining the c^2, c^4 and c^6 beta moments with weight (1-c^2)^36.

The pressure radial exponent -40 is resonant because

\[
(-40)(-39)-39\cdot40=0.
\]

Consequently, this model-pair source has a nonzero projection onto the harmonic radial channel and requires the corresponding logarithmic radial correction in the truncated asymptotic pressure equation.

## 4. D19 symmetrization

Under H=R_x(pi), the input mode phases are

\[
(-1)^{19+19}=+1,\qquad
(-1)^{20+19}=-1,
\]

while the output (ell,m)=(39,38) phase is -1. The invariant real input combinations are therefore the plus combination for the first mode and the minus combination for the second. Their m=+38 and m=-38 cross terms match the invariant output combination, so the projection survives D19 symmetrization.

The temporal frequencies add as 1+(-1)=0, and the azimuthal indices add as 19+19=38. This is precisely the first allowed zero-frequency resonant channel.

## 5. Reproducibility and limitations

Run from the repository root:

    python3 -B -W error research/check_dss_d19_first_allowed_vector_pressure_coupling.py

The standard-library checker verifies:
- both vector fields are exactly divergence-free;
- the D19 half-turn phases and screw parity;
- the exact Gaussian-rational gradient contraction;
- the reduced angular source (6403/210)c sin(theta)^38;
- the exact positive beta-function projection;
- the radial resonance identity.

This is a model-pair calculation. It does **not** show that the exact profile has nonzero amplitudes in these two modes, nor that the complete order-19 source sum remains nonzero after all other mode pairs, pressure/constraint corrections and D19 partners are included. Other contributions may cancel this one.

The decisive next task remains to obtain the exact certificate coefficients for the (19,19,1) and (20,19,-1) modes and compute the complete order-19 pressure-source projection.

## References

- Levent Alpöge and Tristan Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, 20 November 2026, candidate D19 and half-period screw symmetries.
- Repository companion: `DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md`.
