# Axisymmetric-compatible parabolic concentration obstruction for the lifted eta Duhamel map

Date: 2026-12-06 UTC
Status: exact linear-semigroup obstruction in the O(4)-radial class; not a Navier–Stokes trajectory or blow-up result.

## 1. Purpose

The existing eta Duhamel endpoint test shows that
\[
\mathcal T F(t)=\int_0^t e^{\nu(t-s)\Delta_5}\partial_zF(s)\,ds
\]
is not bounded from \(L^1_tL^{5/3,1}_x\) to \(L^1_tL^{5,1}_x\) by a scale-independent constant. This refinement makes the counterexample compatible with the symmetry of the five-dimensional lift of an axisymmetric three-dimensional flow: invariance under rotations of the four transverse variables \(x'\in\mathbb R^4\).

## 2. Radial construction

Choose nonzero \(g\in C_c^\infty([0,\infty))\) such that \(x'\mapsto g(|x'|^2)\) is smooth and compactly supported on \(\mathbb R^4\). Choose \(h\in C_c^\infty(\mathbb R)\) with nonzero axial Fourier content, and set
\[
f(x',z)=g(|x'|^2)h(z).
\]
Then \(f\in C_c^\infty(\mathbb R^5)\) and is O(4)-invariant in \(x'\). The five-dimensional heat semigroup factorizes:
\[
e^{\nu\tau\Delta_5}f
=(e^{\nu\tau\Delta_4}g_4)(x')\,
 (e^{\nu\tau\partial_{zz}}h)(z),
\quad g_4(x')=g(|x'|^2).
\]
It preserves O(4) invariance. By choosing \(h\) with a nonzero axial Fourier mode, the function
\[
G_\nu(\tau,x',z)=
\int_0^1\partial_z e^{\nu(\tau-\sigma)\Delta_5}f(x',z)\,d\sigma
\]
is not identically zero for \(\tau\) in a nonempty subinterval of \((2,3)\). Hence
\[
c_{f,\nu}:=\int_2^3\|G_\nu(\tau)\|_{L^{5,1}(\mathbb R^5)}\,d\tau>0.
\]
The profile remains O(4)-radial.

## 3. Concentration and exact scaling

For \(0<\epsilon<1\), define
\[
f_\epsilon(x)=\epsilon^{-3}f(x/\epsilon),\qquad
F_\epsilon(s,x)=\epsilon^{-2}{\bf1}_{(0,\epsilon^2)}(s)f_\epsilon(x).
\]
The input Lorentz norm is scale invariant:
\[
\|f_\epsilon\|_{L^{5/3,1}(\mathbb R^5)}
=\epsilon^{-3+5/(5/3)}\|f\|_{L^{5/3,1}}
=\|f\|_{L^{5/3,1}},
\]
and therefore
\[
\|F_\epsilon\|_{L^1_sL^{5/3,1}_x}
=\|f\|_{L^{5/3,1}}.
\]
At \(t=\epsilon^2\tau\), heat-kernel scaling and the one axial derivative give
\[
\mathcal T F_\epsilon(\epsilon^2\tau,\epsilon y)
=\epsilon^{-4}G_\nu(\tau,y).
\]
Since the target spatial dimension is five,
\[
\|\mathcal T F_\epsilon(\epsilon^2\tau,\cdot)\|_{L^{5,1}}
=\epsilon^{-3}\|G_\nu(\tau)\|_{L^{5,1}}.
\]
Integrating on \(2\epsilon^2<t<3\epsilon^2\) yields
\[
\|\mathcal T F_\epsilon\|_{L^1_tL^{5,1}_x}
\ge c_{f,\nu}\epsilon^{-1}\longrightarrow\infty.
\]

Thus the endpoint map is unbounded even when every input and output is O(4)-radial in the transverse variables.

## 4. Interpretation for axisymmetric Navier–Stokes

The symmetry restriction removes one possible objection to the earlier linear obstruction: it is not caused by transverse angular modes that cannot occur in the axisymmetric five-dimensional lift.

However, this is still a forced linear heat-equation test. The functions \(F_\epsilon\) are not asserted to equal \(\xi^2\) for a Navier–Stokes trajectory, and the construction does not impose the nonlinear coupling between \(\xi\), \(\eta\), and the meridional drift.

It therefore proves only that symmetry plus the bare \(L^1_tL^{5/3,1}_x\) source norm cannot yield the desired endpoint estimate through this isolated zero-drift Duhamel operator.

## 5. Consequence and next proof obligation

A successful endpoint estimate must use additional equation-level structure, such as:
- cancellation between the axial derivative source and meridional transport;
- a stronger concentration-sensitive estimate for \(\xi^2\) propagated by the coupled system;
- a frequency-localized bilinear estimate with summable low/high-frequency pieces.

Any proposed estimate must be tested against this O(4)-radial concentration family. No conclusion about actual blow-up or global regularity follows from the linear obstruction.

**Conclusion:** the eta Duhamel endpoint obstruction persists in the exact transverse symmetry class of the axisymmetric lift. This closes a symmetry loophole in the linear estimate, while leaving the nonlinear Navier–Stokes problem open.
