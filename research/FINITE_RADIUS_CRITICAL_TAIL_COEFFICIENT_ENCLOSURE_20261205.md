# Finite-radius enclosure for the DSS critical-tail coefficient

**Status:** corrected-sign rigorous corollary of the finite-part identity; not a profile-existence theorem and not a numerical certificate for any particular profile.

## 1. Purpose

The DSS critical-tail argument uses
\[
L=\lim_{R\to\infty}\frac{E(R)}R,
\qquad
E(R)=\int_0^P\int_{B_R}|W(s,y)|^2\,dy\,ds.
\]
A direct fit of \(E(R)/R\) at large radii is not a rigorous way to certify \(L\). This note derives a two-sided finite-radius enclosure from the corrected finite-part identity and the tail estimate for the gradient.

## 2. Corrected finite-part estimates

Write
\[
G(R)=\int_0^P\int_{B_R}|\nabla W|^2\,dy\,ds,
\qquad
G_\infty=\lim_{R\to\infty}G(R).
\]
For \(R\ge1\),
\[
0\le G_\infty-G(R)\le \frac{C_G}{R},
\qquad
C_G=4\pi P C_\nabla^2,
\]
and
\[
\left|E(R)-LR-4\nu G_\infty\right|
\le \frac{C_{\rm FP}}R,
\qquad
C_{\rm FP}=2\nu C_G+\frac{C_R}{2}.
\]
One admissible boundary-flux constant is
\[
C_R=
8\pi P C_W^3
+16\pi P C_W C_{q,*}
+16\pi\nu P C_W C_\nabla,
\qquad
C_{q,*}=C_W^2+\frac{41}{2}C_W C_\nabla.
\]
The pressure-value constant follows from the C1 velocity-tail estimate.

## 3. Finite-radius theorem

**Theorem.** For every \(R\ge1\),
\[
\boxed{
L_-(R):=
\max\left\{0,
\frac{E(R)-4\nu\left(G(R)+C_G/R\right)-C_{\rm FP}/R}{R}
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
Thus
\[
LR=E(R)-4\nu G_\infty-\varepsilon_R.
\]
For the lower bound, use
\[
G_\infty\le G(R)+C_G/R,
\qquad
-\varepsilon_R\ge-C_{\rm FP}/R.
\]
For the upper bound, use \(G_\infty\ge G(R)\) and
\(-\varepsilon_R\le C_{\rm FP}/R\). Finally \(L\ge0\). \(\square\)

## 4. Certified interval-input form

Suppose rigorous enclosures at one common radius \(R\in[R_-,R_+]\) give
\[
E_-\le E(R)\le E_+,\qquad
G_-\le G(R)\le G_+,
\]
with
\[
0<\nu_-\le\nu\le\nu_+,\quad
1\le R_-\le R_+,\quad
C_G\le C_G^+,\quad C_R\le C_R^+.
\]
Set
\[
C_{\rm FP}^+=2\nu_+C_G^++\frac{C_R^+}{2}.
\]
Then
\[
\boxed{
L_-^{\rm cert}
=\max\left\{0,
\frac{
E_- -4\nu_+\left(G_+ + C_G^+/R_-\right)
-C_{\rm FP}^+/R_-
}{R_+}
\right\}
}
\]
and
\[
\boxed{
L_+^{\rm cert}
=
\frac{E_+-4\nu_-G_-+C_{\rm FP}^+/R_-}{R_-}.
}
\]
Thus \(L_-^{\rm cert}\le L\le L_+^{\rm cert}\). A positive lower endpoint certifies strict positivity from the finite-radius input. The input enclosures themselves must be rigorous.

The checker derives the tail constants from
\[
C_{q,*}^+= (C_W^+)^2+\frac{41}{2}C_W^+C_\nabla^+,
\]
\[
C_G^+=4\frac{22}{7}P_+(C_\nabla^+)^2,
\]
\[
C_R^+=8\frac{22}{7}P_+(C_W^+)^3
+16\frac{22}{7}P_+C_W^+C_{q,*}^+
+16\frac{22}{7}\nu_+P_+C_W^+C_\nabla^+.
\]
It uses \(\pi<22/7\) and outward rational square-root bounds. No manually supplied pressure constant is trusted.

## 5. Propagation to critical-\(L^3\) and phase-measure constants

Let \(P\le P_+\), \(C_W\le C_W^+\), and suppose \(L_-^{\rm cert}>0\). Then
\[
K=\frac{L^{3/2}}{4\sqrt{2\pi P}}
\ge
\frac{L_-^{\rm cert}\sqrt{L_-^{\rm cert}}}
{4\sqrt{(44/7)P_+}},
\]
where \(\pi<22/7\). The checker evaluates the lower square root and upper denominator square root with exact outward rational bounds.

The phase-set estimate gives
\[
\delta_0\ge \frac{3K}{16\pi(C_W^+)^3}
\ge \frac{21K_-}{352(C_W^+)^3}.
\]
This propagates a certified positive finite-radius trace to a positive phase-measure lower bound. It does not establish the profile-existence hypothesis needed to supply the finite-radius enclosures.

## 6. Synthetic exact-rational example

Take
\[
R=10000,\quad \nu=1,\quad P_+=1,\quad
C_W^+=10,\quad C_\nabla^+=\frac1{100},
\]
\[
E_-=E_+=24000,\qquad G_-=G_+=1000.
\]
The derived constants are
\[
C_{q,*}^+=\frac{2041}{20},\quad
C_G^+=\frac{22}{17500},\quad
C_R^+=\frac{2676256}{35},\quad
C_{\rm FP}^+=\frac{167266011}{4375}.
\]
The exact interval is
\[
2-\frac{167266033}{437500000000}
\le L\le
2+\frac{167266011}{437500000000},
\]
which contains the synthetic value \(L=2\). The checker also verifies that the propagated phase-measure lower bound is below one. This is an algebra regression only, not data from a Navier–Stokes profile.

## 7. Scope

Established here: a corrected-sign finite-radius enclosure and exact propagation rules for the conditional annular \(L^3\) and phase-set bounds.

Not established here: a nonzero profile, a numerical certificate for a profile, strict positivity of \(L\) from the PDE hypotheses alone, or finite-time blow-up.
