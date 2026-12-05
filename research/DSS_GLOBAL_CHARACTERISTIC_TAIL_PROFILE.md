# Global characteristic limit for discretely self-similar Navier–Stokes tails

**Date:** 2026-12-05
**Status:** Conditional far-field theorem; not a profile-existence or blow-up theorem.

## 1. Setup and uniform residual hypothesis

Consider a smooth solution of the backward profile equation in three dimensions,
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with relative-periodic recurrence
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad P>0.
\]

For \(r=|y|\), \(\theta=y/r\), and \(\tau=\log r\), define
\[
F(s,\tau,\theta)=rW(s,r\theta).
\]
Assume, uniformly in \(s\) and \(\theta\) for \(r\ge R_0\),
\[
|W|\le Cr^{-1},\quad |\nabla W|\le Cr^{-2},\quad
|D^2W|\le Cr^{-3},\quad |\nabla q|\le Cr^{-3}.
\tag{1}
\]
The pressure itself need not be bounded by \(Cr^{-2}\); only its gradient enters the transport equation.

The similarity drift has the exact cancellation
\[
r\left(\frac12(y\cdot\nabla)W+\frac12W\right)
=\frac12\partial_\tau F.
\]
Multiplying the profile equation by \(r\) therefore gives
\[
\boxed{
\left(\partial_s+\frac12\partial_\tau\right)F
=e^{-2\tau}\mathcal R(s,\tau,\theta),
}
\tag{2}
\]
where
\[
\mathcal R
=r^3\left(\nu\Delta W-(W\cdot\nabla)W-\nabla q\right)(s,r\theta).
\]
The bounds (1) imply \(|\mathcal R|\le C_0\). This is the only PDE input used below.

## 2. A genuine limit along characteristics

For fixed \(\eta\) and \(\theta\), put
\[
H(s,\eta,\theta)=F(s,\eta+s/2,\theta).
\]
Along a characteristic of the transport operator,
\[
\partial_s H
=e^{-2(\eta+s/2)}
\mathcal R(s,\eta+s/2,\theta),
\qquad
|\partial_sH|\le C_0e^{-2\eta-s}.
\]
The right side is integrable as \(s\to\infty\). Consequently the limit
\[
\boxed{
B(\eta,\theta)=\lim_{s\to\infty}
F(s,\eta+s/2,\theta)
}
\tag{3}
\]
exists. The convergence is uniform in \(\theta\) and locally uniform in \(\eta\). Integrating the derivative estimate from \(s\) to infinity gives
\[
|H(s,\eta,\theta)-B(\eta,\theta)|
\le C_0e^{-2\eta-s}.
\]
Since \(\tau=\eta+s/2\), this is the uniform far-field expansion
\[
\boxed{
F(s,\tau,\theta)
=B(\tau-s/2,\theta)+O(e^{-2\tau}).
}
\tag{4}
\]
Unlike a one-period comparison with a fixed initial phase, (4) holds for every phase \(s\) once \(r\ge R_0\). It identifies an actual limiting tail profile, not merely an approximate recurrence.

## 3. Exact rotation-twisted log periodicity

The recurrence for \(W\) gives
\[
F(s+P,\tau,\theta)=QF(s,\tau,Q^T\theta).
\]
Apply this identity inside the limit (3):
\[
\begin{aligned}
B(\eta,\theta)
&=\lim_{s\to\infty}F(s+P,\eta+(s+P)/2,\theta)\\
&=Q\lim_{s\to\infty}F(s,\eta+P/2+s/2,Q^T\theta)\\
&=QB(\eta+P/2,Q^T\theta).
\end{aligned}
\]
Thus
\[
\boxed{
B(\eta-P/2,\theta)=QB(\eta,Q^T\theta).
}
\tag{5}
\]
For every \(p\ge1\), the spherical moment
\[
b_p(\eta)=\int_{\mathbb S^2}|B(\eta,\theta)|^p\,d\theta
\]
is exactly \(P/2\)-periodic. The vector tail may rotate and oscillate in logarithmic radius; its spherical moments are periodic without an error term.

## 4. Exact phase-averaged moment asymptotics

For \(p\ge2\), define
\[
M_p(\tau)=\int_0^P\int_{\mathbb S^2}
|F(s,\tau,\theta)|^p\,d\theta\,ds,
\qquad
C_p=2\int_0^{P/2}b_p(\eta)\,d\eta.
\]
The uniform bound on \(F\) and \(B\), together with (4), gives
\[
M_p(\tau)
=\int_0^P b_p(\tau-s/2)\,ds+O(e^{-2\tau}).
\]
Changing variables in the integral and using the exact period \(P/2\),
\[
\boxed{M_p(\tau)=C_p+O(e^{-2\tau}).}
\tag{6}
\]
In particular, the spherical trace from the energy-flux calculation satisfies
\[
S(r)=\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds
=C_2+O(r^{-2}).
\]
Hence the trace constant \(L\), when defined by that calculation, is exactly \(C_2\).

The constants obey a sharp finite-measure Hölder lower bound. On
\([0,P/2]\times\mathbb S^2\), use the measure \(2\,d\eta\,d\theta\), whose total mass is \(4\pi P\). Then
\[
\boxed{
C_p\ge (4\pi P)^{1-p/2}C_2^{p/2},
\qquad p\ge2.
}
\tag{7}
\]
For \(p=3\), this yields \(C_3\ge (4\pi P)^{-1/2}C_2^{3/2}\).

## 5. Phase-resolved critical-\(L^3\) divergence

Let
\[
\bar b_3=\frac{2}{P}\int_0^{P/2}b_3(\eta)\,d\eta
=\frac{C_3}{P}.
\]
For a fixed similarity phase \(s\), spherical coordinates and (4) give
\[
\begin{aligned}
\int_{R_0<|y|<R}|W(s,y)|^3\,dy
&=\int_{\log R_0}^{\log R}
\left[b_3(\tau-s/2)+O(e^{-2\tau})\right]d\tau\\
&=\boxed{\frac{C_3}{P}\log R+O(1).}
\end{aligned}
\tag{8}
\]
The final \(O(1)\) is uniform in \(s\): the zero-mean part of a bounded periodic function has a uniformly bounded primitive, and the \(O(e^{-2\tau})\) error is integrable. Thus, if \(C_2>0\), (7) makes \(C_3>0\), and every similarity phase has an infinite \(L^3\) tail with the same strictly positive logarithmic coefficient:
\[
\int_{R_0<|y|<R}|W(s,y)|^3\,dy
\ge
\frac{C_2^{3/2}}{P\sqrt{4\pi P}}\log R-O(1).
\tag{9}
\]
This strengthens a phase-averaged divergence statement to a uniform phase-by-phase asymptotic.

The phase-averaged radial moments also follow from (6):
\[
\int_0^P\int_{R_0<|y|<R}|W|^2\,dy\,ds
=C_2R+O(1),
\]
\[
\int_0^P\int_{R_0<|y|<R}|W|^3\,dy\,ds
=C_3\log R+O(1),
\]
and, for \(p>3\),
\[
\int_0^P\int_{|y|>R}|W|^p\,dy\,ds
=\frac{C_p}{p-3}R^{3-p}+O(R^{1-p}).
\tag{10}
\]

The earlier zero-trace obstruction supplies \(C_2>0\) for a nontrivial profile that reconstructs a singular solution, provided the Escauriaza–Seregin–Šverák endpoint continuation criterion applies: \(C_2=0\) forces \(B=0\), then (4) gives \(W=O(r^{-3})\), hence a uniformly bounded profile \(L^3\) norm, contradicting endpoint blow-up. This conditional input is separate from the characteristic-limit argument.

## 6. Consequences and proof boundaries

1. The far-field coefficient is a genuine function \(B(\log r-s/2,\theta)\), not necessarily a static angular field.
2. Its spherical moments are exactly log-periodic, and the full similarity-period average has the quantitative limit (6).
3. A positive \(L^2\) trace forces the same logarithmic \(L^3\) divergence at every similarity phase, not merely for almost every phase or after averaging.
4. The result does not show that the numerical certificate constructs a profile. The required \(D^2W=O(r^{-3})\) and \(\nabla q=O(r^{-3})\) estimates must still be proved from the certified profile construction or its regularity upgrade.
5. The profile itself has infinite \(L^3\) norm. This is consistent with its role as a non-finite-energy blow-up model. A \(\dot H^1\) tracking estimate alone does not transfer (8) to a finite-energy perturbation; such a conclusion would require a separate \(L^3\) error estimate.
6. This is a conditional profile-tail theorem, not a construction of a profile, a finite-energy stability theorem, or a proof of Navier–Stokes blow-up.

## 7. Relationship to existing DSS-tail branches

This result complements, rather than replaces, three existing approaches:

- The log-periodic leading-tail audit derives the transformed transport equation and shows that its limiting transport system permits nonconstant log-radius modes. The present result constructs the limit \(B\) and quantifies the remainder under a stronger pointwise residual bound.
- The weak vorticity blow-down route obtains subsequential weak-* tangents using only first-derivative velocity bounds. It remains the more robust route when \(D^2W\) or the pressure gradient cannot be controlled pointwise.
- The ESS compatibility route already shows that a continuous, nonzero periodic \(r^{-1}\) leading coefficient gives infinite \(L^3\) norm at every phase. The present result derives such a coefficient from the profile equation under (1), and identifies its exact logarithmic \(L^3\) growth rate.

The key unresolved verification is whether the actual certified profile satisfies the uniform second-derivative and pressure-gradient bounds in (1). If it does not, the weak-* tangent route must be used instead.
