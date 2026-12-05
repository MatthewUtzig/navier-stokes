# Log-periodic far-field trace of a smooth DSS Navier–Stokes profile

**Status:** Conditional theorem derived from the smooth-profile hypotheses in `lean/Challenge.lean`.  
**Purpose:** Identify the generic far-field asymptotic without assuming a fixed homogeneous coefficient \(A(s,\theta)\) or a subleading power expansion.

## 1. Profile hypotheses

Let \(\nu>0\), \(P>0\), and \(Q\in O(3)\). Suppose smooth \(W,q\) solve
\[
\partial_s W+\tfrac12(y\cdot\nabla)W+\tfrac12W
 +(W\cdot\nabla)W+\nabla q-\nu\Delta W=0,
\qquad \nabla\cdot W=0,
\]
and satisfy relative periodicity
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume, uniformly in \(s\) and for \(r=|y|\ge r_0\),
\[
|D_y^jW(s,y)|\le C_j r^{-1-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C_qr^{-3}.
\]
These are the smooth-profile decay bounds used in the current formal profile interface. The argument below uses only these bounds and the profile equation; it does not assume a pre-existing asymptotic expansion at infinity.

## 2. Log-radial equation

Write \(y=r\theta\), \(\rho=\log r\), and
\[
Z(s,\rho,\theta)=rW(s,r\theta).
\]
Componentwise,
\[
r^3\Delta W=(\partial_\rho^2-\partial_\rho+\Delta_{S^2})Z.
\]
Also \(r^3(W\cdot\nabla)W\) is uniformly bounded. The profile bounds give uniform bounds on
\[
Z,\ \partial_\rho Z,\ \partial_\rho^2 Z,\
\nabla_{S^2}Z,\ \Delta_{S^2}Z.
\]
The pressure contribution \(r^3\nabla q\) is bounded by hypothesis.

Consequently the profile equation is exactly
\[
\left(\partial_s+\tfrac12\partial_\rho\right)Z
=e^{-2\rho}\mathcal F(s,\rho,\theta),
\qquad \|\mathcal F\|_{L^\infty}\le C.
\]
Here
\[
\mathcal F=\nu(\partial_\rho^2-\partial_\rho+\Delta_{S^2})Z
-r^3(W\cdot\nabla)W-r^3\nabla q.
\]
The sign convention for \(\mathcal F\) is immaterial; its uniform bound is the key estimate.

## 3. Characteristic limit

For fixed \(\sigma\in\mathbb R\), define
\[
\Phi_\rho(\sigma,\theta)
=Z(\sigma+2\rho,\rho,\theta).
\]
The chain rule and the log-radial equation give
\[
\partial_\rho\Phi_\rho
=2\left(\partial_s+\tfrac12\partial_\rho\right)Z
=2e^{-2\rho}\mathcal F(\sigma+2\rho,\rho,\theta).
\]
Thus, for \(\rho_2\ge\rho_1\ge\log r_0\),
\[
|\Phi_{\rho_2}-\Phi_{\rho_1}|
\le 2C\int_{\rho_1}^{\rho_2}e^{-2a}\,da
\le Ce^{-2\rho_1}.
\]
The family is uniformly Cauchy in \((\sigma,\theta)\). There is a bounded profile
\(B(\sigma,\theta)\) such that
\[
\boxed{
Z(s,\rho,\theta)=B(s-2\rho,\theta)+O(e^{-2\rho}).
}
\]
Equivalently,
\[
\boxed{
W(s,r\theta)=r^{-1}B(s-2\log r,\theta)+O(r^{-3}).
}
\]
The error is uniform in \(s\) and \(\theta\). Moreover, the equation implies
\(|\partial_s Z|\le C\) for large \(\rho\), while \(|\nabla_{S^2}Z|\le C\);
hence \(B\) is Lipschitz in its phase and angular variables.

This is a log-periodic leading tail. It is more general than
\(r^{-1}A(s,\theta)\): the coefficient may depend on the characteristic
variable \(s-2\log r\).

## 4. Relative periodicity

The relative-periodicity condition gives
\[
Z(s+P,\rho,\theta)=QZ(s,\rho,Q^{-1}\theta).
\]
Passing to the uniform characteristic limit yields
\[
\boxed{
B(\sigma+P,\theta)=QB(\sigma,Q^{-1}\theta).
}
\]
In particular, for \(k=2,3\),
\[
g_k(\sigma):=\int_{S^2}|B(\sigma,\theta)|^k\,d\theta
\]
is \(P\)-periodic. This follows from orthogonality of \(Q\) and invariance
of spherical measure.

## 5. Physical-space blowup trace

Let \(\tau=T-t\), \(s=-\log\tau+s_0\), and reconstruct the exact profile solution
\[
u_*(t,x)=\tau^{-1/2}W\!\left(s,\frac{x}{\sqrt\tau}\right).
\]
For \(x=r_x\theta\ne0\), set
\[
\rho=\log\left(\frac{r_x}{\sqrt\tau}\right)
=\log r_x+\tfrac12s-\tfrac12s_0.
\]
The characteristic phase is \(s-2\rho=s_0-2\log r_x\). Therefore
\[
\boxed{
u_*(t,x)=U_\infty(x)+O(\tau r_x^{-3}),
\qquad
U_\infty(x)=r_x^{-1}B(s_0-2\log r_x,\theta).
}
\]
The estimate is uniform on every compact annulus away from the origin.
Thus the reconstructed DSS solution has a time-independent, log-periodic
physical-space trace as \(t\uparrow T\), with locally uniform convergence
on \(\mathbb R^3\setminus\{0\}\).

Since each \(u_*(t)\) is divergence-free, local uniform convergence implies
\[
\nabla\cdot U_\infty=0
\quad\text{in distributions on }\mathbb R^3\setminus\{0\}.
\]
The twisted periodicity of \(B\) also gives the discrete scaling law
\[
\boxed{
U_\infty(e^{P/2}Q^{-1}x)
=e^{-P/2}Q^{-1}U_\infty(x).
}
\]
No claim is made that \(U_\infty\) is a steady Navier–Stokes solution.

## 6. Identification of the spherical trace

Define
\[
S(r)=\int_0^P\int_{S^2}|Z(s,\log r,\theta)|^2\,d\theta\,ds.
\]
The characteristic asymptotic and boundedness of \(B,Z\) imply
\[
S(r)=\int_0^P g_2(s-2\log r)\,ds+O(r^{-2}).
\]
Because \(g_2\) is \(P\)-periodic, the integral over an interval of length
\(P\) is independent of its starting point. Hence
\[
\boxed{
S(r)=L_B+O(r^{-2}),\qquad
L_B=\int_0^P\int_{S^2}|B(\sigma,\theta)|^2\,d\theta\,d\sigma.
}
\]
The already established radial finite-part identity gives
\(S(r)=L+O(r^{-1})\), and its rigidity argument gives \(L>0\) for every
nonzero profile. Comparing the two limits yields
\[
\boxed{L_B=L>0.}
\]
Therefore the log-periodic far-field coefficient \(B\) is nonzero.

## 7. Critical \(L^3\) signature

Let
\[
c_3=\frac1P\int_0^P\int_{S^2}|B(\sigma,\theta)|^3\,d\theta\,d\sigma.
\]
Since \(B\) is bounded and \(L_B>0\), \(c_3>0\). In polar coordinates,
\[
\int_{1<|x|<R}|U_\infty(x)|^3\,dx
=\frac12\int_{-2\log R}^{0}g_3(\sigma)\,d\sigma
=c_3\log R+O(1).
\]
Thus the physical trace has the expected logarithmic critical \(L^3\)
divergence. This identifies the positive spherical trace with a concrete
nonzero log-periodic far-field profile.

## 8. Weak-\(L^3\) classification of the physical trace

Boundedness of \(B\) gives \(|U_\infty(x)|\le C|x|^{-1}\). Hence
\[
|\{x:|U_\infty(x)|>\lambda\}|
\le |\{x:|x|<C/\lambda\}|
\le C'\lambda^{-3},
\]
so \(U_\infty\in L^{3,\infty}(\mathbb R^3)\). Since \(c_3>0\) and
\[
\int_{1<|x|<R}|U_\infty(x)|^3\,dx
=c_3\log R+O(1),
\]
the trace is not in strong \(L^3\). The same log divergence occurs toward
the origin. Thus the physical trace has the critical borderline class
\[
\boxed{U_\infty\in L^{3,\infty}\setminus L^3.}
\]
This is a structural description of the exact profile trace, not a
standalone proof of smooth-data blowup.

## 9. Relation to the fixed homogeneous-tail lemma

The result \(W=r^{-1}A(s,\theta)+O(r^{-1-\delta})\) is a special case,
not the generic conclusion of the profile equation. The characteristic
limit instead permits \(B=B(s-2\log r,\theta)\). A proof that assumes a
fixed \(A\) must therefore justify the absence of this log-radial phase.
The present theorem supplies the more general asymptotic directly from
the smooth-profile bounds.

## 10. Scope and remaining gaps

This result:
- derives a uniform \(O(r^{-3})\) far-field error from the smooth-profile
  equation and its stated decay bounds;
- identifies a nonzero, divergence-free, discretely self-similar physical
  trace away from the blowup point;
- identifies the positive radial trace constant with \(\|B\|_{L^2([0,P]\times S^2)}^2\).

It does **not** establish existence of the profile, verify the numerical
certificate, or prove the finite-energy smooth-data localization. Those
remain separate proof obligations. The result concerns the exact DSS
profile reconstruction, not automatically the localized perturbative
solution.

## References within this repository

- `lean/Challenge.lean`: smooth relative-periodic profile interface.
- `research/CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md`: radial finite-part
  identity and positivity of \(L\).
- `research/QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md`: all-large-radius
  spherical trace asymptotic.
- `research/DSS_TAIL_TO_LAPLACIAN_L2_WITHOUT_TIME_DERIVATIVE_ASSUMPTION.md`:
  fixed homogeneous leading-tail route; its stronger tail hypothesis is
  not assumed here.
