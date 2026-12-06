# Log-periodic far-field transport for a periodic Navier--Stokes profile

**Date:** 2026-12-05

**Status:** conditional asymptotic theorem from explicit pointwise profile bounds; does not establish that the log-periodic limit is constant.

## 1. Why a pure homogeneous tail is too strong

The earlier resonant-cubic notes assume a differentiated expansion beginning with
\[
W(s,r\theta)=r^{-1}A(\theta)+O(r^{-3}).
\]
The profile equation and the pointwise bounds do not immediately justify that the leading angular coefficient is independent of \(\log r\). The similarity drift has a characteristic direction coupling similarity time and log-radius. The natural leading variable is
\[
\tau=\log r,\qquad \xi=\tau-\frac{s}{2}.
\]

This note derives a log-periodic leading profile directly from the profile equation, full-period condition, and explicit decay bounds. It replaces the unsupported inference of a constant homogeneous tail with a weaker, justified conclusion.

## 2. Assumptions

Let \(W,q\) solve
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,
\qquad \nabla\cdot W=0.
\]
Assume the full-period identity
\[
W(s+S,y)=W(s,y),\qquad S>0,
\]
and uniform bounds for \(r=|y|\ge 1\):
\[
|W|\le M_0r^{-1},\quad
|\nabla W|\le M_1r^{-2},\quad
|\nabla^2W|\le M_2r^{-3},\quad
|\nabla q|\le M_3r^{-3}.
\]
The derivative norms may be any fixed Euclidean component norms; constants below absorb the dimension-dependent Laplacian factor. The pressure-gradient estimate is an explicit hypothesis here. Before applying the lemma to the certificate theorem, verify that Theorem 7.1 states this estimate; if it does not, derive it from the pressure Poisson equation and the theorem's decay/gauge conditions rather than silently assuming it.

Define
\[
U(s,\tau,\theta)=e^\tau W(s,e^\tau\theta),\qquad \theta\in S^2.
\]

## 3. The leading transport equation

Since \(W=r^{-1}U\),
\[
\frac12W+\frac12(y\cdot\nabla)W
=\frac12r^{-1}\partial_\tau U.
\]
The profile equation therefore gives
\[
\partial_sU+\frac12\partial_\tau U
=r\big(\Delta W-\nabla q-(W\cdot\nabla)W\big).
\]
The assumed bounds imply
\[
\left|\partial_sU+\frac12\partial_\tau U\right|
\le M r^{-2},
\qquad M=C_\Delta M_2+M_3+M_0M_1.
\]

Introduce the characteristic variable
\[
\widetilde U(s,\xi,\theta)=U(s,\xi+s/2,\theta).
\]
Then
\[
|\partial_s\widetilde U(s,\xi,\theta)|
\le M e^{-2\xi-s}.
\]
In particular, over one full period,
\[
|\widetilde U(S,\xi,\theta)-\widetilde U(0,\xi,\theta)|
\le M(1-e^{-S})e^{-2\xi}.
\]

## 4. A log-periodic angular limit

Let \(P=S/2\) and \(g(\xi,\theta)=U(0,\xi,\theta)\). Full-periodicity gives
\[
\widetilde U(S,\xi,\theta)
=U(S,\xi+S/2,\theta)
=U(0,\xi+P,\theta)
=g(\xi+P,\theta).
\]
Consequently,
\[
|g(\xi+P,\theta)-g(\xi,\theta)|
\le M(1-e^{-S})e^{-2\xi}.
\]
The increments along \(\xi+nP\) are summable. Hence the limit
\[
\Phi(\xi,\theta)=\lim_{n\to\infty}g(\xi+nP,\theta)
\]
exists uniformly in \(\theta\), is \(P\)-periodic, and satisfies
\[
|g(\xi,\theta)-\Phi(\xi,\theta)|\le M e^{-2\xi}.
\]
Integrating the characteristic equation from \(0\) to \(s\in[0,S]\) gives
\[
|\widetilde U(s,\xi,\theta)-\Phi(\xi,\theta)|
\le 2M e^{-2\xi}.
\]
Returning to \(r\) and \(s\),
\[
\boxed{
W(s,r\theta)
=r^{-1}\Phi\!\left(\log r-\frac{s}{2},\theta\right)
+O_S(r^{-3}).
}
\]
The error is uniform in \(\theta\) and in \(s\) modulo \(S\).

Thus the stated pointwise bounds and the profile equation give a log-periodic leading tail with an \(O(r^{-3})\) remainder. They do **not** show that \(\Phi\) is constant. The pure homogeneous ansatz \(r^{-1}A(\theta)\) is the special case \(\partial_\xi\Phi=0\).

## 5. Symmetries inherited by the limit

Any exact spatial symmetry
\[
W(s,Gy)=G W(s,y)
\]
passes to the uniform limit:
\[
\Phi(\xi,G\theta)=G\Phi(\xi,\theta).
\]
In particular, the certificate rotations about \(y_3\) and \(y_1\) constrain \(\Phi\) at every log-radius phase.

If the half-period relation is written in the convention
\[
W(s+S/2,y)=G\,W(s,G^{-1}y),
\qquad G=R_{y_3}(\pi/19),
\]
then the limit also obeys the screw relation
\[
\Phi(\xi-S/4,\theta)
=G\,\Phi(\xi,G^{-1}\theta).
\]
This relation couples a quarter-period shift in log-radius to the certificate's half-period rotation. The sign reverses if the paper uses the inverse push-forward convention.

## 6. The correct divergence constraint

For \(W=r^{-1}U(\tau,\theta)\), spherical divergence gives
\[
\nabla\cdot W
=r^{-2}\left(U_r+\partial_\tau U_r+
\operatorname{div}_{S^2}U_T\right).
\]
Passing to the log-periodic limit in the distributional sense yields
\[
\boxed{
\Phi_r+\partial_\xi\Phi_r+
\operatorname{div}_{S^2}\Phi_T=0.
}
\]
This differs from the homogeneous degree-\(-1\) constraint
\(A_r+\operatorname{div}_{S^2}A_T=0\). The latter is recovered only when \(\Phi\) is independent of \(\xi\).

## 7. What changes in the next pressure and cubic equations

If a pressure tail has the form \(q=r^{-2}Q(\xi,\theta)\), its scalar Laplacian is
\[
\Delta q
=r^{-4}\left(\partial_\xi^2-3\partial_\xi+
\Delta_{S^2}+2\right)Q.
\]
Likewise, the componentwise vector Laplacian of the leading velocity is
\[
\Delta(r^{-1}\Phi)
=r^{-3}\left(\partial_\xi^2-\partial_\xi+
\Delta_{S^2}^{\rm comp}\right)\Phi.
\]
The convection term also contains \(\partial_\xi\Phi\):
\[
(W\cdot\nabla)W
=r^{-3}\left[
\Phi_r(\partial_\xi\Phi-\Phi)
+(\Phi_T\cdot\nabla_{S^2})\Phi
\right].
\]
Therefore the pressure and cubic correction equations for a nonconstant \(\Phi\) are periodic angular/log-radius equations, not the constant-coefficient spherical equations in the preceding homogeneous-tail note.

The pressure Poisson equation becomes
\[
-\left(\partial_\xi^2-3\partial_\xi+\Delta_{S^2}+2\right)Q
=G_\Phi(\xi,\theta),
\]
where the source is computed from \(\Phi\) and \(\partial_\xi\Phi\). On a Fourier mode \(e^{i\omega_n\xi}Y_\ell\), the operator has eigenvalue
\[
\omega_n^2+3i\omega_n+\ell(\ell+1)-2.
\]
The only zero mode is \((n,\ell)=(0,1)\): if the eigenvalue vanishes, its imaginary part \(3\omega_n\) forces \(n=0\); then its real part factors as \(\ell(\ell+1)-2=(\ell-1)(\ell+2)\), which vanishes for nonnegative integer \(\ell\) exactly when \(\ell=1\). The two exact spatial symmetries eliminate every degree-one angular component, so the pressure is uniquely determined in the symmetry class once the periodic leading profile is known.

If differentiated convergence is available and
\[
W=r^{-1}\Phi(\xi,\theta)+r^{-3}\Psi(s,\xi,\theta)+o(r^{-3}),
\qquad q=r^{-2}Q(\xi,\theta)+o(r^{-2}),
\]
then the time derivative and similarity drift acting on \(r^{-3}\Psi(s,\xi)\) combine to \(r^{-3}(\partial_s\Psi-\Psi)\): the \(\partial_\xi\Psi\) terms cancel. The cubic correction equation is
\[
(\partial_s-1)\Psi=F_\Phi(\xi,\theta).
\]
The forcing is independent of \(s\). Full-periodicity of \(\Psi\) therefore eliminates the \(e^s\) homogeneous mode and gives the unique solution \(\Psi=-F_\Phi\), independent of \(s\). Explicitly,
\[
\Psi=N_\Phi+\nabla_{S^2}Q-(2Q-\partial_\xi Q)\theta
-\left(\partial_\xi^2-\partial_\xi+\Delta_{S^2}^{\rm comp}\right)\Phi,
\]
where
\[
N_\Phi=\Phi_r(\partial_\xi\Phi-\Phi)
+(\Phi_T\cdot\nabla_{S^2})\Phi.
\]
Its divergence constraint is
\[
-\Psi_r+\partial_\xi\Psi_r+\operatorname{div}_{S^2}\Psi_T=0.
\]
For \(\partial_\xi\Phi=0\), these formulas reduce to the homogeneous-tail equations in the preceding note. For a nonconstant log-periodic limit, they are the correct equations to investigate.

## 8. A bounds-only counterexample to a constant tail

Let \(\chi(r)\) be a smooth radial cutoff, zero near the origin and one for \(r\ge2\), and set
\[
V(x)=\chi(r)\sin(\log r)e_3,\qquad
W_{\rm test}=\nabla\times V.
\]
For \(r\ge2\),
\[
W_{\rm test}(x)=r^{-1}\cos(\log r)\,\theta\times e_3.
\]
It is divergence-free and satisfies
\[
|\nabla^kW_{\rm test}|\lesssim r^{-1-k},
\qquad k=0,1,2,
\]
but \(rW_{\rm test}(r\theta)\) has no limit as \(r\to\infty\). This field is **not** asserted to solve the profile equation. It demonstrates why the pointwise decay bounds alone cannot force a constant angular tail.

The profile equation plus full-periodicity upgrades this arbitrary bounded oscillation to the structured \(S/2\)-periodic limit \(\Phi(\log r-s/2,\theta)\) proved above.

## 9. Consequences for the previous resonant-cubic result

The symmetry-closure result for the constant coefficient \(A(\theta)\) remains valid as a special case. It must not be applied to the actual certificate profile until one proves
\[
\partial_\xi\Phi=0.
\]
The next research problem is to derive the nonlinear periodic equation and its solvability conditions for \(\Phi\), then determine whether nonzero log-radius Fourier modes are permitted or excluded.

No blow-up conclusion follows from this note. Its contribution is to replace an unjustified pure-power leading tail with a log-periodic asymptotic that follows from the stated profile equation and bounds.

## References

- Alpöge and Buckmaster, *Finite-time blow-up for the Navier--Stokes equations* (20 November 2026), §1.1 and Theorem 7.1.
- RESONANT_CUBIC_FAR_FIELD_EQUATION.md, for the constant-tail special case.
- RESONANT_CUBIC_PRESSURE_SYMMETRY_CLOSURE.md, for the symmetry elimination of the degree-one pressure dipole.
