# Global \(L^3\) endpoint escape from a uniform \(r^{-1}\) DSS tail

**Date:** 2026-12-05

**Status:** Conditional endpoint theorem. A uniform nonzero \(r^{-1}\) tail on a positive-measure angular patch forces logarithmic growth of the profile's local \(L^3\) norm. A global \(L^m\) transfer error with a sufficiently fast similarity-time rate then transfers that growth to the physical solution on a fixed ball. For the formal frequency realization's global \(L^6\) field map, the sufficient rate threshold is \(\kappa\ge1/4\). This does not construct the profile or establish smooth finite-energy matching.

## 1. Setup and hypotheses

Let \(v(s,y)\) be the velocity field read from a nonzero discretely self-similar profile orbit. Write
\[
\tau=1-t=e^{-s},\qquad
\mathcal D_\tau f(y)=\sqrt{\tau}\,f(\sqrt{\tau}\,y).
\]
Assume the profile dilation is represented by \(\mathcal D_\tau\) on velocity, so that the physical rescaled field is
\[
v_u(s,y)=\mathcal D_\tau u(1-\tau,y).
\]

Assume the following.

1. **Uniform \(r^{-1}\) tail.** There exist \(r_0>0\), \(a_0>0\), an angular set \(\Omega\subset S^2\) with positive surface measure, a phase window \(I_0=[s_0-\delta,s_0+\delta]\), and \(s_0-\delta\) sufficiently large, such that
\[
|v(s,r\omega)|\ge \frac{a_0}{r}
\qquad
(s\in I_0,\ r\ge r_0,\ \omega\in\Omega).
\tag{1}
\]
A sufficient expansion is \(v(s,r\omega)=r^{-1}a(s,\omega)+R(s,r,\omega)\), with \(|a(s,\omega)|\ge2a_0\) and \(|R(s,r,\omega)|\le a_0/r\), uniformly on the indicated phase/angular patch. If (1) is known on one fundamental window, DSS recurrence and rotation covariance propagate the same modulus bound to its recurring windows.

2. **Global transfer estimate.** For all sufficiently large \(s\),
\[
\|v_u(s)-v(s)\|_{L^m(\mathbb R^3)}
\le C e^{-\kappa s},
\qquad m\ge3,\quad \kappa>0.
\tag{2}
\]
In the concrete profile-space framework, this follows from the \(X\)-valued transfer estimate by applying the bounded global field-reading map \(V_\infty:X\to L^6(\mathbb R^3)\). Thus the directly available case is \(m=6\).

3. **Dilation covariance.** The physical and profile variables are related by the exact Navier–Stokes similarity dilation above. In particular, the \(L^3\) norm is invariant under this dilation.

The tail lower bound must be uniform over a phase window of positive width. A nonzero coefficient at one isolated phase is not enough without continuity and recurrence to produce such a window.

## 2. Logarithmic profile \(L^3\) growth

For any \(L>r_0\), polar integration and (1) give, for every \(s\in I_0\),
\[
\begin{aligned}
\|v(s)\|_{L^3(B_L)}^3
&\ge
\int_\Omega\int_{r_0}^{L}
\left(\frac{a_0}{r}\right)^3r^2\,dr\,d\omega\\
&=a_0^3|\Omega|\log(L/r_0).
\end{aligned}
\tag{3}
\]
Choose a fixed physical radius \(R_*>0\) and the expanding similarity radius
\[
L(s)=\frac{R_*}{\sqrt{\tau}}=R_*e^{s/2}.
\]
For all sufficiently large \(s\),
\[
\log(L(s)/r_0)
=\frac{s}{2}+\log(R_*/r_0)
\ge \frac{s}{4}.
\]
Consequently there is \(c_0>0\) such that
\[
\|v(s)\|_{L^3(B_{L(s)})}\ge c_0s^{1/3}
\tag{4}
\]
on every sufficiently late recurring phase window.

The logarithm is sharp for a \(1/r\) tail: the radial \(L^3\) integrand is \(r^{-1}\). For \(p>3\), the corresponding tail integral converges at infinity; for \(p<3\), it diverges by a power.

## 3. Transfer-error threshold

Let \(e(s)=v_u(s)-v(s)\). Since \(m\ge3\), finite-volume Hölder on \(B_{L(s)}\) gives
\[
\begin{aligned}
\|e(s)\|_{L^3(B_{L(s)})}
&\le |B_{L(s)}|^{1/3-1/m}\|e(s)\|_{L^m(\mathbb R^3)}\\
&\le C_m L(s)^{\,1-3/m}e^{-\kappa s}\\
&\le C_*e^{(\frac12(1-3/m)-\kappa)s}.
\end{aligned}
\tag{5}
\]
Therefore the transfer error is uniformly bounded on the expanding balls whenever
\[
\boxed{\kappa\ge \frac12\left(1-\frac3m\right).}
\tag{6}
\]
At equality it is \(O(1)\); above equality it decays. In particular, for the available global \(L^6\) field-reading map, the sufficient threshold is
\[
\boxed{\kappa\ge\frac14.}
\tag{7}
\]

Combining (4), (5), and the triangle inequality, if (6) holds then
\[
\|v_u(s)\|_{L^3(B_{L(s)})}
\ge c_0s^{1/3}-C_*
\ge \frac{c_0}{2}s^{1/3}
\tag{8}
\]
for all sufficiently large \(s\) in the recurring phase windows.

If \(\kappa<\frac12(1-3/m)\), estimate (5) alone permits the error to grow faster than the logarithmic profile lower bound. This does not show that the conclusion is false; it only means this transfer estimate is insufficient to prove it.

## 4. Return to fixed physical space

Because the Navier–Stokes velocity dilation has critical exponent zero in \(L^3\),
\[
\|u(1-\tau)\|_{L^3(B_{R_*})}
=
\|v_u(s)\|_{L^3(B_{L(s)})},
\qquad L(s)=R_*/\sqrt{\tau}.
\tag{9}
\]
Thus (8) yields
\[
\boxed{
\|u(t)\|_{L^3(B_{R_*})}
\ge c\left(\log\frac1{1-t}\right)^{1/3}
}
\tag{10}
\]
on infinitely many time intervals accumulating at \(t=1\). In particular,
\[
u\notin L^\infty((t_0,1);L^3(\mathbb R^3)).
\tag{11}
\]
This closes the \(p=3,q=\infty\) Serrin endpoint under the additional uniform \(1/r\)-tail and transfer-rate hypotheses. Together with the local DSS result for \(p>3\), it excludes the entire Serrin-admissible region for this conditional profile scenario.

## 5. Formal and analytic obligations

- The global \(L^6\) transfer estimate must be derived from the actual \(X\)-valued transfer theorem using the bounded map \(V_\infty\), not assumed from a local-ball estimate.
- The \(1/r\) lower bound must be uniform on a positive-measure angular patch and a phase interval; DSS rotation must preserve its modulus and angular measure.
- The similarity dilation identity must be checked with the same normalization as the formal profile-space action.
- The tail condition is not supplied by the current profile existence theorem or its missing numerical certificate.
- A \(1/r\) tail is not globally \(L^2\). This argument does not prove that the profile can be matched to smooth finite-energy initial data by cutoff or stable-manifold methods.
- No new Lean theorem is claimed. The accompanying exact-rational checker verifies only the scaling exponents and the transfer-rate threshold.

**Classification:** conditional \(L^3\)-endpoint obstruction. It is a rigorous consequence of a uniform nonzero \(1/r\) velocity tail and a global transfer error meeting (6), not an unconditional Navier–Stokes blow-up theorem.
