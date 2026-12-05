# Exact shifted joint strain–vorticity envelope

**Date:** 2026-12-05  
**Status:** sharp pointwise matrix inequality and conditional profile constraint.  
**Scope:** retains the positive similarity-drift shift \(1/4\) that is discarded in the unshifted Sobolev closure. This is not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Setup

Let \(G=\nabla W\) be a real trace-free \(3\times3\) matrix and decompose
\[
G=S+K,\qquad S=\tfrac12(G+G^{\mathsf T}),\qquad
K=\tfrac12(G-G^{\mathsf T}).
\]
Then \(S\) is symmetric trace-free, \(K\) is skew, and
\[
g^2:=|G|_F^2=|S|_F^2+|K|_F^2,\qquad
|\omega|^2=2|K|_F^2,
\]
where \(\omega=\nabla\times W\). Put \(\lambda=\lambda_{\max}(S)\) and let \(\alpha\ge0\), \(m>0\).

The trace-free spectral inequality
\[
\lambda_+\le \sqrt{\tfrac23}\,|S|_F
\]
is sharp for eigenvalues proportional to \((2,-1,-1)\). For fixed \(g>0\), set
\[
t=\frac{|S|_F^2}{g^2}\in[0,1],\qquad
z=\sqrt t,\qquad a=\sqrt{\tfrac23}\,g.
\]
It follows that
\[
(\lambda-\alpha)_+^m|\omega|^2
\le 2g^2(az-\alpha)_+^m(1-z^2).
\]

## 2. Exact optimization at fixed gradient magnitude

If \(a\le\alpha\), the right-hand side vanishes for every \(z\in[0,1]\). If \(a>\alpha\), maximize
\[
f(z)=(az-\alpha)^m(1-z^2),\qquad \alpha/a\le z\le1.
\]
At an interior maximizer,
\[
ma(1-z^2)=2z(az-\alpha),
\]
or
\[
(m+2)az^2-2\alpha z-ma=0.
\]
The unique root in \((\alpha/a,1)\) is
\[
z_* = \frac{\alpha+D}{(m+2)a},\qquad
D=\sqrt{\alpha^2+m(m+2)a^2}.
\]
At this root,
\[
az_*-\alpha=\frac{D-(m+1)\alpha}{m+2},
\]
and
\[
1-z_*^2=
\frac{2[D-(m+1)\alpha]}{(m+2)(D-\alpha)}.
\]
Substitution gives the exact envelope
\[
\boxed{
\mathcal E_{m,\alpha}(g)=
\begin{cases}
0,&\sqrt{\tfrac23}g\le\alpha,\\[2mm]
\displaystyle
\frac{4g^2}{(m+2)^{m+1}}
\frac{[D-(m+1)\alpha]^{m+1}}{D-\alpha},
&\sqrt{\tfrac23}g>\alpha,
\end{cases}
}
\]
where \(D=\sqrt{\alpha^2+\tfrac23m(m+2)g^2}\). Thus
\[
\boxed{
(\lambda_{\max}(S)-\alpha)_+^m|\omega|^2
\le \mathcal E_{m,\alpha}(|G|_F).
}
\]

This is sharp among all trace-free \(G\) with fixed Frobenius norm \(g\): equality is attained by taking \(S\) with eigenvalues proportional to \((2,-1,-1)\), and choosing \(|K|_F^2/g^2=1-z_*^2\). The result is a pointwise matrix statement; it does not assert that a global Navier–Stokes profile attains equality.

When \(\alpha=0\), the formula reduces exactly to the unshifted sharp constant
\[
\mathcal E_{m,0}(g)=C_m g^{m+2},\qquad
C_m=\frac4{m+2}
\left(\frac{2m}{3(m+2)}\right)^{m/2}.
\]
For every finite \(g>\alpha\sqrt{3/2}\) and \(\alpha>0\), the shifted envelope is strictly smaller than \(C_mg^{m+2}\).

## 3. A simpler shifted corollary

Let \(c=\alpha\sqrt{3/2}\). Since \(\lambda\le a=\sqrt{2/3}g\), for \(a>\alpha\)
\[
(\lambda-\alpha)_+
\le \lambda_+\left(1-\frac{\alpha}{a}\right).
\]
Combining this with the unshifted sharp joint inequality yields the convenient, though generally non-sharp, bound
\[
\boxed{
(\lambda-\alpha)_+^m|\omega|^2
\le C_m g^2(g-c)_+^m.
}
\]
For the Navier–Stokes similarity drift \(\alpha=1/4\), the threshold is
\[
c=\frac{\sqrt6}{8}.
\]
## 4. Consequence for a similarity-periodic profile

Assume the smoothness, decay, and similarity-periodicity hypotheses that justify the averaged vorticity-enstrophy identity
\[
\overline{\int \omega\cdot S\omega}
=\nu A+\frac14B,
\qquad
A=\overline{\|\nabla\omega\|_2^2},\quad
B=\overline{\|\omega\|_2^2}>0.
\]
Rayleigh's inequality gives \(\omega\cdot S\omega\le\lambda|\omega|^2\). Therefore
\[
\overline{\int (\lambda-\tfrac14)_+|\omega|^2}
\ge\nu A.
\]
For \(m\ge1\), Jensen with the probability measure
\[
d\mu=B^{-1}|\omega|^2\,dy\,d\bar s
\]
(where \(d\bar s\) denotes normalized period measure) gives
\[
\frac{(\nu A)^m}{B^{m-1}}
\le
\overline{\int (\lambda-\tfrac14)_+^m|\omega|^2}.
\]
The exact pointwise envelope consequently yields the certificate-ready necessary constraint
\[
\boxed{
\frac{(\nu A)^m}{B^{m-1}}
\le
\overline{\int
\mathcal E_{m,1/4}(|\nabla W|_F)\,dy}.
}
\]
The simpler corollary gives
\[
\frac{(\nu A)^m}{B^{m-1}}
\le C_m\overline{\int
|\nabla W|_F^2
\left(|\nabla W|_F-\frac{\sqrt6}{8}\right)_+^m\,dy}.
\]
This retains a strict finite-gradient correction that is lost in the older bound \(C_m\overline{\|\nabla W\|_{m+2}^{m+2}}\).

## 5. Explicit quadratic case

For \(m=2\), let \(r=\sqrt{1+\tfrac{256}{3}g^2}\). Then
\[
\mathcal E_{2,1/4}(g)=
\begin{cases}
0,&g\le\sqrt6/8,\\[1mm]
\displaystyle
\frac{g^2}{256}\frac{(r-3)^3}{r-1},
&g>\sqrt6/8.
\end{cases}
\]
The unshifted estimate is \(g^4/3\). The ratio of the exact shifted envelope to this estimate tends to zero at the threshold and to one as \(g\to\infty\). This makes the correction most useful when a validated profile has moderate similarity-gradient magnitude.
## 6. General-moment certified-cap corollary

Define
\[
h_m(\delta)=\max_{0\le z\le1}(z-\delta)_+^m(1-z^2).
\]
The fixed-gradient optimization above gives
\[
\mathcal E_{m,\alpha}(g)=2g^2a^m h_m(\alpha/a),
\qquad a=\sqrt{2/3}\,g,
\]
while \(C_mg^{m+2}=2g^2a^m h_m(0)\). For \(\delta_1\ge\delta_2\), every pointwise term in \(h_m(\delta_1)\) is no larger than its counterpart in \(h_m(\delta_2)\); hence \(h_m\) is nonincreasing. Since \(\alpha/a=c/g\), the ratio
\[
R_{m,\alpha}(g)=\frac{\mathcal E_{m,\alpha}(g)}{C_mg^{m+2}}
\]
is nondecreasing in \(g>0\).

Suppose a validated certificate supplies the global, full-period cap
\[
|\nabla W(s,y)|_F\le G_*
\quad\text{for almost every }(s,y).
\]
Then, with \(R_{m,\alpha}(G_*)=0\) when \(G_*\le c\),
\[
\boxed{
\mathcal E_{m,\alpha}(|\nabla W|)
\le R_{m,\alpha}(G_*)C_m|\nabla W|_F^{m+2}.
}
\]
For finite \(G_*>c\), \(0<R_{m,\alpha}(G_*)<1\). If \(G_*\le c\), the shifted excess vanishes everywhere, contradicting the strictly positive enstrophy lower bound for a nonzero profile.

The first-moment enstrophy identity also gives a quantitative necessary lower bound on any global cap:
\[
\nu A
\le \overline{\int(\lambda-\tfrac14)_+|\omega|^2}
\le \left(\sqrt{\tfrac23}G_*-\tfrac14\right)B.
\]
Hence every nonzero profile in this class must satisfy
\[
\boxed{
G_*\ge \sqrt{\tfrac32}\left(\frac14+\nu\frac AB\right)
>\frac{\sqrt6}{8}.
}
\]
This is a direct certificate sanity check: a proposed global cap below this threshold is impossible, independently of the higher-moment optimization.

Combining this cap factor with the Sobolev interpolation in JOINT_STRAIN_VORTICITY_SOBOLEV_CLOSURE.md gives, for \(2\le m\le4\),
\[
\boxed{
\frac{(\nu A)^m}{B^{m-1}}
\le R_{m,1/4}(G_*)C_m C_S^{3m/2}
X_*^{(4-m)/2}Y_*^{3m/2}.
}
\]
The quadratic case recovers and identifies the cap factor in GRADIENT_CAP_SOBOLEV_CLOSURE.md; the present argument extends it to every \(m\in[2,4]\), including the quartic endpoint. The cap must be certified globally in space and uniformly over the entire similarity period. A finite-grid maximum is not sufficient.

## 7. Limits and next obligations

- The profile inequality is conditional on the stated averaged enstrophy identity, smoothness, decay, and all integrations by parts.
- The exact envelope is a pointwise matrix inequality. Integrating it over a numerical profile still requires validated spatial tails, similarity-time quadrature, and outward-rounded error bounds.
- The result does not provide a profile, bound the profile's gradient distribution, verify the Alpöge–Buckmaster certificate, or establish an unforced singular solution.
- The whole-space formulation is written for the Frobenius norm and the usual curl convention. Periodic use must retain the mean-mode and low-frequency checks already recorded in the pressure/Hodge audit.
- The exact envelope is stronger than the old \(L^{m+2}\) bound when the profile-gradient distribution is available; it does not automatically improve a norm-only Sobolev estimate without additional information on that distribution.

## 8. Reproduction

Run the Python checker named research/check_joint_shifted_strain_vorticity_envelope.py.

The companion regression uses 80-digit Decimal arithmetic to compare the closed-form envelope with its one-variable maximization, checks the optimizer and threshold, verifies the alpha=0 limit, and tests monotonicity of the certified-cap ratio for the general-moment corollary. The analytic derivation above is the proof; the numerical regression is not a substitute for it.
