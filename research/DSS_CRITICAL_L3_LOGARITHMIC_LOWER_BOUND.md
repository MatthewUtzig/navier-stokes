# Quantitative critical-\(L^3\) tail lower bound from the DSS spherical trace

**Date:** 2026-12-05
**Status:** conditional theorem derived from the smooth periodic-profile energy and trace laws; not a profile-existence or blow-up theorem.

**Depends on:** `CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md` and `QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md`.

## 1. Hypotheses and previously established trace estimate

Let \(W(s,y)\) be a smooth unforced three-dimensional backward similarity profile, periodic in \(s\) with period \(P>0\) up to an orthogonal isometry. Assume the uniform bounds
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2},\qquad
|\nabla q(s,y)|\le C_q(1+|y|)^{-3}.
\]
Let
\[
E(R)=\int_0^P\int_{B_R}|W|^2\,dy\,ds,\qquad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2\,dy\,ds,
\]
and
\[
S(R)=\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds.
\]
The period-averaged radial energy identity gives a finite limit
\[
L=\lim_{R\to\infty}\frac{E(R)}R.
\]
The corrected finite-part identity alone proves only \(L\ge0\). The zero-trace global-energy ODE theorem, together with the exact relative-DSS point-singularity sequence in Section 8 of `DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md`, now proves \(L>0\) for every nonzero profile satisfying the same strong hypotheses: if \(L=0\), the reconstructed solution continues regularly, while any nonzero relative-DSS profile has pointwise amplitude growing like \(e^{s/2}\) along a sequence approaching \((T,x_0)\). Thus the positive-\(L\) input below is no longer an independent assumption for that profile class.

The quantitative spherical-trace estimate gives
\[
|S(R)-L|\le \frac{C_{\rm tr}}{R^2},\qquad R\ge1,
\]
where one admissible constant is
\[
\begin{aligned}
C_G&=4\pi P C_\nabla^2,\\
C_{q,*}&=(\pi+\tfrac12)C_q,\\
C_{\mathcal R}
&=8\pi P C_W^3+16\pi P C_W C_{q,*}
  +16\pi\nu P C_W C_\nabla,\\
C_{\rm tr}&=6\nu C_G+\tfrac32 C_{\mathcal R}.
\end{aligned}
\]
Consequently, with
\[
R_*=\max\left(1,\sqrt{\frac{2C_{\rm tr}}L}\right),
\]
we have the every-sphere lower bound
\[
\boxed{S(R)\ge L/2\quad\text{for every }R\ge R_*.}
\]

## 2. A period-averaged critical-\(L^3\) lower bound

Define the angular-period moments
\[
M_p(R)=\int_0^P\int_{\mathbb S^2}
 |W(s,R\theta)|^p\,d\theta\,ds.
\]
Since \(dS=R^2d\theta\),
\[
M_2(R)=\frac{S(R)}{R^2}\ge \frac{L}{2R^2},
\qquad R\ge R_*.
\]
The measure of \([0,P]\times\mathbb S^2\) is \(4\pi P\). Hölder's inequality on this finite-measure space gives
\[
\left(\int |W|^2\right)^{3/2}
\le (4\pi P)^{1/2}\int |W|^3.
\]
Therefore
\[
\begin{aligned}
M_3(R)
&\ge \frac{M_2(R)^{3/2}}{\sqrt{4\pi P}}\\
&\ge \frac{L^{3/2}}{2^{3/2}\sqrt{4\pi P}}\,R^{-3}\\
&=\frac{L^{3/2}}{4\sqrt{2\pi P}}\,R^{-3}.
\end{aligned}
\]
Set
\[
K_{P,L}:=\frac{L^{3/2}}{4\sqrt{2\pi P}},
\qquad K_{P,L}^2=\frac{L^3}{32\pi P}.
\]
Using spherical coordinates and integrating the every-sphere estimate yields the main result:
\[
\boxed{
\int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
\ge K_{P,L}\log\frac{R}{R_*},
\qquad R\ge R_*.
}
\]
In particular,
\[
\int_0^P\|W(s)\|_{L^3(\mathbb R^3)}^3\,ds=\infty,
\qquad
\operatorname*{ess\,sup}_{s\in[0,P]}\|W(s)\|_{L^3}=\infty.
\]
The second conclusion follows because a finite essential supremum would make the period integral finite. This lower bound is conditional on a nonzero profile satisfying the strong hypotheses. Strict positivity \(L>0\) now follows from the zero-trace global-energy ODE and the nonzero relative-DSS point-singularity argument in \`DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md\`; the radial finite-part identity alone still provides only \(L\ge0\).

This is a quantitative critical-tail obstruction obtained **without** assuming a pointwise asymptotic coefficient \(A(s,\theta)\), a uniform-in-\(s\) lower bound on a sphere, or a far-field expansion. It uses the period-averaged energy identity, the every-sphere trace estimate, and finite-measure Hölder only.

## 3. Relation to the endpoint regularity criterion

For an exact backward-DSS physical solution
\[
u(t,x)=(T-t)^{-1/2}
W\!\left(s(t),\frac{x-x_0}{\sqrt{T-t}}\right),
\]
the critical norm is scale invariant:
\[
\|u(t)\|_{L^3_x}^3=\|W(s(t))\|_{L^3_y}^3.
\]
For a nonzero profile satisfying the strong hypotheses, the derived \(L>0\) implies that the profile cannot supply a uniform \(L^\infty_sL^3_y\) bound. This is consistent with the Escauriaza–Seregin–Šverák endpoint criterion: the profile necessarily lies outside the critical class that would preclude a singularity.

This is not a contradiction to the proposed construction. The profile already has infinite kinetic energy, since \(E(R)\sim LR\); the construction uses finite-radius localization to obtain finite-energy initial data. The new estimate shows that the profile's critical \(L^3\) mass also diverges, at least logarithmically after averaging over one similarity period.

The estimate is profile-level. It does **not** automatically transfer through the nonlinear \(\dot H^1\) perturbation used to obtain a localized physical solution: \(\dot H^1(\mathbb R^3)\hookrightarrow L^6\) does not control \(L^3\) on all of space. A separate same-time critical-norm comparison would be needed for such a transfer.

## 4. Certificate-ready radius and coefficient

The trace estimate supplies an explicit sufficient radius
\[
R_*^2\ge \max\left(1,\frac{2C_{\rm tr}}L\right).
\]
The logarithmic lower-bound coefficient is determined by \(L\) and the similarity period \(P\):
\[
K_{P,L}^2=\frac{L^3}{32\pi P}.
\]
The analytic zero-trace argument establishes strict positivity \(L>0\) for nonzero profiles satisfying the strong hypotheses, but it does not give a quantitative numerical lower bound. A numerical certificate or independent interval enclosure must still provide a certified positive lower bound for \(L\), together with the constants in the strong-profile estimates. Once those inputs are available, outward-rounded interval arithmetic can certify \(R_*\) and \(K_{P,L}\).

For a rational-only conservative radius calculation, use \(\pi<22/7\) and
\[
C_{q,*}<\frac{51}{14}C_q.
\]
The companion checker verifies this rational constant propagation and the squared Hölder inequality on finite rational samples. It does not replace the analytic proof or certify the profile hypotheses.

## 5. Scope and limitations

1. The result is conditional on the smooth periodic-profile bounds and the radial energy/trace identities cited above.
2. It proves a period-integrated \(L^3\) lower bound. It does not prove that every fixed similarity phase has infinite spatial \(L^3\) norm.
3. It does not prove existence of the profile, reproduce the missing Alpöge–Buckmaster certificate, or verify the weak-to-strong profile upgrade.
4. It does not transfer the profile's \(L^3\) divergence to the localized nonlinear solution without an additional estimate.
5. It is a necessary-condition and certificate-design result, not a Navier–Stokes blow-up proof.

**Research consequence:** any nonzero profile satisfying the strong-profile hypotheses must have a logarithmically divergent period-averaged critical \(L^3\) tail. This gives a quantitative check on the endpoint class and a new scalar observable to include in an independent profile-certificate audit.
