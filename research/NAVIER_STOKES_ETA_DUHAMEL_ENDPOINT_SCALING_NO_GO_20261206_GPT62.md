# Endpoint obstruction for the eta Duhamel map: a parabolic concentration test

**Date:** 2026-12-06 UTC
**Status:** exact scaling obstruction for a linear zero-drift heat operator; not a statement about the full Navier--Stokes evolution.

## 1. Question

Can the derivative-source Duhamel operator
\[
\mathcal T F(t)=\int_0^t e^{\nu(t-s)\Delta_5}\,\partial_z F(s)\,ds,
\qquad \nu>0,
\]
be bounded from \(L^1_tL^{5/3,1}_x\) to \(L^1_tL^{5,1}_x\) with a constant independent of concentration scale?

This is the endpoint map one would like to use for the source \(F=\xi^2\) in the five-dimensional lift of the axisymmetric swirl equation.

## 2. Scaling counterexample

Fix a Schwartz function \(f\in C_c^\infty(\mathbb R^5)\) such that
\[
G_\nu(\tau):=\int_0^1 \partial_z e^{\nu(\tau-\sigma)\Delta_5}f\,d\sigma
\]
is not identically zero on \(2<\tau<3\). Such an \(f\) is obtained, for example, by choosing a nonzero axial Fourier component.

For \(0<\epsilon<1\), define
\[
f_\epsilon(x)=\epsilon^{-3}f(x/\epsilon),\qquad
F_\epsilon(s,x)=\epsilon^{-2}\mathbf 1_{(0,\epsilon^2)}(s)f_\epsilon(x).
\]
Since the spatial dimension is five,
\[
\|f_\epsilon\|_{L^{5/3,1}}
=\epsilon^{-3+5/(5/3)}\|f\|_{L^{5/3,1}}
=\|f\|_{L^{5/3,1}}.
\]
Consequently
\[
\|F_\epsilon\|_{L^1_sL^{5/3,1}_x}
=\|f\|_{L^{5/3,1}},
\]
independently of \(\epsilon\).

At the parabolic time \(t=\epsilon^2\tau\), with \(2<\tau<3\), change variables \(s=\epsilon^2\sigma\) and \(x=\epsilon y\). Heat-kernel scaling gives
\[
\mathcal T F_\epsilon(\epsilon^2\tau,\epsilon y)
=\epsilon^{-4}G_\nu(\tau,y).
\]
The output Lorentz norm therefore scales as
\[
\|\mathcal T F_\epsilon(\epsilon^2\tau,\cdot)\|_{L^{5,1}_x}
=\epsilon^{-4+5/5}\|G_\nu(\tau)\|_{L^{5,1}}
=\epsilon^{-3}\|G_\nu(\tau)\|_{L^{5,1}}.
\]
Integrating over \(t\in(2\epsilon^2,3\epsilon^2)\) yields
\[
\|\mathcal T F_\epsilon\|_{L^1_tL^{5,1}_x}
\ge
\epsilon^{-1}
\int_2^3\|G_\nu(\tau)\|_{L^{5,1}}\,d\tau
= c_{f,\nu}\epsilon^{-1},
\]
where \(c_{f,\nu}>0\) is fixed.

Thus the proposed operator is **not bounded** from
\(L^1_tL^{5/3,1}_x\) to \(L^1_tL^{5,1}_x\). The failure is a genuine parabolic concentration obstruction, not merely a defect of the crude pointwise kernel estimate.

## 3. What this rules out—and what it does not

It rules out closing the critical eta estimate by applying this zero-drift linear map to the energy-class source with only its \(L^1_tL^{5/3,1}_x\) control.

It does **not** rule out:
- a better space-time estimate for \(\xi\) derived from the coupled equations;
- cancellation between \(\partial_z(\xi^2)\), transport, and the meridional drift;
- a compensated estimate for the coupled \((\eta,\xi,a)\) system;
- a time-integrated bound using additional trajectory information;
- blow-up or regularity for the full Navier--Stokes equations.

The test functions above are forcing inputs to a linear heat equation, not solutions or initial data for Navier--Stokes.

## 4. Revised next target

A successful continuation must add structure absent from the endpoint linear map. The most concrete alternatives are:

1. Prove an equation-derived gain above \(L^2_tL^{10/3,2}_x\) for \(\xi\), sufficient to improve the product \(\xi^2\).
2. Derive a bilinear commutator estimate in which the axial derivative is paired with the meridional transport rather than estimated as an isolated heat derivative.
3. Use a negative-order or frequency-localized norm for the source and prove a summable low/high frequency decomposition with constants uniform in the shrinking core scale.

Every candidate estimate must be tested against the concentration family above. Any claimed uniform estimate from the bare \(L^1_tL^{5/3,1}_x\) source norm alone is false.

## 5. Verification classification

- Parabolic scaling identities: exact.
- Unboundedness of the stated linear operator: follows from the explicit rescaling, for any fixed nonzero \(G_\nu\) on the selected time interval.
- Full Navier--Stokes implication: none claimed.
- Blow-up status: no new blow-up theorem.

## 6. Sharp time-integrability range for the elementary heat estimate

For \(1<p\le q<\infty\), the five-dimensional heat-kernel derivative estimate has the Lorentz form
\[
\|\partial_z e^{\nu\tau\Delta_5}g\|_{L^{q,1}}
\le C_{p,q}(\nu\tau)^{-\gamma(p,q)}
\|g\|_{L^{p,1}},\qquad
\gamma(p,q)=\frac12+\frac52\left(\frac1p-\frac1q\right).
\]
For an \(L^1_t\) source, the time convolution kernel is locally integrable exactly when \(\gamma(p,q)<1\), equivalently
\[
\frac1p-\frac1q<\frac15.
\]
At equality the kernel is \(\tau^{-1}\), giving a logarithmic divergence; above equality the divergence is a power. In particular, with the energy-class product exponent \(p=5/3\), the elementary estimate can reach only \(q<5/2\). The target \(q=5\) has \(\gamma=5/2\), far outside the time-integrable range.

This identifies the size of the missing gain: a proof targeting \(L^1_tL^{5,1}_x\) cannot be obtained by ordinary one-derivative heat smoothing from the bare \(L^1_tL^{5/3,1}_x\) product. It needs a substantially stronger source norm or a genuine equation-level cancellation/compensation. This conclusion is a linear semigroup mapping statement; it does not rule out such dynamical structure.


### Correction to the exponent in Section 6

The target exponent is \(\gamma(5/3,5)=3/2\), not \(5/2\): indeed \(1/2+(5/2)(3/5-1/5)=3/2\). Thus the kernel is \(\tau^{-3/2}\). The threshold conclusion \(q<5/2\), the logarithmic endpoint at \(q=5/2\), and the nonintegrability conclusion are unchanged. The exact-rational checker below asserts \(3/2\) for the target exponent.

## 7. A positive subcritical estimate near the endpoint

For example, choose \(q=12/5\). Then
\[
\gamma(5/3,12/5)=\frac{23}{24}<1.
\]
Young's inequality in time and the Lorentz heat-kernel bound therefore give, for \(0<T<\infty\),
\[
\|\mathcal T F\|_{L^1(0,T;L^{12/5,1})}
\le 24 C_{5/3,12/5}\,
\nu^{-23/24}T^{1/24}
\|F\|_{L^1(0,T;L^{5/3,1})}.
\]
This is a genuine positive estimate from the energy-class product space, but it stops below the critical \(L^{5,1}\) target. The small time power \(T^{1/24}\) also quantifies how close this elementary route can approach its logarithmic endpoint without reaching it.
