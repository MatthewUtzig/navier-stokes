# DSS phase-tail transfer yields a family of physical Lp blowup lower bounds

**Date:** 2026-12-06

**Status:** conditional quantitative corollary of (i) a positive-measure phase with logarithmic profile L3 mass and (ii) exponential self-similar H1 convergence. It does not establish existence of the exact profile or verify its numerical certificate.

## 1. Hypotheses

Let \(W(s,y)\) be a backward discretely self-similar profile with logarithmic period \(P>0\), and let
\[
A_n=\{y:R_*<|y|<R_*e^n\}.
\]
Assume period translation preserves the radial annular mass:
\[
\int_{A_n}|W(s_*+kP,y)|^3\,dy
=\int_{A_n}|W(s_*,y)|^3\,dy
\quad(k\in\mathbb Z).
\]
This holds for an ordinary \(P\)-periodic profile and for an orthogonally twisted period \(W(s+P,y)=QW(s,Q^{-1}y)\), since \(A_n\) is rotation-invariant.
Assume there are \(a>0\), a phase \(s_*\), and an unbounded sequence \(n_j\to\infty\) such that
\[
\int_{A_{n_j}}|W(s_*,y)|^3\,dy\ge a n_j.
\]
Assume the physical solution is represented in similarity variables by
\[
U(s,y)=\sqrt{T-t}\,u(t,x_0+\sqrt{T-t}\,y),
\qquad
s=\log\frac{T}{T-t},
\]
and the stability estimate
\[
\|\nabla_y(U(s)-W(s))\|_2\le C_{\rm stab}e^{-\kappa s},
\qquad 0<\kappa<\frac14.
\]
Assume \(U(s)-W(s)\in\dot H^1(\mathbb R^3)\) with its standard \(L^6\) representative, so the homogeneous Sobolev inequality applies. Thus
\[
\|U(s)-W(s)\|_6\le C_{\rm Sob}C_{\rm stab}e^{-\kappa s}.
\]
Since \(|A_n|\le (4\pi/3)R_*^3e^{3n}\), Hölder gives
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s}.
\]

Fix \(0<\varepsilon<a^{1/3}\) and choose \(C_0\) so that
\[
C_{\rm ann}e^{-\kappa C_0}\le\varepsilon.
\]
Set
\[
s_n^0=\frac{n}{2\kappa}-\frac{\log n}{3\kappa}+C_0.
\]
For each sufficiently large \(n_j\), choose a period translate
\[
s_j=s_*+k_jP\in[s_{n_j}^0,s_{n_j}^0+P).
\]
By the stated period-mass invariance, the profile has the same annular L3 mass at these phases, while
\[
C_{\rm ann}e^{n_j/2-\kappa s_j}
\le C_{\rm ann}e^{-\kappa C_0}n_j^{1/3}
\le\varepsilon n_j^{1/3}.
\]
Minkowski therefore yields
\[
\|U(s_j)\|_{L^3(A_{n_j})}
\ge (a^{1/3}-\varepsilon)n_j^{1/3}.
\]
Write \(d_0=a^{1/3}-\varepsilon>0\).

## 2. Transfer to shrinking physical balls

Let \(\tau_j=T-t_j=Te^{-s_j}\). The similarity map sends \(A_{n_j}\) to a physical annulus contained in \(B_{\rho_j}(x_0)\), where
\[
\rho_j=R_*\sqrt{T}\,e^{n_j-s_j/2}.
\]
Because \(s_j\ge s_{n_j}^0\),
\[
\rho_j
\le R_*\sqrt{T}\,e^{-C_0/2}
n_j^{1/(6\kappa)}e^{-\alpha n_j},
\qquad
\alpha=\frac{1}{4\kappa}-1>0.
\]
The \(L^3\) scaling is invariant, so
\[
\|u(t_j)\|_{L^3(B_{\rho_j}(x_0))}
\ge d_0 n_j^{1/3}.
\]
The selected radii satisfy \(\rho_j\to0\), and \(t_j\uparrow T\) after taking a strictly increasing subsequence of the period indices.

## 3. A whole family of \(L^p\) lower bounds

Fix \(3\le p\le\infty\) and set
\[
d_p=1-\frac3p,
\]
with \(3/\infty=0\). On a finite-measure ball, Hölder gives
\[
\|u(t_j)\|_{L^p(B_{\rho_j})}
\ge |B_{\rho_j}|^{1/p-1/3}
\|u(t_j)\|_{L^3(B_{\rho_j})}.
\]
Consequently,
\[
\|u(t_j)\|_{L^p(B_{\rho_j})}
\ge c_p n_j^{1/3}\rho_j^{-d_p}
\ge c'_p n_j^{1/3-d_p/(6\kappa)}\,e^{d_p\alpha n_j}.
\]

The phase selection gives
\[
s_j=\frac{n_j}{2\kappa}
-\frac{\log n_j}{3\kappa}+C_0+\delta_j,
\qquad 0\le\delta_j<P.
\]
Set
\[
\beta=\frac12-2\kappa=2\kappa\alpha>0.
\]
Rearranging the phase relation,
\[
\alpha n_j
=\beta s_j+
\left(\frac{1}{6\kappa}-\frac23\right)\log n_j
-\beta(C_0+\delta_j).
\]
The total power of \(n_j\) is therefore
\[
\frac13-\frac{d_p}{6\kappa}
+d_p\left(\frac{1}{6\kappa}-\frac23\right)
=\frac{2}{p}-\frac13.
\]
Since \(n_j/s_j\to2\kappa\), the powers of \(n_j\) and \(s_j\) are comparable. Absorbing fixed factors into \(C_p>0\), and using \(e^{s_j}=T/(T-t_j)\), gives the main conclusion:
\[
\boxed{
\|u(t_j)\|_{L^p(\mathbb R^3)}
\ge C_p
\left(\frac{T}{T-t_j}\right)^{(1-3/p)(1/2-2\kappa)}
\left[\log\frac{T}{T-t_j}\right]^{2/p-1/3}
}
\]
for every fixed \(3\le p\le\infty\), along the same sequence \(t_j\uparrow T\). The constants depend on \(p\) and the fixed profile, stability and phase-tail data.

## 4. Important special cases

- \(p=3\):
  \[
  \|u(t_j)\|_3\ge C_3[\log(T/(T-t_j))]^{1/3}.
  \]
  Thus the critical \(L^3\) norm cannot remain uniformly bounded.

- \(p=6\):
  \[
  \|u(t_j)\|_6\ge C_6(T/(T-t_j))^{1/4-\kappa}.
  \]
  This is consistent with the Sobolev upper bound supplied by the paper's claimed \(\|\nabla u(t)\|_2\) rate.

- \(p=\infty\):
  \[
  \|u(t_j)\|_\infty
  \ge C_\infty
  \frac{(T/(T-t_j))^{1/2-2\kappa}}
  {[\log(T/(T-t_j))]^{1/3}}.
  \]
  This is a sub-Type-I power lower bound along a sequence. The exponent is positive for the stability range \(0<\kappa<1/4\).

For every fixed \(p>3\), the result also implies
\[
\limsup_{t\uparrow T}
\frac{\log\|u(t)\|_{L^p}}
{\log(T/(T-t))}
\ge (1-3/p)(1/2-2\kappa).
\]

## 5. Scope and proof obligations

This is a conditional consequence of the phase-tail lower bound and the stated exponential \(\dot H^1\) stability estimate. It does not independently establish either hypothesis. The profile certificate and the profile-to-solution theorem remain separate proof obligations.

The conclusion is a sequence-wise lower bound, not a pointwise-in-time asymptotic for every \(t\) near \(T\). It does show that, if the candidate profile and stability theorem hold, every \(L^p\) norm with \(3\le p\le\infty\) becomes unbounded along a common sequence.

**Classification:** conditional quantitative blowup-rate corollary; not an unconditional Navier–Stokes blowup proof.

## 6. Reproducibility

Run the companion standard-library checker:

    python3 -B check_dss_phase_tail_lp_blowup_rates_20261206.py

The checker verifies the exact rational exponent identities and the \(p=3,6,\infty\) specializations. The analytic proof above supplies the Hölder, similarity-scaling and sequence-selection arguments.
