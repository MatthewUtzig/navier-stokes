# Log-periodic DSS tails give a stationary fixed-physical-cutoff limit

**Date:** 2026-12-06
**Parent:** `MOVING_CUTOFF_DILATION_CANCELLATION.md`, `DSS_LOG_PERIODIC_LEADING_TAIL_AUDIT.md`
**Status:** conditional analytic lemma with an exact characteristic limit and a sharpened moving-cutoff correction estimate.
**Scope:** improves localization bookkeeping; it does not construct the Alpöge–Buckmaster profile or prove blow-up.

## 1. Hypotheses and profile transport bound

Let a smooth unforced profile solve
\[
\partial_s W+\frac12(W+y\cdot\nabla W)
-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\tag{1}
\]
Assume the following bounds hold uniformly in similarity time and angle for \(r=|y|\ge1\):
\[
|W(s,y)|\le C_0r^{-1},\quad
|\nabla W(s,y)|\le C_1r^{-2},\quad
|\Delta W(s,y)|\le C_2r^{-3},\quad
|\nabla q(s,y)|\le C_qr^{-3}.
\tag{2}
\]
The pressure is in the canonical decaying gauge; the gradient bound, not a pressure value, is what enters below.

Define the similarity transport operator
\[
\mathcal L=\partial_s+\frac12(I+y\cdot\nabla).
\]
Equation (1) and (2) imply the explicit estimate
\[
|\mathcal LW|
\le C_Lr^{-3},\qquad
C_L=\nu C_2+C_0C_1+C_q.
\tag{3}
\]
This estimate is the only PDE input needed for the characteristic-tail argument.

## 2. Characteristic construction of the log-periodic leading tail

Write \(r=e^\rho\), \(\omega=y/r\), and
\[
Z(s,\rho,\omega)=e^\rho W(s,e^\rho\omega).
\]
A direct differentiation gives the exact identity
\[
\left(\partial_s+\frac12\partial_\rho\right)Z
=e^\rho\mathcal LW.
\tag{4}
\]
Along a characteristic \(\rho(s')=\rho+(s'-s)/2\), (3) yields
\[
\left|\frac{d}{ds'}Z(s',\rho(s'),\omega)\right|
\le C_Le^{-2\rho}e^{-(s'-s)}.
\]
The right side is integrable on \([s,\infty)\). Therefore the limit
\[
G(\eta,\omega)
=\lim_{s'\to\infty}
Z\left(s',\eta+\frac{s'}2,\omega\right),
\qquad \eta=\rho-\frac s2,
\tag{5}
\]
exists, is bounded, and satisfies
\[
\boxed{
W(s,r\omega)
=r^{-1}G(\log r-s/2,\omega)+E(s,r,\omega),
\qquad |E(s,r,\omega)|\le C_Lr^{-3}.
}
\tag{6}
\]
The error estimate is uniform in \(s\) and \(\omega\), whenever \(r\ge1\). In particular, this proves existence of a leading log-radius profile from (2); it does not assume an asymptotic coefficient in advance.

The leading coefficient need not be independent of log radius. This is essential: the leading transport equation admits \(G(\log r-s/2,\omega)\), not only a constant angular coefficient.
## 3. Relative periodicity and the fixed-physical-radius limit

Suppose the profile is discretely self-similar up to an orthogonal map:
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
Taking the limit in (5) gives the twist relation
\[
G(\eta-S/2,\omega)=QG(\eta,Q^{-1}\omega).
\tag{7}
\]
For \(Q=I\), the leading coefficient is periodic in log radius with period \(S/2\). For general \(Q\), it is periodically twisted by the angular isometry.

Fix a physical cutoff radius \(R_{\rm phys}>0\). With
\[
s=-\log((T-t)/T),\qquad
R(s)=R_0e^{s/2},\qquad R_0=R_{\rm phys}/\sqrt T,
\]
the similarity cutoff \(\chi_R(s,y)=\chi(y/R(s))\) has constant physical radius. On the fixed annulus
\(\mathcal A=\{1<|z|<2\}\), set
\[
\widetilde W_R(s,z)=R(s)W(s,R(s)z).
\]
Define the stationary limiting field
\[
W_\infty(z)=|z|^{-1}
G(\log R_0+\log|z|,z/|z|).
\tag{8}
\]
Substitution of (6), using \(\log R(s)-s/2=\log R_0\), gives
\[
\boxed{
\|\widetilde W_R(s)-W_\infty\|_{L^2(\mathcal A)}
\le C R(s)^{-2}.
}
\tag{9}
\]
There is also an exact derivative identity:
\[
\partial_s\widetilde W_R
=R\left[\partial_sW+\frac12(W+y\cdot\nabla W)\right]_{y=Rz}
=R(\mathcal LW)(s,Rz),
\]
and hence
\[
\boxed{
\|\partial_s\widetilde W_R\|_{L^2(\mathcal A)}
\le C R(s)^{-2}.
}
\tag{10}
\]
Thus the scaled leading tail is stationary on the fixed physical cutoff annulus even when its angular coefficient is genuinely log-periodic.

The limit \(W_\infty\) is divergence-free: each \(\widetilde W_R\) is divergence-free in \(z\), and (9) gives local \(L^2\) convergence.
## 4. Explicit solenoidal correction for the log-periodic tail

Write \(W_\infty=|z|^{-1}(G_r\omega+G_T)\), with
\(\eta=\log R_0+\log\rho\), \(\rho=|z|\). The spherical divergence identity is
\[
G_r+\partial_\eta G_r+\operatorname{div}_{S^2}G_T=0.
\tag{11}
\]
Integrating over the sphere gives \(m'(\eta)+m(\eta)=0\), where
\(m(\eta)=\int_{S^2}G_r(\eta,\omega)\,d\omega\).
Boundedness of \(G\) on the full log-radius line forces \(m\equiv0\).

For a smooth leading field, solve the mean-zero spherical Poisson problem at each radius:
\[
\Delta_{S^2}\psi(\rho,\omega)
=-\chi'(\rho)G_r(\log R_0+\log\rho,\omega),
\qquad \int_{S^2}\psi\,d\omega=0.
\tag{12}
\]
Then the tangential field
\[
b_\infty(\rho,\omega)=\nabla_{S^2}\psi(\rho,\omega)
\tag{13}
\]
is supported in \(\mathcal A\) and satisfies
\[
\operatorname{div}_z b_\infty
=\rho^{-1}\Delta_{S^2}\psi
=-\nabla_z\chi\cdot W_\infty.
\tag{14}
\]
This is the log-periodic generalization of the fixed-angular-coefficient correction in
DSS_HOMOGENEOUS_TAIL_EXPLICIT_ANGULAR_CORRECTION_20261205.md.
If only \(L^2\) regularity of the limiting source is available, replace (12)-(13) by a fixed-annulus Bogovskii right inverse.

For the exact finite-\(R\) field, put
\[
f_R=\nabla_z\chi\cdot\widetilde W_R,
\qquad f_\infty=\nabla_z\chi\cdot W_\infty.
\]
Both have zero mean on \(\mathcal A\). Let \(\mathcal B_{\mathcal A}\) be a fixed bounded right inverse of divergence on mean-zero sources, with
\(\operatorname{div}\mathcal B_{\mathcal A}g=g\). Define
\[
b_R=b_\infty-
\mathcal B_{\mathcal A}(f_R-f_\infty).
\tag{15}
\]
Then \(\operatorname{div}_z b_R=-f_R\), and (9)-(10) imply
\[
\boxed{
\|b_R-b_\infty\|_{H^1(\mathcal A)}
+\|\partial_s b_R\|_{H^1(\mathcal A)}
\le C R^{-2}.
}
\tag{16}
\]
The right inverse is time-independent; differentiating (15) is therefore legitimate under the stated smoothness assumptions.

Scale back to similarity variables:
\[
B_R(s,y)=R(s)^{-1}b_R(s,y/R(s)).
\]
A change of variables gives
\[
\operatorname{div}_y B_R=-\nabla_y\chi_R\cdot W,
\qquad V_R=\chi_RW+B_R,\qquad \operatorname{div}_yV_R=0.
\tag{17}
\]
## 5. Transport residual and projected localization error

For \(R'(s)=R(s)/2\), direct differentiation of the scale-covariant correction gives
\[
\mathcal L B_R=R^{-1}\partial_s b_R(s,y/R).
\tag{18}
\]
Consequently, by (16) and \(dy=R^3dz\),
\[
\boxed{
\|\mathcal L B_R\|_{L^2_y}
=R^{1/2}\|\partial_s b_R\|_{L^2_z}
\le C R^{-3/2}.
}
\tag{19}
\]
Also \(\|B_R\|_2=O(R^{1/2})\) and
\(\|\nabla B_R\|_2=O(R^{-1/2})\).

The moving cutoff obeys the exact commutation identity
\[
\mathcal L(\chi_RW)=\chi_R\mathcal LW,
\qquad
\partial_s\chi_R+\tfrac12y\cdot\nabla\chi_R=0.
\tag{20}
\]
Thus no large annular dilation commutator appears. The omitted transport tail satisfies
\[
\|(\chi_R-1)\mathcal LW\|_2\le C R^{-3/2}
\tag{21}
\]
by (3).

Let
\[
\mathcal E_R=
\mathcal LV_R+
\mathbb P\nabla\cdot(V_R\otimes V_R)-\nu\Delta V_R.
\]
The exact profile equation and (20) decompose this residual into (21), (19), the nonlinear stress difference, and the diffusion difference. Under the same uniform annular \(H^1\) bounds on \(b_R\) used in the parent moving-cutoff note,
\[
\|V_R\otimes V_R-W\otimes W\|_2=O(R^{-1/2}),
\qquad
\|\nabla(V_R-W)\|_2=O(R^{-1/2}).
\]
Therefore
\[
\boxed{\|\mathcal E_R\|_{\dot H^{-1}_y}\le C R^{-1/2}.}
\tag{22}
\]
For (19), use its annular support:
\(\|\mathcal LB_R\|_{6/5}\le C R\|\mathcal LB_R\|_2=O(R^{-1/2})\).
The pressure is absent from (22) because of the Leray projection. Its gradient bound in (2) is nevertheless essential in (3); a pressure gauge cannot be used to discard an uncontrolled harmonic gradient.

In physical variables, \(R(s)=R_{\rm phys}/\sqrt{T-t}\). If
\(\mathcal R_{\rm phys}(t,x)=(T-t)^{-3/2}\mathcal E_R(s,x/\sqrt{T-t})\),
the homogeneous scaling law is
\[
\|\mathcal R_{\rm phys}(t)\|_{\dot H^{-1}_x}
=(T-t)^{-1/4}\|\mathcal E_R(s)\|_{\dot H^{-1}_y}
\le C R_{\rm phys}^{-1/2}.
\tag{23}
\]
The bound is uniform as \(t\uparrow T\). The correction-transport component alone is stronger in physical \(L^2_x\): its bound (19) rescales to \(O(R_{\rm phys}^{-3/2})\).

This is an approximate-solution residual estimate, not a nonlinear tracking theorem. To turn it into a blow-up result one still needs the relevant stability theorem, including its finite-codimension constraints, to apply to the localized data.
## 6. What this improves and what remains open

This result strengthens MOVING_CUTOFF_DILATION_CANCELLATION.md in two specific ways.

1. It does not assume a tail of the restricted form
   \(W=r^{-1}w(s,\omega)+O(r^{-1-\sigma})\) with no log-radius dependence.
   Instead, the exact profile equation constructs
   \(G(\log r-s/2,\omega)\), the general leading solution of the transport equation.
2. It derives the scaled convergence and time-derivative rates
   \(O(R^{-2})\) directly from (2)-(3). Consequently the moving-cutoff
   correction transport error is \(O(R^{-3/2})\) in \(L^2\), rather than
   relying on a separate assumed exponent \(\sigma>1/2\).

The old homogeneous angular correction is recovered when \(G\) is independent of its first argument. A nonconstant log-periodic coefficient is allowed and is compatible with the discrete similarity twist (7).

Remaining obligations for application to the published candidate:

1. Verify that the exact profile theorem supplies the uniform pointwise bounds (2), especially the canonical pressure-gradient estimate.
2. Verify that the profile is smooth enough for the characteristic limit and spherical Poisson correction, or use the bounded Bogovskii version.
3. Extract the actual log-periodic leading field \(G\) from the certified profile and check its twist relation.
4. Verify the annular right-inverse constants and the uniform nonlinear/diffusion estimates required in (22).
5. Check the exact finite-codimension stability hypotheses for the localized perturbation. Equation (23) alone does not imply tracking or blow-up.

The pressure is not being ignored: it enters (3) through \(\nabla q\). The Leray projection removes the pressure gradient from the residual equation, but only after the pressure tail needed for (3) has been verified.

## 7. Reproducibility

Run:

python3 -B -W error research/check_dss_logperiodic_moving_cutoff_characteristic_limit_20261206_gpt62.py

The checker verifies the Fourier-mode transport/divergence cancellations, the moving-radius phase identity, and the exact scaling exponents. It does not verify the PDE tail assumptions, pressure reconstruction, Bogovskii bounds, the profile certificate, or the stability theorem.

**Claim status:** conditional analytic improvement. No new profile, exact finite-energy solution, or blow-up theorem is claimed.
## 8. Match to the published candidate's stated profile class

The repository's lean/README.md records that the smooth-profile hypothesis
PeriodicSimilarityProfileExists used for Theorem 1.1 requires
\[
|\nabla^jW(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
These are exactly the decay inputs needed for (2)-(3), after increasing the constants on the compact region. Thus the characteristic-tail lemma applies to a profile satisfying the paper's smooth Theorem 1.1 hypothesis; it does not require an additional homogeneous angular-tail ansatz.

The same README also records an important formalization boundary. The formal certificate theorem produces a weak periodic similarity profile. The paper's Proposition 7.11 then upgrades it to a smooth profile and establishes the decay using regularity theory and the Chae–Wolf decay theorem. That smoothness/decay upgrade is not a conclusion of the formal certificate statement. The Lean package contains no numerical certificate data, and the interval-arithmetic verification remains external.

Therefore this lemma removes a localization asymptotic assumption once the smooth profile exists, but it does not remove the certificate, pressure, or formal-to-analytic verification gaps.
