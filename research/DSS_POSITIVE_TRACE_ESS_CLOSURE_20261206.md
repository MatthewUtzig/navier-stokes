# Positive far-field trace for nonzero strong DSS profiles

Date: 2026-12-06  
Status: conditional profile theorem; this repairs the viscous-sign error in the earlier radial-flux argument and supplies a PDE-level exclusion of zero trace. It does not construct a profile or verify the Alpöge–Buckmaster certificate.

## 1. Profile class and notation

Normalize viscosity to \(\nu=1\) for the endpoint-criterion step; the general positive-viscosity case follows by parabolic rescaling. Let \((W,q)\) be a nonzero smooth backward DSS profile of period \(P\), relative to an orthogonal isometry \(Q\):
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W-\Delta W
 +(W\cdot\nabla)W+\nabla q=0,\qquad \nabla\cdot W=0,
\]
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the strong profile bounds
\[
|W|\le C_W(1+|y|)^{-1},\quad
|\nabla W|\le C_1(1+|y|)^{-2},\quad
|\nabla^2W|\le C_2(1+|y|)^{-3},
\]
uniformly in \(s\). The pressure estimate derived from the profile equation and the Riesz-kernel cancellation gives, after a spatial gauge \(c(s)\),
\[
|\nabla q|\le C_q(1+r)^{-3}\log(2+r),\qquad
|q-c(s)|\le C'_q(1+r)^{-2}\log(2+r).
\]
In particular the radial boundary remainder below is \(O(\log R/R)\), and
\[
G_\infty:=\int_0^P\int_{\mathbb R^3}|\nabla W|^2<\infty,
\qquad G_\infty-G(R)=O(R^{-1}).
\]

Set
\[
E(R)=\int_0^P\int_{B_R}|W|^2,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2,\quad S(R)=E'(R).
\]
With \(n\) the outward normal, define
\[
\operatorname{Rem}(R)=\int_0^P\int_{\partial B_R}
\left(2|W|^2W\cdot n+4(q-c(s))W\cdot n
      -4W\cdot\partial_nW\right).
\]
The gauge term is immaterial because \(\int_{\partial B_R}W\cdot n=0\).

## 2. Correct radial flux identity

Period integration makes \(\int W\cdot\partial_sW=0\). The drift contribution is
\[
\int_0^P\int_{B_R}
\left(\tfrac12W+\tfrac12(y\cdot\nabla)W\right)\cdot W
=\tfrac R4S(R)-\tfrac14E(R).
\]
Incompressibility converts convection and pressure to their boundary fluxes. Crucially, since the profile equation has \(-\Delta W\) on the left,
\[
-\int_0^P\int_{B_R}\Delta W\cdot W
=G(R)-\int_0^P\int_{\partial B_R}W\cdot\partial_nW.
\]
Combining the terms gives
\[
0=RS(R)-E(R)+\operatorname{Rem}(R)+4G(R),
\]
hence the corrected identity
\[
\boxed{E(R)-4G(R)=RS(R)+\operatorname{Rem}(R).}
\tag{2.1}
\]
The viscous bulk term is negative on the left of (2.1). Equivalently, for \(F(R)=E(R)/R\),
\[
\boxed{F'(R)=\frac{-4G(R)-\operatorname{Rem}(R)}{R^2}.}
\tag{2.2}
\]
This is the opposite sign from the superseded finite-radius argument.

## 3. Finite-part expansion and existence of the trace

The bounds above give \(G(R)=G_\infty+O(R^{-1})\) and
\(\operatorname{Rem}(R)=O(\log R/R)\). Thus \(F'\) is integrable at infinity.
Since \(F\ge0\), its limit
\[
L=\lim_{R\to\infty}F(R)\ge0
\]
exists. Integrating (2.2) from \(R\) to infinity yields
\[
F(R)-L=\int_R^\infty\frac{4G(\rho)+\operatorname{Rem}(\rho)}{\rho^2}\,d\rho
=\frac{4G_\infty}{R}+O\!\left(\frac{\log R}{R^2}\right).
\]
Consequently
\[
\boxed{E(R)=LR+4G_\infty+O\!\left(\frac{\log R}{R}\right),}
\tag{3.1}
\]
and (2.1) also gives
\[
\boxed{S(R)=L+O\!\left(\frac{\log R}{R^2}\right).}
\tag{3.2}
\]
In particular the spherical trace converges to \(L\). The sign in (3.1) is positive.

## 4. Excluding \(L=0\) with the endpoint criterion

Assume for contradiction that \(L=0\). By (3.1),
\[
E(R)\longrightarrow4G_\infty<\infty,
\]
so monotone convergence gives
\[
\int_0^P\|W(s)\|_{L^2_y}^2\,ds<\infty.
\]
Choose \(s_0\) with \(\mathcal E(s_0):=\|W(s_0)\|_2^2<\infty\).
For almost every \(s_1\in(s_0,s_0+P)\), integrate the profile equation
against \(W\) on \([s_0,s_1]\times B_R\). The drift boundary term
\[
\frac R4\int_{s_0}^{s_1}\int_{\partial B_R}|W|^2
\]
is nonnegative; the convective, pressure and viscous boundary remainders
vanish as \(R\to\infty\) by the stated decay and pressure-gauge bounds.
Dropping the nonnegative drift boundary term gives
\[
\frac12\mathcal E(s_1)
+\int_{s_0}^{s_1}\|\nabla W(s)\|_2^2\,ds
\le
\frac12\mathcal E(s_0)
+\frac14\int_{s_0}^{s_1}\mathcal E(s)\,ds.
\tag{4.1}
\]
Gronwall therefore yields
\[
\mathcal E(s_1)\le
e^{(s_1-s_0)/2}\mathcal E(s_0)
\quad\text{for a.e. }s_1\in[s_0,s_0+P].
\]
Relative periodicity up to \(Q\in O(3)\) preserves the \(L^2\) norm.
Thus \(W\in L^\infty_sL^2_y\). The Type-I bound also gives
\[
\|W(s)\|_3^3\le\|W(s)\|_\infty\|W(s)\|_2^2
\le C_W\,\sup_\sigma\mathcal E(\sigma),
\]
so \(W\in L^\infty_sL^3_y\).

For the physical profile solution
\[
u_T^*(t,x)=(T-t)^{-1/2}
W\!\left(\log\frac{T}{T-t},\frac{x}{\sqrt{T-t}}\right),
\]
critical scaling gives
\[
\|u_T^*(t)\|_{L^3_x}=\|W(s)\|_{L^3_y}.
\]
Moreover, the uniform \(L^2\) and \(\dot H^1\) bounds on \(W\) make
\(u_T^*\) a suitable finite-energy solution on every \([t_0,T)\):
\[
\|u_T^*(t)\|_2^2=(T-t)^{1/2}\|W(s)\|_2^2,
\qquad
\|\nabla u_T^*(t)\|_2^2=(T-t)^{-1/2}\|\nabla W(s)\|_2^2.
\]
The dissipation is integrable up to \(T\). The Escauriaza--Seregin--Sverak
endpoint criterion then excludes a singularity at \(T\) for a suitable
solution bounded in \(L^\infty_tL^3_x\). This contradicts nonzero DSS
profile blow-up (equivalently, the profile's nonzero \(\dot H^1\) norm
repeats while the physical gradient norm scales like \((T-t)^{-1/4}\);
see Lemma 4.2 and Theorem 1.1 of Alpoge--Buckmaster).

Therefore
\[
\boxed{L>0.}
\]
Together with (3.2), this proves \(S(R)\ge L/2\) for all sufficiently
large \(R\). The positive-measure phase-divergence theorem therefore
activates for every nonzero profile in this strong class.

## 5. Scope

The scalar countermodel in the sign-audit note remains valid: the radial
flux identity and a finite-radius enstrophy witness alone do not force
\(L>0\). The additional exclusion above uses the full profile PDE and
the endpoint regularity theorem. It does not construct the DSS profile,
verify the numerical certificate, or independently establish the
Alpoge--Buckmaster profile-existence theorem.

The exact-rational sign regression is
check_dss_radial_flux_sign_correction_20261206.py. It checks the
integration-by-parts sign, radial derivative, finite-part sign and the
\(L=0\) scalar countermodel; it is an algebraic regression, not a
formalization of the continuum argument.
