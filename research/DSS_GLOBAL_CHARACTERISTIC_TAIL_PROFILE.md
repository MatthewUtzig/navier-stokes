# Global characteristic limit for discretely self-similar Navier–Stokes tails

**Date:** 2026-12-05
**Status:** Conditional far-field theorem with an explicit ESS zero-trace exclusion; not a profile-existence or blow-up theorem.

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

The zero-trace exclusion \(C_2>0\) is justified by the ESS endpoint argument in Section 6. In particular, the contradiction uses the exact similarity field reconstructed from \(W\), not the perturbed finite-energy solution from a stability theorem. This conditional input is separate from the characteristic-limit argument.

## 6. ESS exclusion of zero tail mass

Assume the profile is nonzero and satisfies the uniform bounds (1). Suppose, for contradiction, that \(C_2=0\). By definition,
\[
C_2=2\int_0^{P/2}\int_{\mathbb S^2}|B(\eta,\theta)|^2\,d\theta\,d\eta.
\]
The integrand is continuous and nonnegative, so \(C_2=0\) forces \(B\equiv0\). The characteristic expansion (4) then gives
\[
F(s,\tau,\theta)=O(e^{-2\tau}),\qquad
W(s,y)=O(|y|^{-3})
\]
uniformly in similarity time.

Consider the exact similarity field, with \(\tau=1-t\) and \(s=-\log\tau\),
\[
u(t,x)=\tau^{-1/2}W(s,x/\sqrt\tau),\qquad
p(t,x)=\tau^{-1}q(s,x/\sqrt\tau).
\]
It is a smooth solution of the unforced equations for every \(t<1\). Under \(W=O(r^{-3})\), the profile bounds (1), and the normalized pressure tail \(q=O(r^{-2})\),
\[
\|u(t)\|_2^2=\tau^{1/2}\|W(s)\|_2^2,\qquad
\int_{t_0}^{1}\|\nabla u(t)\|_2^2\,dt
=\int_{s_0}^{\infty}e^{-s/2}\|\nabla W(s)\|_2^2\,ds<\infty.
\]
The norms of \(W\) and \(\nabla W\) are uniformly bounded over a period, and the displayed tails make their spatial integrals finite. In particular, \(\|u(t)\|_2\to0\) as \(t\uparrow1\).

For completeness, the global energy equality follows by a spatial cutoff. On any compact time interval \(I\subset[t_0,1)\), the similarity scaling gives, for large \(|x|\),
\[
|u(t,x)|\le C_I|x|^{-3},\qquad
|\nabla u(t,x)|\le C_I|x|^{-2},\qquad
|p(t,x)|\le C_I|x|^{-2}.
\]
Choose \(\chi_R=1\) on \(B_R\), supported in \(B_{2R}\), with \(|\nabla\chi_R|\le C/R\). The convective, pressure, and viscous boundary terms in the local energy identity are bounded respectively by
\[
C_I R^{-7},\qquad C_I R^{-3},\qquad C_I R^{-3}.
\]
They vanish as \(R\to\infty\). Thus the solution satisfies the global energy equality on compact subintervals, has finite total dissipation, and has the strong terminal trace \(u(1)=0\) in \(L^2\). The pressure is locally integrable in the suitable-solution class: for fixed \(R\),
\[
\int_{B_R}|p(t,x)|^{3/2}\,dx
=\int_{|y|\le R/\sqrt\tau}|q(s,y)|^{3/2}\,dy
\le C_R(1+|\log\tau|),
\]
which is integrable in time as \(t\uparrow1\). The weak formulation and local energy inequality therefore extend to the strong terminal trace, giving a suitable finite-energy Leray–Hopf solution on \([t_0,1]\).

Moreover,
\[
\|u(t)\|_3=\|W(s)\|_3.
\]
The \(O(r^{-3})\) tail and smooth core make the profile's \(L^3\) norm finite, while DSS recurrence makes it uniformly bounded over all phases. Hence
\[
u\in L^\infty((t_0,1);L^3(\mathbb R^3)).
\]
The Escauriaza–Seregin–Šverák endpoint theorem therefore implies regularity up to \((0,1)\).

This is impossible for a nonzero profile. Since \(W\) decays at infinity, some phase \(s_*\) and ball \(B_R\) have
\[
\|\nabla W(s_*)\|_{L^2(B_R)}>0.
\]
Continuity in phase and the relative-periodic recurrence (which preserves centered balls and gradient norms) give constants \(c,\delta>0\) such that
\[
\|\nabla W(s)\|_{L^2(B_R)}\ge c
\]
on every translated phase interval \(s_*+nP+[-\delta,\delta]\). The exact scaling identity
\[
\|\nabla u(t)\|_{L^2(B_{R\sqrt\tau})}
=\tau^{-1/4}\|\nabla W(s)\|_{L^2(B_R)}
\]
then diverges along these intervals as \(t\uparrow1\). A solution regular near \((0,1)\) would instead have bounded gradient there, forcing this shrinking-ball norm to be \(O(\tau^{3/4})\). Contradiction.

Therefore \(C_2>0\). By (7), \(C_3>0\), and the phase-by-phase logarithmic \(L^3\) divergence (8)–(9) follows.

The profile hypotheses used here are those stated in the paper's smooth-profile result: Theorem 7.1, Proposition 7.11, and Remark 1.2 (paper PDF: paper/finite-time-blow-up-navier-stokes.pdf in this repository). The theorem's actual profile uses the identity isometry; the argument above permits a fixed orthogonal isometry because it preserves centered balls and gradient norms. The explicit pressure estimate and gauge are recorded in DSS_PRESSURE_DECAY_FROM_PROFILE_BOUNDS.md. The endpoint input is Escauriaza–Seregin–Šverák, “L_{3,\infty}-solutions of the Navier–Stokes equations and backward uniqueness,” Russian Mathematical Surveys 58 (2003), 211–250. This argument does not verify the missing numerical certificate or the certificate-to-profile implication.

## 7. Consequences and proof boundaries

1. The far-field coefficient is a genuine function \(B(\log r-s/2,\theta)\), not necessarily a static angular field.
2. Its spherical moments are exactly log-periodic, and the full similarity-period average has the quantitative limit (6).
3. A positive \(L^2\) trace forces the same logarithmic \(L^3\) divergence at every similarity phase, not merely for almost every phase or after averaging.
4. The paper's Proposition 7.11 and Remark 1.2, together with the canonical pressure estimate, supply the required \(D^2W=O(r^{-3})\) and \(\nabla q=O(r^{-3})\) bounds at theorem level. Their instantiation still depends on the certificate-to-profile step, which cannot be independently reproduced while the numerical certificate is missing.
5. The profile itself has infinite \(L^3\) norm. This is consistent with its role as a non-finite-energy blow-up model. A \(\dot H^1\) tracking estimate alone does not transfer (8) to a finite-energy perturbation; such a conclusion would require a separate \(L^3\) error estimate.
6. This is a conditional profile-tail theorem, not a construction of a profile, a finite-energy stability theorem, or a proof of Navier–Stokes blow-up.

## 8. Relationship to existing DSS-tail branches

This result complements, rather than replaces, three existing approaches:

- The log-periodic leading-tail audit derives the transformed transport equation and shows that its limiting transport system permits nonconstant log-radius modes. The present result constructs the limit \(B\) and quantifies the remainder under a stronger pointwise residual bound.
- The weak vorticity blow-down route obtains subsequential weak-* tangents using only first-derivative velocity bounds. It remains the more robust route when \(D^2W\) or the pressure gradient cannot be controlled pointwise.
- The ESS compatibility route already shows that a continuous, nonzero periodic \(r^{-1}\) leading coefficient gives infinite \(L^3\) norm at every phase. The present result derives such a coefficient from the profile equation under (1), and identifies its exact logarithmic \(L^3\) growth rate.

The key unresolved verification is the unavailable numerical certificate and its exact interface with the paper's profile theorem. If independent verification cannot establish the smooth-profile hypotheses, the weak-* tangent route remains the fallback.
