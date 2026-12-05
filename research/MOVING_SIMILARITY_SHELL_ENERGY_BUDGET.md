# Moving similarity-shell energy budget

**Date:** 2026-12-05

**Status:** exact filtered-energy identity for smooth periodic solutions; not a blow-up or positive-defect theorem.

**Parent:** moving-torus Fourier mode system merged in [PR #192](https://github.com/MatthewUtzig/navier-stokes/pull/192).

## 1. Setup: a fixed similarity-frequency filter

Let \(u,p\) be a smooth unforced incompressible solution on
\[
\mathbb T_L^3,\qquad
\partial_tu+(u\cdot\nabla)u=-\nabla p+\nu\Delta u,\qquad
\nabla\cdot u=0.
\]
Set
\[
\tau=T-t,\qquad s=-\log(\tau/T),\qquad r(s)=\sqrt{\tau},
\qquad \kappa=\frac{2\pi}{L}.
\]
Write the physical Fourier series as
\[
u(t,x)=\sum_{n\in\mathbb Z^3}\widehat u_n(t)e^{i\kappa n\cdot x}.
\]
The corresponding similarity wave number is
\[
k_n(s)=r(s)\kappa n,\qquad
\rho_n(s)=\frac{|k_n(s)|}{K},
\]
where \(K>0\) is a fixed similarity-frequency cutoff.

Choose a real nonincreasing low-pass filter
\[
\chi\in C^1([0,\infty)),\quad
0\le\chi\le1,\quad
\chi(\rho)=1\ \text{for }\rho\le1,\quad
\chi(\rho)=0\ \text{for }\rho\ge2.
\]
Define \(\chi_n(s)=\chi(\rho_n(s))\). Since \(r'/r=-1/2\),
\[
\rho_n'=-\frac12\rho_n,\qquad
\chi_n'=-\frac12\rho_n\chi'(\rho_n)\ge0.
\]
The physical Fourier cutoff represented by this filter grows like
\[
|n|\lesssim \frac{KL}{2\pi\sqrt T}e^{s/2}.
\]

## 2. Filtered physical energy

Define the energy below the fixed similarity-frequency shell:
\[
E_K(s)=\frac{L^3}{2}\sum_n\chi_n(s)|\widehat u_n(t(s))|^2.
\]
Equivalently, using the moving-torus coefficients \(V_n=r\widehat u_n\),
\[
E_K(s)=\frac{L^3}{2r(s)^2}\sum_n\chi_n(s)|V_n(s)|^2.
\]
This is not a fixed physical-frequency cutoff. It follows a fixed frequency in similarity coordinates, so its physical Fourier index range expands as \(t\uparrow T\).

For \(n\ne0\), the physical Fourier equation is
\[
\partial_t\widehat u_n
+i\sum_{m+\ell=n}
(\widehat u_m\cdot\kappa\ell)\widehat u_\ell
=
-i\kappa n\,\widehat p_n
-\nu\kappa^2|n|^2\widehat u_n.
\]
The pressure term vanishes after taking the real inner product with \(\overline{\widehat u_n}\), because \(n\cdot\widehat u_n=0\).

## 3. Exact moving-shell energy balance

Let
\[
N_n(t)=\sum_{m+\ell=n}
(\widehat u_m\cdot\kappa\ell)\widehat u_\ell.
\]
Differentiating \(E_K\), using \(dt/ds=\tau\), and substituting the Fourier equation gives
\[
\boxed{
\frac{dE_K}{ds}+\mathcal V_K
=\mathcal G_K-\Phi_K,
}
\]
where
\[
\mathcal V_K(s)
=\nu L^3\tau\kappa^2
\sum_n\chi_n(s)|n|^2|\widehat u_n|^2
\]
is the filtered viscous dissipation per unit similarity time,
\[
\mathcal G_K(s)
=\frac{L^3}{2}\sum_n\chi_n'(s)|\widehat u_n|^2
=\frac{L^3}{2}\sum_n
\left[-\frac12\rho_n\chi'(\rho_n)\right]|\widehat u_n|^2
\]
is the moving-cutoff or dilation influx, and
\[
\Phi_K(s)
=L^3\tau\sum_n\chi_n(s)
\operatorname{Re}\!\left(
i\,\overline{\widehat u_n}\cdot N_n
\right)
\]
is the nonlinear transfer out of the filtered modes, with this sign convention.

Interpretation:

- \(\mathcal V_K\ge0\) is viscous removal from the filtered energy.
- \(\mathcal G_K\ge0\) is not a nonlinear cascade. Fixed physical modes drift toward lower similarity frequencies as \(s\) increases, so the expanding physical cutoff admits them into the filter.
- \(\Phi_K>0\) means the nonlinear term transfers net energy out of the filtered similarity-frequency range; \(\Phi_K<0\) means net transfer into it.

For \(\chi\equiv1\), the cutoff drift vanishes and the total nonlinear transfer is zero by incompressibility. The full physical energy equality is recovered.

## 4. The dilation term is energy-controlled

Set
\[
C_\chi=\sup_{\rho\ge0}\left(-\frac12\rho\chi'(\rho)\right).
\]
Then
\[
0\le\mathcal G_K(s)
\le C_\chi\frac{L^3}{2}\sum_n|\widehat u_n|^2
=C_\chi E(t)
\le C_\chi E(0).
\]
Thus the kinematic influx caused by the moving cutoff is pointwise controlled by the physical energy. It must be kept separate from \(\Phi_K\); otherwise coordinate dilation can be misidentified as nonlinear forward transfer.

For the quintic smootherstep, with \(z=\rho-1\),
\[
\chi(\rho)=
\begin{cases}
1,&\rho\le1,\\
1-10z^3+15z^4-6z^5,&1<\rho<2,\\
0,&\rho\ge2,
\end{cases}
\]
one has
\[
\chi'(\rho)=-30z^2(1-z)^2,\qquad
|\chi'(\rho)|\le\frac{15}{8},
\]
and hence the simple bound \(C_\chi\le15/8\).

At \(\rho=3/2\),
\[
\chi=\frac12,\qquad
\chi'=-\frac{15}{8},\qquad
\chi_n'=-\frac12\rho\chi'=\frac{45}{32}>0.
\]

## 5. Connection to the blow-up programme

This identity gives a clean diagnostic for a proposed similarity-scale cascade:
\[
\text{filtered-energy change}
=
\text{kinematic dilation influx}
-
\text{nonlinear transfer}
-
\text{filtered viscous dissipation}.
\]
The moving-cutoff term is explicitly known and bounded by the energy. The remaining nonlinear term can therefore be studied without confusing the expansion of similarity coordinates with actual nonlinear energy transfer.

This is relevant to the positive-defect and Littlewood–Paley shell-flux programme, but \(\Phi_K>0\) is **not** equivalent to a positive energy defect. The identity is derived for smooth solutions with energy equality. Extending it to suitable weak solutions with a defect measure requires a separate justification; no such extension is claimed here.

## 6. Exact-rational regression

The accompanying checker uses a divergence-free six-mode Galerkin field built from the (3)-(4)-(5) Pythagorean triad. With (r\kappa=1/3) and (K=1), its filter arguments are exactly (1,4/3,5/3), so the smootherstep weights and dilation derivatives are rational. The regression checks total nonlinear energy conservation, invariance of the energy pairing under the Leray projection, a nonzero positive filtered transfer, positive dilation and viscous terms, and the complete identity (E_K'=G_K-\Phi_K-V_K).

## 7. Next research questions

1. Can \(\Phi_K\) be bounded by critical velocity or vorticity norms uniformly as \(s\to\infty\)?
2. Can a candidate singular sequence sustain positive time-averaged \(\Phi_K\) after subtracting the exact dilation influx?
3. Can the filtered identity be connected rigorously to a positive energy defect in a suitable weak-solution framework?
4. Which pressure and triadic-interaction constraints prevent or permit persistent transfer through the window \(|n|\sim e^{s/2}\)?

The result is an exact accounting identity and a research diagnostic, not a construction of blow-up or a regularity theorem.
