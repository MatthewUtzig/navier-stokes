# Similarity-weight tradeoff in the localized DSS stability estimate

**Task:** NS-07-S4 (scale-adapted stability norm)  
**Date:** 2026-12-06  
**Status:** exact structural calculation for polynomial weights. It identifies a limitation of the basic weighted-energy route; it is not a no-go theorem for all stability methods.

## 1. The weight family

For \(\beta\in\mathbb R\), let
\[
\rho_\beta(y)=(1+|y|^2)^{-\beta}.
\]
At infinity, \(\rho_\beta\sim |y|^{-2\beta}\). The power-weight criterion gives \(\rho_\beta\in A_2(\mathbb R^3)\) for
\[
-\frac32<\beta<\frac32.
\tag{1.1}
\]
For a Type-I profile with \(|W(y)|\lesssim |y|^{-1}\), its weighted kinetic energy has tail
\[
\int_{|y|>R}\rho_\beta|W|^2\,dy
\lesssim \int_R^\infty r^{-2\beta}\,dr.
\]
This is finite exactly when
\[
\boxed{\frac12<\beta<\frac32.}
\tag{1.2}
\]
At \(\beta=1/2\) the tail diverges logarithmically; for \(\beta<1/2\) it diverges polynomially.

## 2. Exact similarity-drift coefficient

The backward similarity equation contains the linear terms
\[
\partial_s w+\frac12 w+\frac12(y\cdot\nabla)w.
\]
Pairing the drift part with \(\rho_\beta w\) and integrating by parts gives
\[
\begin{aligned}
&\int \rho_\beta w\cdot
\left(\frac12w+\frac12(y\cdot\nabla)w\right)\,dy\\
&\quad=\int\rho_\beta|w|^2
\left(\frac12-\frac14
\frac{\nabla\cdot(\rho_\beta y)}{\rho_\beta}\right)dy.
\end{aligned}
\]
Since
\[
\frac{\nabla\cdot(\rho_\beta y)}{\rho_\beta}
=3-\frac{2\beta|y|^2}{1+|y|^2},
\]
the exact coefficient is
\[
\boxed{
a_\beta(r)=-\frac14+\frac{\beta}{2}\frac{r^2}{1+r^2},
\qquad
\lim_{r\to\infty}a_\beta(r)=\frac{2\beta-1}{4}.
}
\tag{2.1}
\]
For every weight that makes the \(r^{-1}\) profile weighted-\(L^2\) finite (\(\beta>1/2\)), this limiting drift coefficient is strictly positive. Therefore the similarity drift is not a source of uniform energy damping at spatial infinity in any such polynomial weight.

## 3. The cutoff-error versus drift-growth tradeoff

For the Bogovskii truncation \(W_R\) from NS-07-S2, the initial difference is supported outside \(B_R\), apart from the annular correction \(b_R\). The same envelope estimates give
\[
\begin{aligned}
\int\rho_\beta|(1-\chi_R)W|^2
&\lesssim C_0^2\int_R^\infty r^{-2\beta}\,dr
\lesssim_\beta C_0^2R^{1-2\beta},\\
\int_{A_R}\rho_\beta|b_R|^2
&\lesssim R^{-2\beta}\|b_R\|_2^2
\lesssim C_0^2R^{1-2\beta}.
\end{aligned}
\]
Thus
\[
\boxed{E_\beta(0)\lesssim_\beta C_0^2R^{1-2\beta}.}
\tag{3.1}
\]
The asymptotic drift contribution alone has growth rate
\[
\exp\!\left(\frac{2\beta-1}{4}s\right)
=(T-t)^{-(2\beta-1)/4}
\tag{3.2}
\]
under \(s=-\log(T-t)\). Increasing \(\beta\) improves the initial tail decay in \(R\) but increases the positive similarity-drift exponent. Taking \(\beta\downarrow1/2\) reduces that exponent but weakens the cutoff-error decay to \(R^{-\varepsilon}\), with constants in the tail estimate growing like \(1/\varepsilon\).

This is a genuine tradeoff for the basic polynomially weighted relative-energy method.

## 4. What the calculation does not prove

The positive coefficient in (2.1) is only the drift contribution. Diffusion, nonlinear structure, and pressure may still provide compensating coercivity. Consequently this is **not** a theorem that every weighted stability estimate grows, nor does it rule out a more carefully chosen time-dependent, anisotropic, or modulation-adapted norm.

It does show that one cannot simply choose a polynomial weight that both includes an \(r^{-1}\) profile in weighted \(L^2\) and obtains negative drift energy at infinity. The exponent threshold \(\beta>1/2\) and the drift limit \((2\beta-1)/4>0\) are exact.

## 5. Next mathematical target

A viable NS-07-S5 estimate must obtain decay or cancellation beyond the scalar polynomial-weight drift term. Candidate mechanisms include:

1. subtracting the leading \(r^{-1}\) tail before measuring the perturbation;
2. using a modulated weight tied to the moving similarity core;
3. exploiting the divergence-free structure and the enstrophy gap from NS-04;
4. controlling the pressure and nonlinear flux in a localized norm rather than bounding each by \(\|w\|_{L^2(\rho_\beta)}^2\) separately.

The desired output is a stability estimate whose growth exponent is strictly smaller than the candidate core's blow-up signal, uniformly in the cutoff radius. That is the unresolved step needed to transfer the DSS core to finite-energy data.

## 6. Evidence boundary

The statements above follow from the \(A_2\) power-weight criterion, direct differentiation, polar-coordinate tail integration, and the previously stated Bogovskii bounds. No candidate profile is constructed; no external certificate is verified; no finite-energy blow-up solution is proved; and no P=NP implication is claimed.
