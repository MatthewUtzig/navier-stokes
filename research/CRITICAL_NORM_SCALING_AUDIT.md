# Critical-norm scaling audit for a backward self-similar core

**Status:** exact scaling calculation and conditional tail model; not a construction.

## 1. Exact scaling identities

Let tau = T-t and consider the backward self-similar scaling

\[
u(t,x)=\tau^{-1/2}W(x/\sqrt{\tau}).
\]

For every p for which W is in L^p,

\[
\|u(t)\|_{L^p}
=\tau^{\frac{3}{2p}-\frac12}\|W\|_{L^p}.
\]

For homogeneous Sobolev norms,

\[
\|u(t)\|_{\dot H^s}
=\tau^{\frac14-\frac{s}{2}}\|W\|_{\dot H^s}.
\]

In particular:

| Norm | Scaling exponent |
|---|---:|
| L^2 | +1/4 |
| L^3 | 0 |
| L^6 | -1/4 |
| L-infinity | -1/2 |
| dot H^(1/2) | 0 |
| dot H^1 | -1/4 |
| dot H^2 | -3/4 |

The claimed dot-H^1 rate tau^(-1/4) is therefore dimensionally consistent with a profile having nonzero finite dot-H^1 norm. This calculation alone says nothing about existence of such a profile.

## 2. The borderline 1/r tail

Assume, only as a tail model, that

\[
W(r,\omega)=r^{-1}A(\omega)+O(r^{-1-\epsilon})
\quad\text{for }1\ll r\ll R,
\]

with nonzero angular profile A. Set \(C_p=\int_{S^2}|A(\omega)|^p\,d\omega\). In three dimensions,

\[
\int_{1<|y|<R}|W(y)|^p\,dy
\sim C_p\int_1^R r^{2-p}\,dr.
\]

Consequently:

- p=2: the integral grows like R;
- p=3: it grows like log R;
- p=6: it remains bounded as R tends to infinity.

If the derivative tail is of order |y|^(-2), then its square is integrable at infinity:

\[
\int_1^\infty r^2 r^{-4}\,dr<\infty.
\]

Thus a 1/r velocity tail is compatible with W in L^6 and grad W in L^2, but not with W in strong L^2 or strong L^3.

## 3. Why an outer matching scale matters

The infinite self-similar profile with a 1/r tail is not itself finite-energy data. A finite-energy solution would need an outer matching region. If the physical matching radius remains of order L, the rescaled radius is

\[
R(\tau)\sim L/\sqrt{\tau}.
\]

Under this conditional matched-tail model, the physical kinetic-energy contribution behaves as

\[
\tau^{1/2}\int_1^{R(\tau)}r^2\frac{|A(\omega)|^2}{r^2}\,dr\,d\omega
\sim C_2\tau^{1/2}R(\tau)
=O(1).
\]

The critical L^3 quantity behaves differently:

\[
\|u(t)\|_3^3
\sim C_3\log R(\tau)
=\frac{C_3}{2}\log(1/\tau)+O(1).
\]

Hence the model predicts only logarithmic growth of the critical L^3 norm:

\[
\|u(t)\|_3\sim C(\log(1/\tau))^{1/3}.
\]

For the gradient,

\[
\|\nabla u(t)\|_2^2
\sim \tau^{-1/2}\|\nabla W\|_2^2.
\]

This is integrable in time near T because

\[
\int_0^\epsilon \tau^{-1/2}\,d\tau=2\sqrt{\epsilon}.
\]

The model therefore explains how bounded kinetic energy, finite total dissipation near T, and an unbounded dot-H^1 norm can coexist. It is a consistency model, not evidence that the required matched solution exists.

## 4. Connection to the L^3 continuation criterion

The Escauriaza–Seregin–Šverák criterion rules out singularity when the strong L^3 norm remains uniformly bounded in time, under its precise solution hypotheses.

For an exact self-similar solution whose profile belongs to strong L^3, the L^3 norm is scale invariant and constant. Such a solution would therefore be incompatible with blowup under that criterion.

A 1/r profile tail avoids this immediate contradiction because it is not in strong L^3. With an expanding outer cutoff, the model produces logarithmic L^3 growth rather than a uniform bound.

This does not settle the endpoint question. Applicable Lorentz-space and weak-L^3 criteria must still be checked, with their exact assumptions.

## 5. Research consequences

The tail model identifies five concrete proof obligations:

1. Extract the actual candidate profile's far-field asymptotics from the manuscript and certificate. Do not assume a 1/r tail without proving it.
2. Derive the outer matching scale from the finite-energy solution and its initial data.
3. Prove that the inner/outer matching error is controlled while the external force remains identically zero.
4. Establish the actual critical L^3 behavior, including the pressure and energy flux.
5. Check all applicable endpoint regularity criteria, not just the strong L^3 theorem.

## 6. Reproducibility

The exact exponent ledger is implemented in research/self_similar_scaling.py. Run:

    python3 -B research/self_similar_scaling.py
    python3 -B -m unittest discover -s research -p 'test_self_similar_scaling.py' -v

The implementation uses fractions.Fraction for all scaling exponents. It does not perform a PDE simulation and does not certify a blowup profile.


## 7. Critical homogeneous H^(1/2) tail check

A nonzero homogeneous degree -1 vector tail has a borderline Fourier signature. In three dimensions, homogeneity gives a Fourier transform of degree -2; write its nonzero angular coefficient as W_hat(rho,omega)=rho^(-2)B(omega) over the frequency band R^(-1) << rho << 1. The radial homogeneous H^(1/2) integral then has the model form

\[
\int_{1/R}^{1}\rho^{2}\rho^{1}\rho^{-4}\,d\rho
=\int_{1/R}^{1}\frac{d\rho}{\rho}
=\log R.
\]

Thus the truncated squared dot-H^(1/2) norm grows like log R, and the norm grows like sqrt(log R). With R=L/sqrt(tau), this becomes sqrt(log(1/tau)) up to constants.

This is a conditional Fourier-tail calculation, not a statement about the actual candidate profile. The leading homogeneous vector component must be nonzero, and its angular Fourier coefficient must be computed from the actual divergence-free profile. The exact self-similar scaling exponent for dot-H^(1/2) is zero, so a uniformly bounded critical norm would be a continuation obstruction under the applicable Fujita-Kato hypotheses. The candidate construction must therefore explain its critical-norm growth and verify that no endpoint continuation theorem applies.

The extended script reports the Fourier radial exponent and tests the logarithmic borderline with exact rational arithmetic. This remains a model diagnostic, not a proof of the candidate's asymptotics.


## 8. Discrete-scale signature

For a discretely self-similar scaling factor lambda>1, successive times satisfy tau_(k+1)=lambda^(-2) tau_k and the rescaled outer radius satisfies R_(k+1)=lambda R_k. Therefore log R increases by exactly log(lambda) per scale step.

For the 1/r tail model, this predicts:

- The truncated L^3 cubed contribution increases by approximately C_3*log(lambda) per scale step, where C_3 is the angular L^3 coefficient of A.
- The truncated dot-H^(1/2) squared contribution increases by approximately C_B*log(lambda) per scale step, where C_B is the squared angular Fourier coefficient of B.

This gives a falsifiable diagnostic for any proposed DSS profile and its interval certificate: inspect the tail-shell contributions across successive scales. A uniformly bounded critical norm would conflict with the corresponding continuation criterion; a claimed logarithmic drift must be visible in the certified shell estimates.


## 9. Divergence-free angular structure of a 1/r tail

A magnitude estimate alone is not enough: the leading tail must also satisfy incompressibility. Write a homogeneous degree -1 vector field in spherical components as

\[
W(r,\omega)=r^{-1}\big(A_r(\omega)\,\omega+A_T(\omega)\big),
\qquad A_T(\omega)\cdot\omega=0.
\]

The spherical divergence formula gives

\[
\nabla\cdot W
=r^{-2}\big(A_r+\operatorname{div}_{S^2}A_T\big).
\]

Thus a divergence-free leading tail must satisfy

\[
A_r+\operatorname{div}_{S^2}A_T=0
\]

on the sphere. A purely radial nonzero 1/r vector field is not admissible.

A concrete divergence-free model tail is

\[
W_\infty(x)=\frac{a\times x}{|x|^2},
\]

for a fixed vector a. It is tangential, homogeneous of degree -1, and divergence-free away from the origin. Smooth inner and outer cutoffs are needed for a finite-energy test field; the annular 1/r scaling remains the model.

For any nonzero homogeneous degree -1 vector distribution whose Fourier angular coefficient B is nonzero, homogeneity gives

\[
\widehat W(\rho,\omega)=\rho^{-2}B(\omega),
\]

and the dot-H^(1/2) radial integral has the logarithmic factor derived above. The actual profile audit must compute B, verify the spherical divergence constraint, and rule out a vanishing leading coefficient before applying this conclusion.
