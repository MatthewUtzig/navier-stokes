# Logarithmically stretched solenoidal cutoff for a DSS profile

**Date:** 2026-12-05  
**Status:** conditional analytic construction; exact divergence cancellation and norm estimates derived. Not a profile-existence or blow-up theorem.  
**Parent work:** `DSS_RADIAL_LEADING_TAIL_BOGOVSKII_OBSTRUCTION_20261205.md`, `SOLENOIDAL_CORRECTION_CRITICAL_SIZE.md`, `LERAY_PROJECTED_LOCALIZATION.md`.

## 1. Motivation

For a critical tail (W(r,\theta)=r^{-1}A(\theta)+O(r^{-1-\delta})), a fixed-ratio radial cutoff creates a divergence defect with a scale-invariant (L^{3/2}) norm whenever the leading radial coefficient (A_r) is nonzero. Solenoidality gives only (A_r=-\operatorname{div}_{S^2}A_T), not (A_r=0). A scale-uniform Bogovskii correction is therefore generally (O(1)) in (L^3).

This note gives an explicit alternative: spread the radial transition over a logarithmic annulus and cancel its divergence by a tangential spherical potential. The correction becomes small in (L^3) and (\dot H^{1/2}), while the complete localization error is small in (L^6\cap\dot H^1). Compatibility with the paper's precise stability threshold remains to be checked.

## 2. Hypotheses and angular potential

Let (W(s,y),q(s,y)) be a smooth divergence-free solution of
$$
\mathcal L W-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad
\mathcal L=\partial_s+\tfrac12 y\cdot\nabla+\tfrac12.
$$
Assume, for (r=|y|\ge r_0\ge1), uniformly in (s),
$$
|\nabla^j W|\le C r^{-1-j}\ (j=0,1,2),\qquad |\nabla q|\le C r^{-3}.
$$
Normalize the spatially constant pressure mode so (q=O(r^{-2})).

Write (W_r=W\cdot\theta), (\theta=y/r), and (g=rW_r). Global smooth solenoidality gives zero flux, hence
$$
\int_{S^2}g(s,r,\theta)\,d\theta=0.
$$
Solve the mean-zero spherical Poisson problem
$$
\Delta_{S^2}\varphi=g,\quad \int_{S^2}\varphi=0,
\qquad \Psi=\nabla_{S^2}\varphi.
$$
Then (\Psi) is tangential and (\operatorname{div}_{S^2}\Psi=g). Elliptic estimates on (S^2) and the profile bounds control its angular and radial derivatives.
## 3. Moving logarithmic cutoff and exact solenoidality

Choose (\ell\ge1), (\rho(s)=\rho_0e^{s/2}), and smooth (\eta) with (\eta=1) on (( -\infty,0]), (\eta=0) on ([1,\infty)). Define
$$
\chi(s,r)=\eta\!\left(\frac{\log(r/\rho(s))}{\ell}\right),
\quad B=-\partial_r\chi\,\Psi,
\quad Z=\chi W+B.
$$
For an endpoint-flat (\eta), (Z) is smooth and compactly supported for every finite (s), with support in (r\le\rho(s)e^{\ell}). Since (\sqrt{T-t}\rho(s)) is constant for (s=\log(T/(T-t))), this is a fixed physical-space cutoff.

Let (D=\partial_s+\tfrac12r\partial_r). Direct differentiation yields
$$
D\chi=0,\qquad D(\partial_r\chi)=-\tfrac12\partial_r\chi.
$$
The spherical divergence formula gives
$$
\operatorname{div}(\chi W)=(\partial_r\chi)W_r,
\quad
\operatorname{div}B
=-\frac{\partial_r\chi}{r}\operatorname{div}_{S^2}\Psi
=-(\partial_r\chi)W_r.
$$
Therefore
$$
\boxed{\operatorname{div}Z=0}
$$
exactly, without a Bogovskii constant and without assuming (A_r=0).

## 4. Critical-size estimates

For (\sigma=\log(r/\rho(s))/\ell),
$$
\partial_r\chi=\frac{\eta'(\sigma)}{\ell r},
\quad |\partial_r\chi|\le C_\eta/(\ell r),
\quad |\partial_r^2\chi|\le C_\eta/(\ell r^2).
$$
The angular estimates for (\Psi) give
$$
|B|\le C/(\ell r),\quad
|\nabla B|\le C/(\ell r^2),\quad
|\Delta B|\le C/(\ell r^3).
$$
Thus
$$
\|B\|_3^3\le C\ell^{-3}\int_{\rho}^{\rho e^{\ell}}r^{-1}\,dr
\le C\ell^{-2},
\quad \boxed{\|B\|_3\le C\ell^{-2/3}},
$$
and
$$
\|\nabla B\|_2^2\le C\ell^{-2}\int_{\rho}^{\rho e^{\ell}}r^{-2}\,dr
\le C/(\ell^2\rho(s)).
$$
Sobolev gives (\|B\|_6\le C/(\ell\sqrt{\rho(s)})).

For (\dot H^{1/2}), use the Gagliardo seminorm. Split the double integral into ( |x-y|\le |x|/2) and its complement. In the near region, the gradient bound gives ( |B(x)-B(y)|\le C|x-y|/(\ell|x|^2)); integration over the logarithmic annulus contributes (C/\ell). In the far region use ( |B(x)-B(y)|^2\le2|B(x)|^2+2|B(y)|^2) and (\int_{|z|>a}|z|^{-4}dz=4\pi/a). Both terms are (O(\ell^{-1})), so
$$
\boxed{\|B\|_{\dot H^{1/2}}\le C\ell^{-1/2}.}
$$
## 5. Similarity-equation residual

The correction is compatible with similarity transport:
$$
\mathcal L B=(D+\tfrac12)(-\partial_r\chi\,\Psi)
=-\partial_r\chi\,D\Psi.
$$
Using the profile equation in its radial component gives
$$
Dg=r\big((\Delta W)_r-(W\cdot\nabla W)_r-\partial_rq\big).
$$
The decay assumptions imply (\|Dg(s,r,\cdot)\|_{L^2(S^2)}\le Cr^{-2}); the spherical elliptic estimate then gives (\|D\Psi\|_{L^2(S^2)}\le Cr^{-2}). Hence (\mathcal LB) has angular (L^2) size (O(\ell^{-1}r^{-3})).

Set (V=\chi W) and
$$
\mathcal R_Z=\mathcal LZ-\Delta Z+(Z\cdot\nabla)Z+\nabla(\chi q).
$$
The scalar-cutoff residual is
$$
\begin{aligned}
\mathcal R_V={}&-2\nabla\chi\cdot\nabla W-(\Delta\chi)W
 +(\chi^2-\chi)(W\cdot\nabla)W\\
&+\chi(W\cdot\nabla\chi)W+q\nabla\chi,
\end{aligned}
$$
and
$$
\mathcal R_Z=\mathcal R_V+\mathcal LB-\Delta B
 +(V\cdot\nabla)B+(B\cdot\nabla)V+(B\cdot\nabla)B.
$$
All terms are supported in (\rho(s)\le r\le\rho(s)e^{\ell}). The stated decay yields
$$
\boxed{\|\mathcal R_Z(s)\|_{L^2_y}\le C\rho(s)^{-3/2}.}
$$
Since (\rho(s)=\rho_0e^{s/2}),
$$
\|\mathcal R_Z\|_{L^1([s_0,\infty);L^2_y)}
\le (4C/3)\rho(s_0)^{-3/2}.
$$
This is conditional on the stated profile and pressure bounds.

## 6. Approximation and limits

The full error is (Z-W=(\chi-1)W+B). The (r^{-1}) tail need not be in (L^3) or (\dot H^{1/2}), so the full error is **not** claimed small in those critical spaces. Instead,
$$
\|(1-\chi)W\|_6+
\|\nabla((1-\chi)W)\|_2\le C\rho(s)^{-1/2}.
$$
Together with the bounds for (B),
$$
\boxed{\|Z-W\|_6+\|\nabla(Z-W)\|_2
\le C\rho(s)^{-1/2}.}
$$
Thus the compactly supported solenoidal approximation converges in (L^6\cap\dot H^1), while the correction alone becomes small in (L^3\cap\dot H^{1/2}).

A non-tangential model verifies the cancellation: take (Y(\theta)=\cos\theta), (A_r=2Y), (A_T=\nabla_{S^2}Y). Since (\Delta_{S^2}Y=-2Y), (A_r+\operatorname{div}_{S^2}A_T=0) with (A_r\ne0). Here (\Psi=-\nabla_{S^2}Y), and (B=\partial_r\chi\nabla_{S^2}Y) cancels (\operatorname{div}(\chi W)) exactly.

**Gates before using this in a blow-up proof:** verify the paper's exact perturbation norm and residual threshold; verify pressure normalization and angular elliptic bounds from its profile hypotheses; check the torus periodization/scaling step. The correction's critical smallness does not prove that the full tail error is critical-small. This lemma is not a profile-existence or blow-up theorem.

**Research consequence:** the fixed-ratio Bogovskii obstruction is not a no-go theorem for solenoidal localization. A logarithmically broad, explicitly angular correction gives exact incompressibility, finite support, small (L^6\cap\dot H^1) profile error and an integrable similarity-equation residual, conditional on the stated bounds.

**Example scope:** the (r^{-1}) spherical-harmonic field above is an exterior homogeneous test field on (r>0), not a globally smooth candidate profile. It verifies the angular cancellation algebra only.
