# All vector-harmonic types can feed the first D19 pressure resonance

**Date:** 2026-12-05
**Branch:** research/dss-d19-vector-type-pressure-couplings-20261205
**Evidence class:** exact Gaussian-rational model-pair calculations plus representation-theoretic selection rules. This is not a profile-coefficient calculation, certificate verification, or blow-up theorem.

## 1. Result

The first zero-frequency odd pressure channel allowed by the candidate's D19/Floquet symmetry is
\[
(L,M,N)=(39,38,0),
\]
at radial coefficient order \(a+b=19\). The pressure harmonic has angular shape
\[
Y_{39,38}(\theta,\phi)\propto
\cos\theta\,\sin^{38}\theta\,e^{i38\phi}.
\]

A complete order-19 source audit cannot retain only poloidal-poloidal (P-P) pairs. The inversion-parity rule is different for mixed poloidal-toroidal (P-T) pairs, and toroidal-toroidal (T-T) pairs obey the P-P parity rule. Exact divergence-free model pairs give nonzero projections in **all three sectors**:

| Sector | Input modes \((a,\ell,m,n)\) | Exact angular source coefficient |
|---|---|---:|
| P-P | \((9,19,19,1)\), \((10,20,19,-1)\) | \(6403/210\) |
| T-T | \((9,19,19,1)\), \((10,20,19,-1)\) | \(-60040\) |
| P-T | P: \((9,19,19,1)\); T: \((10,21,19,-1)\) | \(-20828i\) |

In each row the cross-source angular factor is exactly
\[
\cos\theta\,\sin^{38}\theta\,e^{i38\phi},
\]
and the radial factor is \(r^{-42}\). The coefficients depend on the chosen unnormalized harmonics; their nonvanishing does not.

**Consequence:** neither toroidal nor mixed sectors may be discarded from the actual order-19 pressure projection on symmetry grounds alone. This resolves the vector-type parity caveat in DSS_D19_COMPLETE_ORDER19_PRESSURE_SOURCE_SELECTION_20261205.md, but it does not show that the candidate profile has nonzero coefficients in any of these model modes.

## 2. Vector-harmonic conventions

Let \(Y_{\ell m}\) be a scalar spherical harmonic and let \(\nabla_S\) denote the unit-sphere gradient. At radial order \(a\), put
\[
\lambda_a=1+2a.
\]
Use the divergence-free poloidal and toroidal modes
\[
P_{\ell m}^{(a)}
=r^{-\lambda_a}\left(
Y_{\ell m}\,\widehat r+
\frac{2-\lambda_a}{\ell(\ell+1)}\nabla_S Y_{\ell m}
\right),
\]
\[
T_{\ell m}^{(a)}
=r^{-\lambda_a}\widehat r\times\nabla_S Y_{\ell m}.
\]
For \(\ell>0\), both are divergence-free. The P coefficient is chosen so that
\[
(2-\lambda_a)Y_{\ell m}
+\frac{2-\lambda_a}{\ell(\ell+1)}\Delta_S Y_{\ell m}=0.
\]
The T mode is divergence-free because the surface divergence of
\(\widehat r\times\nabla_S Y_{\ell m}\) vanishes.

For the exact arithmetic checker, use unnormalized associated-Legendre harmonics
\[
Y_{\ell m}\propto
(1-\cos^2\theta)^{m/2}
\frac{d^m P_\ell}{d(\cos\theta)^m}
e^{im\phi},\qquad m\ge0,
\]
and \(Y_{\ell,-m}=\overline{Y_{\ell m}}\). Only nonzero normalization factors have been suppressed.

## 3. D19/Floquet selection rules apply to P and T alike

The spatial \(C_{19}\) symmetry and half-period screw relation give, for either vector-harmonic type,
\[
m_i=19j_i,\qquad n_i\equiv j_i\pmod2.
\]
For a quadratic contribution to \((M,N)=(38,0)\),
\[
j_1+j_2=2,\qquad n_1+n_2=0.
\]
The examples below use the lowest azimuthal pair \(j_1=j_2=1\), with \(n_1=1\), \(n_2=-1\). The P/T distinction does not change these rotational or Floquet index rules: the half-turn is a proper rotation, and both vector-harmonic families transform covariantly under it.

The scalar pressure projection also requires the SO(3) triangle condition
\[
|\ell_1-\ell_2|\le39\le\ell_1+\ell_2.
\]

## 4. The missing vector-type parity filter

Under spatial inversion,
\[
P_{\ell m}(-x)=(-1)^{\ell+1}P_{\ell m}(x),
\qquad
T_{\ell m}(-x)=(-1)^\ell T_{\ell m}(x).
\]
For the bilinear pressure source
\[
S_{12}=\partial_i(u_1)_j\,\partial_j(u_2)_i,
\]
the inversion parity is the product of the two velocity-mode parities. A scalar harmonic of degree \(L\) has parity \((-1)^L\). Thus a pair can project onto degree \(L\) only if the product parity equals \((-1)^L\).

For the target \(L=39\), this gives:

- **P-P:** \(\ell_1+\ell_2+39\) is even, so \(\ell_1+\ell_2\) is odd.
- **T-T:** \(\ell_1+\ell_2+39\) is even, so \(\ell_1+\ell_2\) is odd.
- **P-T or T-P:** \(\ell_1+\ell_2+39\) is odd, so \(\ell_1+\ell_2\) is even.

The P-T rule is the opposite of the P-P/T-T rule. Applying the P-P filter to a profile with swirl would discard permitted mixed terms.

These are necessary parity conditions only. Triangle, azimuthal, Floquet, radial-order, and actual differential-coupling conditions must also be imposed.

## 5. Exact nonzero model couplings

Write \(c=\cos\theta\), \(s=\sin\theta\), and factor out the common radial and azimuthal dependence. The gradient matrices are formed in the spherical orthonormal frame, with each matrix factored by \(r^{-\lambda_a-1}e^{im\phi}\). The cross source is
\[
S_{12}^{\rm cross}
=\operatorname{tr}(G_1G_2+G_2G_1)
=2\operatorname{tr}(G_1G_2).
\]

### 5.1 P-P

Take \(P_{19,19}^{(9)}\) and \(P_{20,19}^{(10)}\), with the logarithmic frequencies \(1\) and \(-1\). Their unnormalized angular shapes are \(s^{19}e^{i19\phi}\) and \(cs^{19}e^{i19\phi}\). Exact differentiation gives
\[
S_{PP}^{\rm cross}
=\frac{6403}{210}\,r^{-42}cs^{38}e^{i38\phi}.
\]
The polar projection onto \(cs^{38}e^{i38\phi}\), omitting the common azimuthal factor \(2\pi\), is
\[
J_{PP}=
\frac{60474625179628676606590976}
{550302524703764553262917375}\ne0.
\]

### 5.2 T-T

Take \(T_{19,19}^{(9)}\) and \(T_{20,19}^{(10)}\), with the same mode indices. Exact differentiation gives
\[
S_{TT}^{\rm cross}
=-60040\,r^{-42}cs^{38}e^{i38\phi},
\]
and
\[
J_{TT}=
-\frac{2871198821584744289927168}
{13268294748734528107605}\ne0.
\]

### 5.3 P-T

Take \(P_{19,19}^{(9)}\) and \(T_{21,19}^{(10)}\). The second associated-Legendre angular factor is proportional to
\[
(1-41c^2)s^{19}e^{i19\phi}.
\]
This degree-21, order-19 harmonic satisfies the triangle condition with \(L=39\), and the mixed parity condition is satisfied because \(19+21+39=79\) is odd. Exact differentiation gives
\[
S_{PT}^{\rm cross}
=-20828i\,r^{-42}cs^{38}e^{i38\phi},
\]
with polar projection
\[
J_{PT}=
-i\frac{9595848693191119074230272}
{127828693310978990304975}\ne0.
\]

The imaginary coefficient is not a reality defect. The \(m=-38\) conjugate partner has the opposite imaginary coefficient; together the pair gives a real sine-type pressure harmonic.

## 6. Half-turn compatibility

In the stated harmonic phase convention, the half-turn \(H=R_x(\pi)\) acts by
\[
H Y_{\ell m}=(-1)^{\ell+m}Y_{\ell,-m}.
\]
The target \((39,38)\) has character \(-1\). For the three examples, the input half-turn phase products are respectively \(-1,-1,+1\). The P-P and T-T projections are real, while the P-T projection is purely imaginary. In every case the negative-\(m\) partner, including the input phase factors, has exactly the target character:
\[
h_1h_2\,\overline{J_{+38}}=h_{\rm out}J_{+38},
\qquad h_{\rm out}=-1.
\]
Thus all three nonzero model projections are compatible with the candidate's half-turn symmetry and land in its reflection-fixed sine-type output line.

## 7. Radial resonance

For \(a+b=19\),
\[
\lambda_a+\lambda_b+2
=(1+2a)+(1+2b)+2=42,
\]
so all three model sources have radial factor \(r^{-42}\). The degree-39 decaying harmonic pressure power is \(r^{-40}\), since
\[
(-40)(-39)-39\cdot40=0.
\]
Consequently this source channel is precisely the radial resonance that requires a logarithmic pressure correction in the formal coefficient hierarchy, with its sign fixed by the chosen Poisson convention. This is a coefficient-level statement only.

## 8. Reproducibility

Run from the repository root:

    python3 -B -W error research/check_dss_d19_vector_type_pressure_couplings.py

The checker uses only the Python standard library, fractions.Fraction, and exact Gaussian-rational arithmetic. It:

- generates the required associated-Legendre shapes from the Legendre recurrence;
- constructs the spherical-frame gradient matrices for P and T modes;
- verifies each input mode is divergence-free;
- checks D19/Floquet indices, the triangle rule, inversion parity, and half-turn compatibility;
- verifies exact nonzero P-P, T-T, and P-T projections;
- checks parity-forbidden P-P and P-T examples have zero target projection;
- verifies the \(r^{-42}\) source and \(r^{-40}\) resonant pressure exponents.

No floating-point arithmetic is used.

## 9. What remains open

This result does **not** evaluate the Alpöge–Buckmaster profile's coefficients. The displayed mode pairs are exact divergence-free model fields satisfying the symmetry/index constraints; they have not been shown to occur in the actual profile or its certificate.

The complete order-19 coefficient still requires:
1. the actual P and T profile coefficients for every contributing radial order;
2. enumeration of all allowed \((\ell_i,m_i,n_i)\) pairs and all P-P, T-T, and P-T sectors;
3. exact vector coupling constants for every surviving pair;
4. certified bounds for angular, temporal, radial, and vector-type tails;
5. an interval enclosure for the complete sum that either excludes zero or proves an exact cancellation.

Therefore this result only establishes that **all three vector sectors are algebraically capable of contributing**. It does not prove that the actual profile has a nonzero resonant source, that the announced profile exists, or that finite-time blow-up follows.

## 10. Relation to prior work

This note complements:

- DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md — D19 and Floquet restrictions and the first mean resonance;
- DSS_D19_COMPLETE_ORDER19_PRESSURE_SOURCE_SELECTION_20261205.md — complete index conditions and the outstanding profile-coefficient sum;
- DSS_D19_FIRST_ALLOWED_VECTOR_PRESSURE_COUPLING_20261205.md — the first P-P model coupling;
- DSS_PRESSURE_L3_TOROIDAL_PARITY_20261205.md — general P/T inversion-parity rules at the earlier \(L=3\) resonance.

The present calculation extends the P/T parity analysis to the actual D19, L=39 channel and supplies exact nonzero T-T and P-T model couplings.
