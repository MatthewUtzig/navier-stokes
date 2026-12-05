# Log-periodic far-field trace and renormalized energy balance

**Date:** 2026-12-05
**Status:** conditional theorem derived from the repository's PeriodicSimilarityProfileExists hypotheses. It is not a profile-existence or blow-up theorem.

## Main result

The pointwise decay bound \(W=O(r^{-1})\) does not imply a radius-independent angular coefficient. The profile equation and the two-derivative decay bounds instead give a more general tail:
\[
W(s,r\theta)=r^{-1}\Phi(\log r-s/2,\theta)+O(r^{-3}).
\]
Discrete self-similarity makes the angular mass of \(\Phi\) periodic in logarithmic radius. Although the leading cutoff energy-dilation term can oscillate at order \(R\) for a fixed similarity time, its average over one profile period is exactly zero. This yields a finite renormalized energy and an averaged energy identity without assuming a pure homogeneous \(r^{-1}A(\theta)\) tail.

## 1. Exact hypotheses being used

The source definition is lean/Breakdown/Defs.lean, predicate PeriodicSimilarityProfileExists. It supplies \(P>0\), a linear isometry \(R\), the similarity residual equation, incompressibility, the discrete equivariance
\[
W(s+P,y)=R\,W(s,R^{-1}y),
\]
and uniform bounds, for \(j=0,1,2\),
\[
|D^jW(s,y)|\leq \frac{C}{(1+|y|)^{j+1}},
\qquad
|\nabla q(s,y)|\leq \frac{C}{(1+|y|)^3}.
\]
In particular, for \(r=|y|\geq1\),
\[
W=O(r^{-1}),\quad \nabla W=O(r^{-2}),\quad
\Delta W=O(r^{-3}),\quad \nabla q=O(r^{-3}),
\]
uniformly in \(s\) and angle. The discrete equivariance is a separate hypothesis in PeriodicSimilarityProfileExists; it is not part of the smaller IsSimilarityProfile structure in Profile/StatementsSlice.lean.

## 2. Log-radius transport identity

Write \(y=r\theta\), \(\sigma=\log r\), and define
\[
F(s,\sigma,\theta)=rW(s,r\theta).
\]
Since \(W=r^{-1}F\),
\[
y\cdot\nabla W=r^{-1}(\partial_\sigma F-F).
\]
Therefore the two linear similarity terms combine exactly:
\[
\frac12W+\frac12(y\cdot\nabla W)
=\frac12r^{-1}\partial_\sigma F.
\]
Substituting into the unforced profile equation gives
\[
\partial_sF+\frac12\partial_\sigma F
=r\left[-(W\cdot\nabla)W-\nabla q+\Delta W\right].
\]
The right side is \(O(r^{-2})=O(e^{-2\sigma})\), because each term in brackets is \(O(r^{-3})\). Hence
\[
\boxed{\left|\partial_sF+\frac12\partial_\sigma F\right|
\leq C_1e^{-2\sigma}.}
\]

## 3. Characteristic limit and the \(r^{-3}\) remainder

Set
\[
\zeta=\sigma-\frac{s}{2},\qquad
G(s,\zeta,\theta)=F(s,\zeta+s/2,\theta).
\]
The chain rule and the transport estimate give
\[
|\partial_sG(s,\zeta,\theta)|
\leq C_1e^{-2\zeta-s}.
\]
For each fixed \((\zeta,\theta)\), this is integrable on every half-line \(s\geq s_0\). Thus the limit
\[
\Phi(\zeta,\theta)=\lim_{s\to\infty}G(s,\zeta,\theta)
\]
exists, and
\[
|G(s,\zeta,\theta)-\Phi(\zeta,\theta)|
\leq C_1e^{-2\zeta-s}.
\]
Now put \(\zeta=\log r-s/2\). Since \(G(s,\zeta,\theta)=F(s,\log r,\theta)\),
\[
F(s,\log r,\theta)
=\Phi(\log r-s/2,\theta)+O(r^{-2}).
\]
Consequently,
\[
\boxed{
W(s,r\theta)
=r^{-1}\Phi(\log r-s/2,\theta)+O(r^{-3}).
}
\]
The error is uniform in angle and for \(s\) in one period. The bound on \(W\) makes \(\Phi\) bounded. The first-derivative bounds make \(F\) uniformly Lipschitz in log radius and angle, so \(\Phi\) has corresponding weak first derivatives.

This is stronger than assuming a two-term power expansion: the leading coefficient is constructed from the profile equation, and it may depend on log radius.

## 4. Discrete self-similarity becomes log-periodicity

The equivariance of \(W\) implies
\[
F(s+P,\sigma,\theta)=R F(s,\sigma,R^{-1}\theta).
\]
In characteristic variables,
\[
G(s+P,\zeta,\theta)
=R G(s,\zeta+P/2,R^{-1}\theta).
\]
Taking \(s\to\infty\) gives
\[
\boxed{
\Phi(\zeta,\theta)
=R\Phi(\zeta+P/2,R^{-1}\theta).
}
\]
Define the angular mass
\[
M(\zeta)=\int_{\mathbb S^2}|\Phi(\zeta,\theta)|^2\,d\theta.
\]
Because \(R\) preserves vector norms and spherical measure,
\[
\boxed{M(\zeta+P/2)=M(\zeta).}
\]
Thus the scalar angular mass is periodic in log radius with period \(P/2\), even when the vector-valued trace is only periodic up to rotation.

## 5. Limiting incompressibility constraint

Write \(\Phi=\Phi_r\theta+\Phi_T\), with \(\Phi_T\) tangential. For \(W=r^{-1}F\), the divergence equation in spherical coordinates is
\[
\partial_\sigma F_r+F_r+\operatorname{div}_{\mathbb S^2}F_T=0.
\]
The uniform derivative bounds and the locally uniform characteristic limit allow passage to the limit in distributions. Hence
\[
\boxed{
\partial_\zeta\Phi_r+\Phi_r+
\operatorname{div}_{\mathbb S^2}\Phi_T=0.
}
\]
For a log-radius-independent trace this reduces to the familiar homogeneous constraint
\(A_r+\operatorname{div}_{\mathbb S^2}A_T=0\). The extra \(\partial_\zeta\Phi_r\) term must be retained for a genuinely log-periodic tail.

## 6. The order-\(R\) cutoff term is oscillatory but has zero period average

Let \(\chi_R(r)=\chi(r/R)\), where \(\chi=1\) on \([0,1]\), is supported in \([0,2]\), and is smooth. Set
\[
h(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho)
       =(\rho\chi(\rho)^2)'.
\]
Then
\[
\int_0^2h(\rho)\,d\rho
=[\rho\chi(\rho)^2]_0^2=0.
\]
For the localized energy and dilation terms
\[
E_R(s)=\int |W|^2\chi_R^2\,dy,\qquad
D_R(s)=\int |W|^2\,y\cdot\nabla(\chi_R^2)\,dy,
\]
spherical coordinates give
\[
E_R+D_R
=\int_{\mathbb S^2}\int_0^{2R}
r^2|W(s,r\theta)|^2h(r/R)\,dr\,d\theta.
\]
The characteristic expansion implies
\[
r^2|W(s,r\theta)|^2
=|\Phi(\log r-s/2,\theta)|^2+O(r^{-2}).
\]
The error is integrable in \(dr\) at infinity. The bounded core contributes \(O(1)\). Therefore
\[
E_R(s)+D_R(s)
=R\,K(\log R-s/2)+O(1),
\]
where
\[
K(L)=\int_{\mathbb S^2}\int_0^2
|\Phi(L+\log\rho,\theta)|^2h(\rho)\,d\rho\,d\theta
=\int_0^2M(L+\log\rho)h(\rho)\,d\rho.
\]
The function \(K\) is \(P/2\)-periodic. Its mean over one period is
\[
\begin{aligned}
\frac{2}{P}\int_0^{P/2}K(L)\,dL
&=\left(\frac{2}{P}\int_0^{P/2}M(L)\,dL\right)
  \int_0^2h(\rho)\,d\rho\\
&=0.
\end{aligned}
\]
Since \(s\mapsto\log R-s/2\) traverses exactly one log-period as \(s\) traverses a profile period,
\[
\boxed{
\frac1P\int_0^P R\,K(\log R-s/2)\,ds=0
}
\]
for every \(R>0\). The leading term need not vanish at a fixed \(s\); it is a log-periodic oscillation whose profile-period average vanishes.

## 7. Finite renormalized energy

Define
\[
\mathcal E_\Phi(s)=
\int_{\mathbb R^3}
\left[
|W(s,y)|^2
-|y|^{-2}|\Phi(\log|y|-s/2,\widehat y)|^2
\right]dy.
\]
At infinity, the characteristic expansion makes the integrand \(O(r^{-4})\), which is integrable in three dimensions. Near the origin, the subtracted term is \(O(r^{-2})\), also locally integrable in three dimensions. Thus \(\mathcal E_\Phi(s)\) is finite.

Subtract the log-periodic leading term in the formula for \(E_R+D_R\). Its period average is exactly zero by Section 6. The remaining radial density is integrable and \(h(r/R)\to1\) pointwise, with \(h\) uniformly bounded. Dominated convergence therefore gives
\[
\boxed{
\lim_{R\to\infty}\frac1P\int_0^P(E_R(s)+D_R(s))\,ds
=\frac1P\int_0^P\mathcal E_\Phi(s)\,ds.
}
\]
This replaces the pure-power finite-part subtraction by the actual log-periodic trace derived from the profile equation.

## 8. Averaged profile energy identity

Multiplying the similarity equation by \(W\chi_R^2\), integrating by parts, and using incompressibility gives
\[
\begin{aligned}
0={}&\frac12E_R'
-\frac14(E_R+D_R)
-\frac12\int |W|^2W\cdot\nabla(\chi_R^2)\,dy\\
&-\int qW\cdot\nabla(\chi_R^2)\,dy
+\int\chi_R^2|\nabla W|^2\,dy\\
&+2\int\chi_R W_i\,\partial_jW_i\,\partial_j\chi_R\,dy.
\end{aligned}
\]
The pressure-gradient bound implies that \(q(s,r\theta)\) approaches a spatially constant limit as \(r\to\infty\), with difference \(O(r^{-2})\). Fix the pressure gauge by subtracting that constant; it does not change the pressure flux because \(\int W\cdot\nabla(\chi_R^2)\,dy=0\). Thus \(q=O(r^{-2})\) in the cutoff annulus.

On \(R\leq r\leq2R\), the three boundary fluxes in the displayed identity are \(O(R^{-1})\):
\[
\int |W|^2W\cdot\nabla(\chi_R^2)=O(R^{-1}),\quad
\int qW\cdot\nabla(\chi_R^2)=O(R^{-1}),
\]
\[
\int \chi_R W_i\partial_jW_i\partial_j\chi_R=O(R^{-1}).
\]
Also, \(|\nabla W|^2=O(r^{-4})\) is integrable, so the localized dissipation converges to the full dissipation. Finally, \(E_R(s+P)=E_R(s)\), since the cutoff is radial and \(R\) is an isometry; hence the period average of \(E_R'\) is zero.

Average the identity over \(s\in[0,P]\), then let \(R\to\infty\). Section 7 gives the limit of \(E_R+D_R\), and all boundary fluxes vanish. The result is
\[
\boxed{
\frac1P\int_0^P\int_{\mathbb R^3}|\nabla W|^2\,dy\,ds
=
\frac{1}{4P}\int_0^P\mathcal E_\Phi(s)\,ds.
}
\]
In particular, every profile in this class must have nonnegative period-averaged renormalized energy. This is a necessary condition, not yet a contradiction: the renormalized energy has no established sign pointwise.

## 9. Mellin multiplier for the residual log-periodic oscillation

If
\[
M(L)=\sum_{n\in\mathbb Z}\widehat M_n e^{i\omega_nL},
\qquad \omega_n=\frac{4\pi n}{P},
\]
then the \(n\)-th Fourier mode of \(K\) is multiplied by
\[
\mathfrak m(\omega_n)
=\int_0^2\rho^{i\omega_n}h(\rho)\,d\rho
=-i\omega_n\int_0^2\rho^{i\omega_n}\chi(\rho)^2\,d\rho.
\]
The integration-by-parts boundary terms vanish because \(\rho\chi^2\) vanishes at both endpoints. In particular, \(\mathfrak m(0)=0\), while nonzero log-frequency modes may survive for a fixed cutoff. The period average removes the zero mode; it does not imply that \(K(L)\) vanishes pointwise.

This Mellin multiplier gives a concrete numerical and spectral diagnostic: evaluate it at the discrete frequencies \(4\pi n/P\) for the actual cutoff and profile period, then compare the surviving modes with the angular-mass spectrum.

## 10. Relation to the existing pure-power tail analysis

The conditional obstruction in PERIODIC_PROFILE_FAR_FIELD_MODE_OBSTRUCTION.md studies a tail with a radius-independent angular coefficient and a subleading pure power. That result remains valid under its stated expansion hypotheses. The present result is broader: it derives a possibly nonconstant log-radius trace directly from the periodic profile equation and the uniform derivative bounds.

If \(\Phi\) is independent of its log-radius variable, the leading cutoff term vanishes pointwise because \(\int h=0\), and the earlier pure-power analysis is recovered. If \(\Phi\) is not constant, the order-\(R\) term can oscillate with \(\log R-s/2\); it is the average over the discrete-similarity period, rather than its pointwise value, that cancels.

The cubic \(r^{-3}\) correction equation remains relevant in the constant-trace case. For a general \(\Phi\), the next-order equation must instead be derived around the log-periodic leading field.

## 11. Research consequences and next tests

1. Establish the exact characteristic trace \(\Phi\) from the claimed profile/certificate, rather than assuming a constant angular tail.
2. Compute or bound the Fourier coefficients of \(M(\zeta)\) and the Mellin multipliers \(\mathfrak m(4\pi n/P)\).
3. Determine whether the candidate profile's symmetries force \(M\) to be constant, or permit nontrivial log-periodic oscillations.
4. Derive the next \(O(r^{-3})\) coefficient equation with \(\Phi(\log r-s/2,\theta)\) as the leading field; do not reuse the stationary-\(A\) cubic equation without modification.
5. Seek a sign or coercive estimate for the period-averaged renormalized energy. The identity in Section 8 requires it to be nonnegative.
6. Reconcile this trace with the actual computer-assisted profile certificate and its boundary conditions.

## 12. Scope and limitations

- The argument is conditional on the exact periodic-profile hypotheses in PeriodicSimilarityProfileExists. It does not prove that such a profile exists.
- The log-periodic trace follows from the profile PDE, derivative decay, and discrete equivariance; it is not an additional ansatz.
- The divergence constraint is passed to the limit in distributions using the uniform derivative bounds.
- The renormalized energy is finite, but its sign is not determined by this calculation.
- The order-\(R\) cutoff term need not vanish at a fixed similarity time. Only its average over one profile period is proved to vanish.
- No finite-time blow-up theorem follows until the existence of the required profile and the localization/perturbation construction are independently established.

**Conclusion:** the natural far-field object for a discretely self-similar profile is a log-periodic trace \(\Phi(\log r-s/2,\theta)\), not necessarily a fixed angular field. The profile equation supplies an \(O(r^{-3})\) velocity remainder, and the cutoff energy-dilation oscillation cancels after period averaging. This produces a rigorous renormalized energy balance under the repository's formal profile hypotheses and identifies the Mellin spectrum as the next quantitative target.
