# Log-radius transport and period-averaged tail cancellation for DSS profiles

**Date:** 2026-12-05

**Status:** Conditional far-field reduction; not a profile-existence or blow-up theorem.

## 1. The correct far-field variable

For a three-dimensional backward self-similar profile, write
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume a relative-periodic recurrence
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad P>0.
\]
Set
\[
r=|y|,\qquad \theta=y/r,\qquad \tau=\log r,\qquad
F(s,\tau,\theta)=rW(s,r\theta),\qquad
\Pi(s,\tau,\theta)=r^2q(s,r\theta).
\]
The similarity drift has an exact cancellation:
\[
\frac12(y\cdot\nabla)W+\frac12W
=\frac{1}{2r}\partial_\tau F.
\]
Define the scale-invariant differential expressions
\[
\mathcal L F=r^3\Delta_y(r^{-1}F),\quad
\mathcal N(F)=r^3[(r^{-1}F)\cdot\nabla_y](r^{-1}F),\quad
\mathcal G\Pi=r^3\nabla_y(r^{-2}\Pi),
\]
where \(r=e^\tau\) and derivatives are taken in the physical variable \(y\). The profile equation is exactly
\[
\boxed{
\partial_sF+\frac12\partial_\tau F
=e^{-2\tau}\big(\nu\mathcal L F-\mathcal N(F)-\mathcal G\Pi\big).
}
\tag{1}
\]
This identifies transport in similarity time and logarithmic radius as the leading far-field dynamics.

Assume the rescaled remainder in parentheses in (1) is uniformly bounded for \(s\) in one period and \(\tau\geq\tau_0\). A sufficient set of pointwise bounds is
\[
W=O(r^{-1}),\quad \nabla W=O(r^{-2}),\quad
\nabla^2W=O(r^{-3}),\quad q=O(r^{-2}),\quad \nabla q=O(r^{-3}).
\]
Then
\[
\partial_sF+\frac12\partial_\tau F=O(e^{-2\tau}).
\tag{2}
\]

## 2. Log-periodic far-field modulation

The characteristics of the leading transport operator satisfy
\(\tau-s/2=\text{constant}\). Fix \(s_0\) and define
\[
G(\eta,\theta)=F(s_0,\eta+s_0/2,\theta).
\]
Integrating (2) along a characteristic over one bounded similarity-time period gives
\[
\boxed{
F(s,\tau,\theta)
=G(\tau-s/2,\theta)+O(e^{-2\tau}),
\qquad s_0\leq s\leq s_0+P.
}
\tag{3}
\]
The exact relative-periodic recurrence for \(F\), combined with (3), yields
\[
\boxed{
G(\eta-P/2,\theta)
=QG(\eta,Q^T\theta)+O(e^{-2\eta}).
}
\tag{4}
\]
Thus the natural leading far-field object is generally periodic in logarithmic radius, modulo a fixed rotation. A time-independent angular coefficient \(A(\theta)\) is only the special case in which this log-periodic modulation is constant.

Let
\[
m(\eta)=\int_{\mathbb S^2}|G(\eta,\theta)|^2\,d\theta.
\]
Orthogonality of \(Q\) and (4) imply
\[
m(\eta-P/2)=m(\eta)+O(e^{-2\eta}).
\tag{5}
\]
The leading angular energy is therefore asymptotically periodic in log radius with period \(P/2\).

## 3. Similarity-time averaging removes the leading log oscillation

Define the angular mass at fixed logarithmic radius and its similarity-time average:
\[
M(s,\tau)=\int_{\mathbb S^2}|F(s,\tau,\theta)|^2\,d\theta,
\qquad
\overline M(\tau)=\frac1P\int_{s_0}^{s_0+P}M(s,\tau)\,ds.
\]
Using (3),
\[
\overline M(\tau)
=\frac2P\int_{\tau-(s_0+P)/2}^{\tau-s_0/2}m(\eta)\,d\eta
+O(e^{-2\tau}).
\]
The integration interval has length \(P/2\). By (5), the derivative of its leading moving average is \(O(e^{-2\tau})\). Consequently there is a constant \(M_\infty\) such that
\[
\boxed{\overline M(\tau)=M_\infty+O(e^{-2\tau}).}
\tag{6}
\]
This does not require \(G\) to be constant in logarithmic radius. The similarity-time average covers one full log-period and removes the leading oscillation.

## 4. Consequence for the localized energy-dilation cancellation

For a radial cutoff \(\chi_R(y)=\chi(|y|/R)\), set
\[
E_R(s)=\int\chi_R^2|W|^2\,dy,\qquad
D_R(s)=\int|W|^2y\cdot\nabla(\chi_R^2)\,dy,
\]
and
\[
\\Phi_\\chi(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho).
\]
Spherical coordinates give
\[
\overline{E_R+D_R}
=\int_0^\infty\overline M(\log r)\\Phi_\\chi(r/R)\,dr.
\]
Since \(\int_0^\infty \\Phi_\\chi(\rho)\,d\rho=0\), the constant \(M_\infty\) cancels. Equation (6) makes
\(\overline M(\log r)-M_\infty=O(r^{-2})\) at infinity, which is integrable in \(r\). Smoothness of \(W\) controls the finite-radius part. Dominated convergence therefore gives the cutoff-independent limit
\[
\lim_{R\to\infty}\overline{E_R+D_R}
=\int_0^\infty\big(\overline M(\log r)-M_\infty\big)\,dr.
\]
Combining this with the period-averaged localized energy identity yields
\[
\boxed{
\lim_{R\to\infty}\overline{E_R+D_R}
=4\nu\,\overline{\|\nabla W\|_2^2}.
}
\tag{7}
\]
This extends the averaged energy-dilation cancellation to a log-periodically modulated \(r^{-1}\) tail, under the stated rescaled-remainder bound.

## 5. Relationship to the static-tail results

The earlier \(W=r^{-1}A+r^{-2}B+\cdots\) calculations are special asymptotic expansions of the log-radius representation. Equation (4) explains why a general DSS tail need not possess a single static angular coefficient: it may instead have a nonconstant log-periodic modulation. The period average, rather than pointwise convergence of \(rW\), is the natural object for the energy-dilation identity.

## 6. Limitations and next test

The key unverified assumption is boundedness of the rescaled remainder in (1). The known velocity and first-derivative decay bounds alone do not automatically give the required second-derivative and pressure-gradient estimates. The next task is to derive those estimates from the actual DSS profile equation or from the certified profile bounds, rather than assume them.

This note does not prove that the candidate profile has a log-periodic tail, construct such a profile, or establish finite-time blow-up. It gives a conditional far-field reduction and an energy identity that can be used to test that possibility.
