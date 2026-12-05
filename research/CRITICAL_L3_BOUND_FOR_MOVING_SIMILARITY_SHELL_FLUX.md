# Critical \(L^3\) commutator bound for moving similarity-shell flux

**Date:** 2026-12-05

**Status:** conditional flux estimate for smooth periodic solutions; not a blow-up or regularity theorem.

**Parent:** [Moving similarity-shell energy budget](https://github.com/MatthewUtzig/navier-stokes/pull/193) and [moving-torus Fourier mode system](https://github.com/MatthewUtzig/navier-stokes/pull/192).

## 1. Filter convention

Let \(u\) be a smooth divergence-free solution on \(\mathbb T_L^3\). Use
\[
\tau=T-t,\qquad s=-\log(\tau/T),\qquad r=\sqrt\tau,
\qquad \ell(s)=\frac{r(s)}{K},
\]
with fixed similarity cutoff \(K>0\).

For this estimate, choose a radial Fourier multiplier
\[
\chi\in C_c^\infty([0,\infty)),\qquad
0\le\chi\le1,\qquad
\chi(\rho)=1\ \text{for }\rho\le1,\qquad
\chi(\rho)=0\ \text{for }\rho\ge2.
\]
Let \(H_\ell\) be the self-adjoint periodic Fourier multiplier with symbol
\[
\widehat{H_\ell u}_n
=\chi(\ell|\kappa n|)\widehat u_n,
\qquad \kappa=2\pi/L,
\]
and set \(\bar u_\ell=H_\ell u\).

The filtered energy is
\[
E_K(s)=\frac12\langle u,H_\ell u\rangle_{L^2}
=\frac{L^3}{2}\sum_n\chi(\ell|\kappa n|)|\widehat u_n|^2.
\]
Since \(\ell=r/K\), this is exactly the fixed-similarity-frequency filter used in the moving-shell budget.

## 2. Physical-space representation of the nonlinear transfer

The nonlinear transfer in the moving-shell identity is
\[
\Phi_K(s)
=\tau\left\langle H_\ell u,(u\cdot\nabla)u\right\rangle_{L^2}.
\]
Using \(\nabla\cdot u=0\) and periodic integration by parts,
\[
\left\langle \bar u_\ell,(u\cdot\nabla)u\right\rangle
=-\int_{\mathbb T_L^3}
\nabla\bar u_\ell:(u\otimes u)\,dx.
\]
Also, \(\nabla\cdot\bar u_\ell=0\), so
\[
\int_{\mathbb T_L^3}
\nabla\bar u_\ell:(\bar u_\ell\otimes\bar u_\ell)\,dx=0.
\]
Consequently,
\[
\boxed{
\Phi_K(s)
=-\tau\int_{\mathbb T_L^3}
\nabla\bar u_\ell:
\left(u\otimes u-\bar u_\ell\otimes\bar u_\ell\right)\,dx.
}
\]
This is a commutator representation of the same Fourier-weighted transfer. It does not change the definition or sign convention of \(\Phi_K\).

## 3. Critical \(L^3\) bound

Because \(\chi\) is smooth and compactly supported, its inverse Fourier kernel is rapidly decaying. Periodizing the scaled kernel gives constants depending only on the filter and dimension such that, for \(0<\ell\le L\),
\[
\|\bar u_\ell\|_{L^3}\le C_\chi\|u\|_{L^3},
\qquad
\|\nabla\bar u_\ell\|_{L^3}
\le C_\chi\ell^{-1}\|u\|_{L^3}.
\]
Hölder's inequality in the commutator representation therefore gives
\[
\begin{aligned}
|\Phi_K(s)|
&\le \tau\|\nabla\bar u_\ell\|_3
\left(\|u\otimes u\|_{3/2}
+\|\bar u_\ell\otimes\bar u_\ell\|_{3/2}\right)\\
&\le C_\chi\tau\ell^{-1}\|u(t)\|_3^3.
\end{aligned}
\]
Since \(\ell=\sqrt\tau/K\),
\[
\boxed{
|\Phi_K(s)|
\le C_\chi K\sqrt{\tau}\,\|u(t)\|_{L^3(\mathbb T_L^3)}^3.
}
\]
The constant is independent of \(t\), \(\tau\), and the Fourier resolution.

## 4. Necessary critical-norm growth for persistent transfer

Suppose that for some fixed \(K>0\) and \(\delta>0\), a candidate sequence \(t_j\uparrow T\) satisfies
\[
|\Phi_K(s_j)|\ge\delta.
\]
Then the estimate forces
\[
\|u(t_j)\|_3^3
\ge\frac{\delta}{C_\chi K\sqrt{\tau_j}},
\qquad
\boxed{
\|u(t_j)\|_3
\ge
\left(\frac{\delta}{C_\chi K}\right)^{1/3}
\tau_j^{-1/6}.
}
\]
In particular, if \(\sup_{t<T}\|u(t)\|_3<\infty\), then
\[
|\Phi_K(s)|=O(\sqrt{T-t})\longrightarrow0.
\]

This is consistent with the Escauriaza–Seregin–Šverák endpoint regularity criterion: bounded \(L^\infty_tL^3_x\) norm rules out a singularity. The new statement gives a quantitative interpretation in terms of the moving similarity-shell transfer. See L. Escauriaza, G. A. Seregin and V. Šverák, “\(L_{3,\infty}\)-solutions of Navier–Stokes equations and backward uniqueness,” *Russian Mathematical Surveys* 58:2 (2003), 211–250.

A localized backward self-similar profile with uniformly bounded critical \(L^3\) norm therefore cannot sustain a strictly positive moving-shell transfer at a fixed similarity cutoff.

## 5. Scope and limitations

- The estimate is for smooth periodic solutions and a smooth Fourier multiplier with the stated kernel bounds.
- The estimate controls the absolute value of the nonlinear transfer; it does not assert that the transfer is positive.
- A positive transfer along a sequence forces the stated \(L^3\) growth, but the converse is false.
- The estimate does not prove that a positive energy defect exists, nor that a positive defect follows from a positive \(\Phi_K\).
- Extending the filtered balance and commutator estimate to suitable weak solutions with a defect measure requires separate work.
- The result is compatible with, but does not independently prove, the exclusion of Type I mechanisms in the positive-defect programme.

## 6. Research consequence

The moving-shell energy identity separates nonlinear transfer from cutoff dilation. This estimate adds a critical-norm obstruction: if a candidate unforced blow-up mechanism requires persistent positive transfer through a fixed similarity-frequency window, its \(L^3\) norm must grow at least at the rate \((T-t)^{-1/6}\) along the corresponding sequence.

The next analytical target is to improve this lower bound using pressure, vorticity geometry, or the stronger shell-flux structure, rather than relying only on Hölder and the \(L^3\) commutator estimate.
