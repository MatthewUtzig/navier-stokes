# Finite-radius enclosure for the DSS critical-tail coefficient

**Status:** rigorous corollary of the finite-part energy identity; not a profile-existence theorem and not a numerical certificate for any particular profile.

## 1. Purpose

The DSS critical-tail argument uses the coefficient
\[
L=\lim_{R\to\infty}\frac{E(R)}{R},
\qquad
E(R)=\int_0^P\int_{B_R}|W(s,y)|^2\,dy\,ds.
\]
The logarithmic critical-\(L^3\) lower bound then uses
\[
K=\frac{L^{3/2}}{4\sqrt{2\pi P}}.
\]

A direct fit of \(E(R)/R\) at large radii is not a rigorous way to certify \(L\). This note derives a two-sided finite-radius enclosure from the already established finite-part identity and the tail estimate for the gradient. It replaces asymptotic extrapolation by interval bounds for two volume integrals at one certified radius.

## 2. Existing finite-part estimates

Use the notation
\[
G(R)=\int_0^P\int_{B_R}|\nabla W|^2\,dy\,ds,
\qquad
G_\infty=\lim_{R\to\infty}G(R).
\]

Under the hypotheses and tail bounds in [the quantitative spherical-trace tail law](QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md), for \(R\ge 1\),
\[
0\le G_\infty-G(R)\le \frac{C_G}{R},
\qquad
C_G=4\pi P C_\nabla^2,
\]
and
\[
\left|E(R)-LR-4\nu G_\infty\right|
\le \frac{C_{\rm FP}}{R},
\qquad
C_{\rm FP}=2\nu C_G+\frac{C_R}{2}.
\]

One admissible boundary-flux constant from that estimate is
\[
C_R=
8\pi P C_W^3
+16\pi P C_W C_{q,*}
+16\pi\nu P C_W C_\nabla,
\qquad
C_{q,*}=C_W^2+\frac{41}{2}C_WC_\nabla.
\]
Here the profile and pressure tail constants are uniform over one DSS period. Any sharper certified upper bound for \(C_G\) or \(C_R\) may be substituted.

## 3. Finite-radius theorem

**Theorem.** For every \(R\ge1\),
\[
\boxed{
L_-(R):=
\max\left\{0,
\frac{E(R)-4\nu G(R)-(4\nu C_G+C_{\rm FP})/R}{R}
\right\}
\le L
}
\]
and
\[
\boxed{
L\le
L_+(R):=
\frac{E(R)-4\nu G(R)+C_{\rm FP}/R}{R}.
}
\]

**Proof.** Write
\[
E(R)-LR-4\nu G_\infty=\varepsilon_R,
\qquad
|\varepsilon_R|\le C_{\rm FP}/R.
\]
Rearranging gives
\[
LR=E(R)-4\nu G_\infty-\varepsilon_R.
\]
For the lower bound, use \(-\varepsilon_R\ge-C_{\rm FP}/R\) and \(G_\infty\le G(R)+C_G/R\):
\[
LR\ge E(R)-4\nu G(R)
-\frac{4\nu C_G+C_{\rm FP}}{R}.
\]
Also \(L\ge0\), since it is the limit of the nonnegative quantities \(E(R)/R\). Divide by \(R\) and take the maximum with zero.

For the upper bound, use \(-\varepsilon_R\le C_{\rm FP}/R\) and \(G_\infty\ge G(R)\):
\[
LR\le E(R)-4\nu G(R)+C_{\rm FP}/R.
\]
Divide by \(R\). \(\square\)

## 4. Certified interval-input form

Suppose a separate rigorous quadrature/certificate supplies enclosures, valid for the same radius \(R\in[R_-,R_+]\),
\[
E_-\le E(R)\le E_+,
\qquad
G_-\le G(R)\le G_+,
\]
together with
\[
0<\nu_-\le\nu\le\nu_+,
\quad
1\le R_-\le R\le R_+,
\quad
C_G\le C_G^+,
\quad
C_R\le C_R^+.
\]
Set
\[
C_{\rm FP}^+=2\nu_+ C_G^+ +\frac{C_R^+}{2}.
\]
Then a fully rational lower and upper enclosure is
\[
\boxed{
L_-^{\rm cert}
=
\max\left\{0,
\frac{E_- -4\nu_+\left(G_+ + C_G^+/R_-\right) - C_{\rm FP}^+/R_-}{R_+}
\right\}
\]
and
\[
\boxed{
L_+^{\rm cert}
=
\frac{
E_+ -4\nu_-G_- + C_{\rm FP}^+/R_-
}{R_-}.
}
\]
Thus \(L_-^{\rm cert}\le L\le L_+^{\rm cert}\). If the lower endpoint is positive, the tail coefficient has been certified strictly positive from finite-radius data.

The enclosures for \(E\), \(G\), and the tail constants must themselves be rigorous. This arithmetic reduction does not certify a numerical quadrature or a profile approximation. A synthetic input exercising the CLI is provided in `examples/finite_radius_critical_tail_coefficient.example.json`.

## 5. Propagation to the critical-\(L^3\) and phase-measure constants

Let \(P\le P_+\) and \(C_W\le C_W^+\). From a positive rational lower bound \(L_-^{\rm cert}\), obtain
\[
K=\frac{L^{3/2}}{4\sqrt{2\pi P}}
\ge
\frac{(L_-^{\rm cert})^{3/2}}
{4\sqrt{(44/7)P_+}},
\]
where \(\pi<22/7\). Implement the square roots with outward rational bounds: a lower rational enclosure for \(\sqrt{L_-^{\rm cert}}\) and an upper rational enclosure for \(\sqrt{(44/7)P_+}\).

The phase-set estimate in [the DSS critical-\(L^3\) logarithmic lower bound](DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md) gives
\[
\delta_0\ge \frac{3K}{16\pi C_W^3}
\ge \frac{21K_-}{352(C_W^+)^3}.
\]
Consequently, a certified finite-radius lower bound for \(L\) propagates directly to a certified positive lower bound for the measure of similarity phases carrying the logarithmic annular \(L^3\) mass. This is the input needed by the phase-set-to-physical-solution transfer.

## 6. Exact rational example (algebra check only)

Take
\[
R=2,\quad \nu=1,\quad C_G=\frac1{10},
\quad C_R=\frac15,\quad
G(R)=\frac34,\quad G_\infty=\frac45,
\quad L=2,\quad E(R)=\frac{36}{5}.
\]
Then \(C_{\rm FP}=3/10\), the corrected finite-part residual is zero, and
\[
L_-(2)=\frac{77}{40}=1.925,
\qquad
L_+(2)=\frac{87}{40}=2.175.
\]
Thus \(77/40\le2\le87/40\). These values are a synthetic algebra test, not data from a Navier–Stokes profile.

## 7. What this does and does not establish

**Established here:** a finite-radius, two-sided enclosure for the tail coefficient, and exact propagation rules for \(K\) and the phase-measure lower bound.

**Not established here:** a new DSS profile, numerical validity of any profile certificate, stability of a profile, or finite-time blow-up. The result is a proof-verification improvement: it identifies exactly which finite-radius integral enclosures and tail constants are sufficient to certify the coefficient used by the existing conditional blow-up chain.
