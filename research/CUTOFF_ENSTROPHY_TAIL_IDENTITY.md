# Cutoff enstrophy identity for borderline discretely self-similar profiles

**Date:** 2026-12-05  
**Status:** exact finite-radius identity; conditional extension to critical tails; not an existence or blow-up theorem.  
**Target:** smooth unforced 3D incompressible Navier–Stokes profiles on \(\mathbb R^3\).

## 1. Profile equation and cutoff

Use \(\tau=T-t\), \(s=\log(T/\tau)\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}q(s,y).
\]
The unforced profile equation, with viscosity \(\nu>0\), is
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q-\nu\Delta W=0,
\qquad \nabla\cdot W=0.
\]
Assume enough smoothness to justify integrations by parts on compact sets.

Choose a radial \(\chi\in C_c^\infty(\mathbb R^3)\) with \(\chi=1\) on \(B_1\) and \(\chi=0\) outside \(B_2\), and set
\[
\eta_R(y)=\chi(y/R)^2.
\]
Define
\[
G_R(s)=\int\eta_R|\nabla W|^2,\quad
D_R(s)=\int\eta_R|\Delta W|^2,\quad
N_R(s)=\int\eta_R\,\partial_jW_k\,\partial_kW_i\,\partial_jW_i.
\]
Repeated spatial and component indices are summed.

## 2. Exact finite-radius enstrophy identity

Pair the profile equation with \(-\eta_R\Delta W\). Introduce the cutoff terms
\[
T_R=\int (\partial_j\eta_R)(\partial_sW_i)(\partial_jW_i),
\]
\[
A_R=\int (\partial_j\eta_R)W_i\partial_jW_i,
\]
\[
Y_R=\int (\partial_j\eta_R)y_k\partial_kW_i\partial_jW_i
 -\frac12\int (y\cdot\nabla\eta_R)|\nabla W|^2,
\]
\[
C_R=\int (\partial_j\eta_R)W_k\partial_kW_i\partial_jW_i
 -\frac12\int (W\cdot\nabla\eta_R)|\nabla W|^2,
\]
and
\[
P_R=\int q\,\nabla\eta_R\cdot\Delta W.
\]
All integrals are over \(\mathbb R^3\); the cutoff makes the boundary terms compactly supported.

The separate integrations by parts are
\[
\int\eta_R\partial_sW\cdot(-\Delta W)
 =\frac12G_R'(s)+T_R,
\]
\[
\int\eta_RW\cdot(-\Delta W)=G_R+A_R,
\]
\[
\int\eta_R(y\cdot\nabla W)\cdot(-\Delta W)
 =(1-\tfrac d2)G_R+Y_R,
\]
\[
\int\eta_R(W\cdot\nabla)W\cdot(-\Delta W)=N_R+C_R,
\]
and
\[
\int\eta_R\nabla q\cdot(-\Delta W)=P_R,
\]
where the last equality uses \(\nabla\cdot\Delta W=0\). Combining the amplitude and dilation terms, including their coefficients \(1/2\), gives \((1-d/4)G_R+\frac12(A_R+Y_R)\). Thus, in dimension \(d\),
\[
\boxed{
0=\frac12G_R'+\nu D_R+N_R+
 (1-\tfrac d4)G_R+
 T_R+\frac12(A_R+Y_R)+C_R+P_R.
}
\]
In three dimensions the enstrophy drift coefficient is exactly \(1/4\).

This identity is exact for every finite \(R\). It does not require \(W\in L^2\), and it retains every cutoff flux.

## 3. Period averaging

Suppose the profile is periodic up to a fixed orthogonal map:
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q^TQ=I.
\]
Because \(\eta_R\) is radial, \(G_R(s+S)=G_R(s)\). Averaging over one period therefore removes \(G_R'/2\), yielding
\[
0=\nu\overline{D_R}+\overline{N_R}
 +\frac14\overline{G_R}
 +\overline{T_R+\tfrac12(A_R+Y_R)+C_R+P_R}.
\]
Here \(\overline{F}=S^{-1}\int_0^S F(s)\,ds\). No spatial cutoff term has been discarded.

## 4. Conditions that make the critical-tail limit legitimate

The profile's critical velocity decay is of order \(|W(y)|\lesssim(1+|y|)^{-1}\), with \(|\nabla W(y)|\lesssim(1+|y|)^{-2}\). These two bounds alone do not control every term in the localized enstrophy identity. A sufficient stronger set of uniform-in-\(s\) bounds is
\[
|W|\le C\langle y\rangle^{-1},\quad
|\nabla W|\le C\langle y\rangle^{-2},\quad
|\nabla^2W|\le C\langle y\rangle^{-3},
\]
\[
|q|\le C\langle y\rangle^{-2},\qquad
|\nabla q|\le C\langle y\rangle^{-3},
\qquad \langle y\rangle=(1+|y|^2)^{1/2}.
\]
The profile equation then gives \(|\partial_sW|\le C\langle y\rangle^{-1}\): the dilation term \(y\cdot\nabla W\) is order \(|y|^{-1}\), while the nonlinear, pressure-gradient and viscous terms are order \(|y|^{-3}\).

On the annulus \(R\le |y|\le2R\), whose volume is \(O(R^3)\), the cutoff terms satisfy
\[
T_R=O(R^{-1}),\quad A_R=O(R^{-1}),\quad
Y_R=O(R^{-1}),\quad C_R=O(R^{-3}),\quad P_R=O(R^{-3}).
\]
For example, the two pieces of \(Y_R\) scale as
\[
R^3R^{-1}R R^{-2}R^{-2}=R^{-1},
\qquad R^3( R|\nabla\eta_R| )R^{-4}=R^{-1}.
\]
The pressure term scales as \(R^3R^{-2}R^{-1}R^{-3}=R^{-3}\). The same assumptions imply
\[
|\nabla W|^2\in L^1,\qquad
|\Delta W|^2\in L^1,\qquad
|\nabla W|^3\in L^1,
\]
with tails of orders \(O(R^{-1})\), \(O(R^{-3})\), and \(O(R^{-3})\), respectively.

Consequently, the cutoff terms vanish and the period-averaged identity converges to
\[
\boxed{
\overline{N(W)}
 =-\nu\overline{\|\Delta W\|_2^2}
  -\frac14\overline{\|\nabla W\|_2^2}.
}
\]
This extends the Schwartz-decay enstrophy balance to the borderline \(r^{-1}\) velocity class **provided** the additional second-derivative and pressure decay bounds hold. It does not require finite kinetic energy of the profile itself. It is distinct from the velocity-weighted cutoff energy identity in `CUTOFF_PROFILE_ENERGY_IDENTITY.md`: that energy test has a potentially \(O(R)\) dilation flux for an \(r^{-1}\) velocity tail, whereas the enstrophy cutoff corrections involve derivatives and are \(O(R^{-1})\) under the stronger derivative bounds here. The enstrophy limit does not license dropping the kinetic-energy flux.

The checked-in profile bounds in the paper must still be reconciled with these additional hypotheses. In particular, the displayed first-derivative decay alone does not imply the stated \(\nabla^2W\) or pressure bounds. The existing exact-rational script `research/check_enstrophy_critical_tail_boundary.py` checks the annular boundary and volume-integrability powers; `research/check_enstrophy_sobolev_threshold.py` checks the one-variable minimizer used in the lower bound.

## 5. A quantitative Sobolev lower bound for any such profile

Let
\[
G=\overline{\|\nabla W\|_2^2},\qquad
D=\overline{\|\Delta W\|_2^2}.
\]
For a universal matrix-valued Sobolev constant \(C_S\) on \(\mathbb R^3\),
\[
\|\nabla W\|_6\le C_S\|\nabla^2W\|_2
 =C_S\|\Delta W\|_2.
\]
The last equality is the whole-space Fourier/Plancherel identity
\(\sum_{i,j,k}\|\partial_j\partial_kW_i\|_2^2=\sum_i\|\Delta W_i\|_2^2\).
Interpolation and the pointwise cubic estimate give
\[
|N(W)|\le\|\nabla W\|_3^3
 \le C_S^{3/2}\|\nabla W\|_2^{3/2}
                  \|\Delta W\|_2^{3/2}.
\]
Hölder in the period variable and the averaged identity imply
\[
\nu D+\frac14G
 =-\overline{N(W)}
 \le\overline{|N(W)|}
 \le C_S^{3/2}G^{3/4}D^{3/4}.
\]
For a nonzero decaying profile, \(G>0\). If \(D=0\), each component of \(W\) is harmonic and decays at infinity, so \(W=0\); hence \(D>0\) as well. Setting \(x=D/G\) and squaring yields
\[
G\ge C_S^{-3}\frac{(\nu x+\frac14)^2}{x^{3/2}}.
\]
The derivative of the scalar factor is
\[
\frac{d}{dx}\left[(\nu x+\tfrac14)^2x^{-3/2}\right]
=\frac{(\nu x+\frac14)(4\nu x-3)}{8x^{5/2}},
\]
so its unique minimum occurs at \(x=3/(4\nu)\). Every profile satisfying the hypotheses must obey
\[
\boxed{
\overline{\|\nabla W\|_2^2}
 \ge C_S^{-3}\left(\frac{4\nu}{3}\right)^{3/2}.
}
\]
This is a necessary size threshold for candidate profiles, not a contradiction. A numerical candidate below the threshold would be incompatible with the assumed smoothness, decay and periodicity class. It constrains the period-mean \(\dot H^1\) energy of \(W\); it is distinct from the uniform-in-\(s\) strain \(L^2\) threshold in `STRAIN_ENERGY_LOWER_BOUND_FROM_PERIODIC_PROFILE.md`, which is obtained from the vorticity-form balance. The two bounds constrain different norms and should not be conflated.

## 6. What remains to be checked

1. Derive or verify the required \(\nabla^2W\) and pressure decay from the actual profile equation, paper hypotheses and certificate data.
2. Check the periodic-up-to-rotation relation and the radial-cutoff invariance for the exact profile convention.
3. Independently evaluate \(N(W)\), \(\|\Delta W\|_2^2\), and \(\|\nabla W\|_2^2\) with rigorous truncation and interval bounds.
4. Compare this finite-cutoff derivation with the formal theorem statements before attempting a Lean formalization.
5. Keep the result classified as a conditional necessary identity until the additional decay assumptions are established for the claimed profile.

**Conclusion:** the finite-radius identity identifies every boundary term in the enstrophy balance. Under explicit derivative and pressure decay assumptions it passes to the critical \(r^{-1}\) velocity-tail class, despite the profile not being in \(L^2\). The resulting negative-average-stretching condition and Sobolev lower bound give concrete falsification tests for proposed DSS profiles, but do not establish profile existence or Navier–Stokes blow-up.
