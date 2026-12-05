# Uniform H1 resolvent bound for periodic skew-adjoint monodromy

Date: 2026-12-05

Status: exact finite-dimensional periodic ODE estimate for a bounded measurable skew-adjoint generator. Its use in a DSS profile is conditional on deriving the coefficient equation and co-moving frame from the PDE. This is not a profile-existence or blow-up theorem.

## Setup

Let \(S>0\), \(\lambda\in\mathbb R\), and
\[
K\in L^\infty_{\mathrm{per}}((0,S);\mathbb C^{n\times n}),
\qquad K(s)^*=-K(s)\quad\text{for a.e. }s.
\]
Let \(F\in L^2(0,S;\mathbb C^n)\), and consider
\[
c'(s)+(\lambda I+K(s))c(s)=F(s),
\qquad c(S)=c(0).
\]
Let \(U\) solve
\[
U'=-KU,\qquad U(0)=I,
\]
and set \(M=U(S)\). Since \(K\) is skew-Hermitian, \(U(s)\) and \(M\) are unitary.

Define
\[
G=\int_0^S e^{\lambda t}U(t)^*F(t)\,dt,
\qquad r=e^{-\lambda S}>0.
\]
Variation of constants gives the exact boundary equation
\[
(I-rM)c(0)=rMG. \tag{1}
\]

## The nonresonant case: \(\lambda\ne0\)

Define the monodromy gap
\[
\delta_\lambda(M)=\sigma_{\min}(I-rM)>0.
\]
For every unitary \(M\) and positive \(r\),
\[
(I-rM)^*(I-rM)
=(1-r)^2I+r(I-M)^*(I-M).
\]
Consequently
\[
\delta_\lambda(M)\ge |1-r|>0.
\]
The exact gap \(\delta_\lambda(M)\) can be larger than the universal lower bound when \(M\) has no fixed vector.

**Theorem.** There is a unique periodic solution, and with
\[
K_*=\operatorname*{ess\,sup}_{0<s<S}\|K(s)\|_{\mathrm{op}},
\]
it satisfies
\[
\|c\|_{L^\infty(0,S)}
\le
\sqrt S\,e^{|\lambda|S}
\left(1+\frac{r}{\delta_\lambda(M)}\right)
\|F\|_{L^2(0,S)}
\]
and
\[
\boxed{
\|c\|_{H^1(0,S)}
\le
\left[
1+(1+|\lambda|+K_*)S e^{|\lambda|S}
\left(1+\frac{r}{\delta_\lambda(M)}\right)
\right]\|F\|_{L^2(0,S)}.
}
\]
Replacing \(\delta_\lambda(M)\) by \(|1-r|\) gives a bound uniform over all unitary monodromies.

**Proof.** Cauchy–Schwarz and unitarity imply
\[
\|G\|\le e^{\max(\lambda,0)S}\sqrt S\,\|F\|_2.
\]
Equation (1) gives
\[
\|c(0)\|\le r\,\delta_\lambda(M)^{-1}\|G\|.
\]
For \(0\le s\le S\),
\[
c(s)=e^{-\lambda s}U(s)
\left(c(0)+\int_0^s e^{\lambda t}U(t)^*F(t)\,dt\right).
\]
Using unitarity and Cauchy–Schwarz yields the stated \(L^\infty\) estimate. Hence
\[
\|c\|_2\le S e^{|\lambda|S}
\left(1+\frac r{\delta_\lambda(M)}\right)\|F\|_2.
\]
Finally, the differential equation gives
\[
\|c'\|_2\le \|F\|_2+(|\lambda|+K_*)\|c\|_2.
\]
The triangle inequality for the \(H^1\) norm proves the result.

## The resonant case: \(\lambda=0\)

Let
\[
E=\operatorname{Fix}(M)=\ker(I-M).
\]
Equation (1) is solvable exactly when
\[
P_EG=0,
\]
where \(P_E\) is orthogonal projection onto \(E\). This follows because \(M\) is unitary and
\[
\operatorname{Ran}(I-M)=E^\perp.
\]

On \(E^\perp\), define
\[
\gamma(M)=
\sigma_{\min}\big((I-M)|_{E^\perp}\big)>0
\]
when \(E^\perp\ne\{0\}\). If \(E^\perp=\{0\}\), use the convention \(\gamma(M)^{-1}=0\).

There is a unique representative satisfying the gauge
\[
P_Ec(0)=0.
\]
It obeys
\[
\|c\|_{L^\infty(0,S)}
\le \sqrt S\,(1+\gamma(M)^{-1})\|F\|_2
\]
and
\[
\boxed{
\|c\|_{H^1(0,S)}
\le
\left[1+(1+K_*)S(1+\gamma(M)^{-1})\right]\|F\|_2.
}
\]
All other periodic solutions differ from this representative by \(U(s)v\), where \(v\in E\). Thus the resonant freedom is exactly the monodromy fixed space, not an instantaneous eigenspace of \(K(s)\).

The proof is the same variation-of-constants estimate, using
\[
\|c(0)\|\le\gamma(M)^{-1}\|G\|
\le\gamma(M)^{-1}\sqrt S\,\|F\|_2
\]
on the chosen gauge.

## DSS relevance and limits

For a relative-periodic DSS expansion with a time-dependent co-moving skew-adjoint generator, this gives a full periodic \(H^1\) coefficient bound, not only a bound on the initial coefficient. It also identifies the exact resonant subspace through the one-period monodromy.

A PDE application still has to derive \(K(s)\), the coefficient equation, periodicity, and the pressure/remainder estimates from an actual candidate profile. In particular, the estimate does not prove that a DSS expansion exists or that its coefficients satisfy the required ODE.

## Reproducibility

Run python3 -B research/check_dss_periodic_monodromy_h1_resolvent.py.

The exact-rational checker verifies the unitary monodromy gap identity, the nonresonant boundary solve and universal gap bound, and the resonant compatibility/gauge solve on a noncommuting three-dimensional rotation example. It checks finite-dimensional algebra only; the continuous \(H^1\) estimate is proved above by variation of constants and Cauchy–Schwarz.
