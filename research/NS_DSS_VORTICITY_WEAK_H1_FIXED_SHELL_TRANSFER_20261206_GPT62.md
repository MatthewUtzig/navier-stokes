# Weak-H1 transfer of DSS fixed-shell vorticity concentration

Date: 2026-12-06 UTC
Classification: conditional analytic corollary; not a profile-existence or certificate-verification result.

## 1. Improvement

The existing fixed-shell vorticity draft obtains a local Type-I vorticity lower bound by proving a \(C^1\) far-field expansion, including \(|\nabla_y E|\lesssim r^{-4}\). That route invokes a third spatial derivative estimate for \(W\). The original profile hypothesis (1.3) and Remark 1.2 of Alpöge--Buckmaster explicitly provide the velocity, first-derivative, and second-derivative bounds; they do not state the third-derivative estimate in that remark.

This note removes that extra dependency. It transfers the nonzero curl of the leading far-field profile to the actual profile by uniform velocity-tail convergence, a uniform \(H^1\) bound, and weak compactness. No derivative estimate for the tail error is needed.

The result remains conditional on the exact nonzero DSS profile, its far-field expansion, and the profile-to-solution \(\dot H^1\) tracking theorem. It does not verify the missing numerical certificate.

## 2. Hypotheses and tail field

Use the identity-isometry period \(S>0\) of the certificate profile:
\[
W(s+S,y)=W(s,y).
\]
The candidate also has a half-period rotational symmetry. Let \(L=S/2\), and let \(Q\) be the corresponding orthogonal map, so that
\[
W(s+L,y)=Q\,W(s,Q^{-1}y).
\]
Passing to the characteristic limit gives the twisted covariance
\[
F(\xi+L,\omega)=Q^{-1}F(\xi,Q\omega).
]
Consequently the scalar angular moments \(H_m(\xi)=\int_{S^2}|F(\xi,\omega)|^m\,d\omega\) are \(L\)-periodic, by orthogonality of \(Q\) and invariance of spherical measure. The vector field \(F\) need not be pointwise \(L\)-periodic; the full identity-isometry period \(S=2L\) is used for the vector Fourier decomposition below.

Assume \(W\) is smooth, divergence-free, and solves
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0.
\]
Use
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_W(1+|y|)^{-2},
\]
and
\[
|\nabla^2W(s,y)|\le C_2(1+|y|)^{-3},
\]
the latter supplied by Remark 1.2.

The projected-tail argument gives
\[
W(s,r\omega)
=r^{-1}F(\log r-s/2,\omega)+E(s,r,\omega),
\qquad
|E(s,r,\omega)|\le C r^{-3}(1+\log r).
\]
The logarithmic remainder is sufficient. This proof does not require the sharper divergence-form pressure estimate or a pointwise estimate on \(\nabla E\).

Here is the projected estimate used to obtain it. Put
\[
D_sW=\partial_sW+\frac12W+\frac12(y\cdot\nabla)W,\qquad
g=(W\cdot\nabla)W.
\]
The stated bounds give \(|g(y)|\lesssim r^{-3}\) and
\(|\nabla g(y)|\lesssim r^{-4}\). Applying the Leray projection to the
profile equation gives
\[
D_sW-\Delta W+\mathbb P g=0,
\]
because \(D_sW\) and \(\Delta W\) are divergence-free. Write
\(\mathbb P=I+\mathcal T\), where \(\mathcal T\) is an order-zero
Calderón--Zygmund operator. For \(|x|=r\), split \(g\) with smooth cutoffs
into \(|y|\le r/2\), \(r/4\le |y|\le4r\), and \(|y|\ge2r\). The separated
interior kernel contributes at most
\[
Cr^{-3}\int_{|y|\le r/2}|g(y)|\,dy
\le Cr^{-3}(1+\log r),
\]
and the separated exterior kernel contributes at most
\[
C\int_{|y|\ge2r}|y|^{-3}|g(y)|\,dy\le Cr^{-3}.
\]
On the middle annulus the rescaled cutoff field has
\(\|g_{\rm mid}\|_\infty\lesssim r^{-3}\) and
\(\|\nabla g_{\rm mid}\|_\infty\lesssim r^{-4}\), hence
\(\|g_{\rm mid}\|_{C^\alpha}\lesssim r^{-3}\) for fixed
\(0<\alpha<1\). The \(C^\alpha\) boundedness of \(\mathcal T\) gives
\(\|\mathcal T g_{\rm mid}\|_\infty\lesssim r^{-3}\). The identity term
\(g(x)\) and the local distributional term in the Leray kernel are also
\(O(r^{-3})\). Thus
\[
|D_sW(s,y)|\lesssim r^{-3}(1+\log r).
\]
Along \(r(s)=e^{\xi+s/2}\), the characteristic variable
\(Z(s;\xi,\omega)=r(s)W(s,r(s)\omega)\) satisfies
\[
\frac{dZ}{ds}=r(s)D_sW(s,r(s)\omega)
=O(r(s)^{-2}(1+\log r(s))).
\]
The right-hand side is integrable as \(s\to\infty\), uniformly in phase
and angle. Its tail integral is \(O(r^{-2}(1+\log r))\), which yields
\[
W(s,r\omega)=r^{-1}F(\log r-s/2,\omega)
+O(r^{-3}(1+\log r)).
\]
This is the only far-field input needed below.

The characteristic limit \(F\) is Lipschitz in \((\xi,\omega)\). For
\[
Z(s;\xi,\omega)=r(s)W(s,r(s)\omega),\qquad
r(s)=e^{\xi+s/2},
\]
the bounds on \(W,\nabla W\) give uniform bounds on
\[
\partial_\xi Z=rW+r^2(\omega\cdot\nabla)W,\qquad
\nabla_{S^2}Z=r^2\nabla_{\tan}W.
\]
Thus \(F\in W^{1,\infty}\) on the log-cylinder. The identity-isometry period gives
\[
F(\xi+S,\omega)=F(\xi,\omega).
\]
The half-period relation is the twisted covariance stated above, not pointwise \(L\)-periodicity.

Set
\[
H_m(\xi)=\int_{S^2}|F(\xi,\omega)|^m\,d\omega,\qquad
\Gamma_m=\int_0^S H_m(\xi)\,d\xi.
\]
The nonvanishing \(\Gamma_3>0\) follows from the endpoint obstruction. If
\(\Gamma_3=0\), continuity and the \(L\)-periodicity of \(H_3\) force
\(F\equiv0\). The tail expansion then gives
\[
|W(s,y)|\lesssim |y|^{-3}(1+\log|y|)
\]
uniformly for large \(|y|\). Smoothness on compact sets and the derivative
bounds imply uniform \(L^2\), \(L^3\), and \(\dot H^1\) bounds for \(W\).
The exact profile solution
\[
u^*(t,x)=(T-t)^{-1/2}
W\!\left(\log\frac{T}{T-t},\frac{x}{\sqrt{T-t}}\right)
\]
therefore has bounded \(L^\infty_tL^3_x\), finite energy, and
\(\|u^*(t)\|_2^2=O((T-t)^{1/2})\). Its dissipation is integrable up to
\(T\), since
\(\|\nabla u^*(t)\|_2^2=O((T-t)^{-1/2})\). The canonical Riesz pressure satisfies \(p\in L^\infty_tL^{3/2}_x\) locally because \(u^*\in L^\infty_tL^3_x\); hence \(pu^*\in L^\infty_tL^1_x\) locally, and the cubic flux is locally integrable as well. Passing the smooth local-energy identity to \(T\)
using the zero terminal \(L^2\) trace gives a suitable finite-energy weak
solution through \(T\). The Escauriaza--Seregin--Šverák endpoint theorem
then gives regularity at \((T,0)\). Choose \((s_0,y_0)\) with \(W(s_0,y_0)\ne0\). Its identity period \(S\) yields
\[
|u^*(t_n,x_n)|
=T^{-1/2}e^{(s_0+nS)/2}|W(s_0,y_0)|\to\infty,\quad
t_n=T\bigl(1-e^{-(s_0+nS)}\bigr),\quad
x_n=\sqrt{T}\,e^{-(s_0+nS)/2}y_0\to0,
\]
a contradiction. Thus \(\Gamma_3>0\). This endpoint step remains an
analytic proof obligation for independent review, especially the
suitability and terminal local-energy passage.

Since \(|F|\le C_W\),
\[
\Gamma_2\ge C_W^{-1}\Gamma_3>0.
\]

## 3. The leading tail is solenoidal

For \(\theta\in\mathbb R\), define on
\[
\mathcal A=\{z\in\mathbb R^3:1<|z|<e^S\}
\]
the leading field
\[
G_\theta(z)=|z|^{-1}
F(\theta+\log|z|,z/|z|).
\]

For \(R\ge r_0\), \(s\in\mathbb R\), put
\[
V_{s,R}(z)=R\,W(s,Rz),\qquad \theta=\log R-s/2.
\]
The tail expansion gives
\[
\|V_{s,R}-G_\theta\|_{L^\infty(\mathcal A)}
\le C R^{-2}(1+\log R).
\]
Also
\[
\|V_{s,R}\|_{H^1(\mathcal A)}\le C_{\mathcal A}
\]
uniformly in \(s,R\), because
\[
|V_{s,R}(z)|\le C_W|z|^{-1},\qquad
|\nabla_zV_{s,R}(z)|
=R^2|\nabla_yW(s,Rz)|
\le C_W|z|^{-2}.
\]

Each \(V_{s,R}\) is divergence-free. For fixed \(\theta\), take \(s=0\) and \(R_n=e^{\theta+nS}\). Then \(R_n\to\infty\), the phase is \(\theta\) modulo the full period \(S\), and \(V_{0,R_n}\to G_\theta\) strongly in \(L^2\), with a uniform \(H^1\) bound. Weak \(H^1\) compactness gives
\[
\nabla\cdot G_\theta=0
\]
in distributions. Since \(G_\theta\) is Lipschitz on \(\mathcal A\), this is its usual weak divergence-free condition.

## 4. A spectral gap for the leading curl

Write
\[
F(\xi,\omega)=f(\xi,\omega)\omega+G(\xi,\omega),
\qquad G\cdot\omega=0.
\]
The divergence-free condition for \(G_\theta\) is
\[
(1+\partial_\xi)f+\operatorname{div}_{S^2}G=0.
\]
Define \(\Omega_F\) by
\[
\nabla_z\times G_\theta(z)
=|z|^{-2}\Omega_F(\theta+\log|z|,\omega).
\]
In spherical variables,
\[
\Omega_F
=(\operatorname{curl}_{S^2}G)\omega
+\omega\times(\partial_\xi G-\nabla_{S^2}f).
\]

Use the Hodge decomposition on \(S^2\),
\[
G=\nabla_{S^2}\psi+\omega\times\nabla_{S^2}\chi,
\]
and expand in spherical harmonics. The \(\ell=0\) radial mode vanishes by periodicity and the divergence constraint. Since \(F\) is \(S\)-periodic, the log-Fourier frequencies are \(k=2\pi n/S\), \(n\in\mathbb Z\). For a mode \(e^{ik\xi}Y_{\ell m}\), put
\[
\lambda=\ell(\ell+1)\ge2,\qquad x=k^2\ge0.
]
For the coupled radial/gradient sector, the divergence constraint gives
\[
b=\frac{1+ik}{\lambda}a
\]
when \(f=aY_{\ell m}\) and \(\psi=bY_{\ell m}\). The curl-to-field squared-norm ratio is
\[
\frac{(\lambda+x)^2+x}{\lambda+1+x}\ge\frac43.
\]
Indeed,
\[
3((\lambda+x)^2+x)-4(\lambda+1+x)
=(3\lambda+2)(\lambda-2)+(6\lambda-1)x+3x^2\ge0.
\]
For the co-gradient sector the ratio is \(\lambda+x\ge2\). Orthogonality therefore yields
\[
\boxed{
\int_0^S\!\!\int_{S^2}|\Omega_F|^2
\ge\frac43\int_0^S\!\!\int_{S^2}|F|^2
=\frac43\Gamma_2>0.
}
\]
Write the left-hand integral as \(\Gamma_\omega\).

For every phase \(\theta\), polar coordinates give
\[
\begin{aligned}
\|\nabla_z\times G_\theta\|_{L^2(\mathcal A)}^2
&=\int_0^S e^{-\eta}H_\omega(\theta+\eta)\,d\eta\\
&\ge e^{-S}\int_0^S H_\omega(\theta+\eta)\,d\eta\\
&=e^{-S}\Gamma_\omega.
\end{aligned}
\]
Thus \(m_0=e^{-S/2}\Gamma_\omega^{1/2}>0\) satisfies
\[
\|\nabla_z\times G_\theta\|_{L^2(\mathcal A)}\ge m_0
\quad\text{for every }\theta.
\]

## 5. Weak-\(H^1\) transfer to the actual profile

Because \(F\in W^{1,\infty}\) and is \(S\)-periodic in \(\xi\), translations in \(\xi\) are continuous in \(H^1\). Consequently \(\theta\mapsto G_\theta\) is continuous in \(H^1(\mathcal A)\), and its phase family modulo the full period \(S\) is compact.

There are \(R_*>0\) and \(m_*=m_0/2>0\) such that
\[
\|\nabla_z\times V_{s,R}\|_{L^2(\mathcal A)}
\ge m_*
\]
for every \(R\ge R_*\) and every \(s\).

Otherwise, there would be \(R_n\to\infty\) and phases \(s_n\) with
\[
\|\nabla_z\times V_{s_n,R_n}\|_2<m_0/2.
\]
Reduce \(\theta_n=\log R_n-s_n/2\) modulo \(S\) and pass to a subsequence with \(\theta_n\to\theta_*\). Compactness gives
\[
G_{\theta_n}\to G_{\theta_*}\quad\text{strongly in }H^1(\mathcal A).
\]
The uniform tail error gives \(V_{s_n,R_n}\to G_{\theta_*}\) strongly in \(L^2\), and the uniform \(H^1\) bound gives weak \(H^1\) convergence along a subsequence. The weak limit must be \(G_{\theta_*}\), so
\[
\nabla\times V_{s_n,R_n}
\rightharpoonup\nabla\times G_{\theta_*}
\quad\text{in }L^2(\mathcal A).
\]
Weak lower semicontinuity contradicts
\[
\|\nabla\times G_{\theta_*}\|_2\ge m_0,\qquad
\limsup_n\|\nabla\times V_{s_n,R_n}\|_2\le m_0/2.
\]

Since
\[
\nabla_z\times V_{s,R}(z)
=R^2(\nabla_y\times W)(s,Rz),
\]
the change of variables \(y=Rz\) gives
\[
\boxed{
\|\nabla_y\times W(s)\|_{L^2(A_R)}
\ge m_*R^{-1/2},\qquad
A_R=\{R<|y|<e^S R\},
}
\]
for all \(R\ge R_*\) and all \(s\). No estimate on \(\nabla E\), no \(C^1\) tail expansion, and no third derivative of \(W\) is used.

## 6. Transfer to the finite-energy tracked solution

Let \(U(s,y)\) be the similarity-coordinate solution from Theorem 1.1. Its tracking estimate is
\[
\|\nabla_y(U(s)-W(s))\|_2\le Ce^{-\kappa s}.
\]
Since \(|\nabla\times v|\le\sqrt2|\nabla v|\),
\[
\|\nabla\times(U-W)\|_2\le\sqrt2Ce^{-\kappa s}.
\]

Fix \(R_0\ge R_*\). For all sufficiently large \(s\),
\[
\|\nabla_y\times U(s)\|_{L^2(A_{R_0})}
\ge \frac{m_*}{2\sqrt{R_0}}=:c_0>0.
\]

Put \(\tau=T-t\), \(x=x_0+\sqrt{\tau}\,y\), and \(u(t,x)=\tau^{-1/2}U(s,y)\). Then
\[
\omega(u)(t,x)=\tau^{-1}\omega(U)(s,y),
\]
and
\[
\boxed{
\|\omega(u(t))\|_{L^2(x_0+\sqrt{\tau}A_{R_0})}
\ge c_0\tau^{-1/4}.
}
\]
The physical shell has volume \(\tau^{3/2}|A_{R_0}|\), so
\[
\boxed{
\|\omega(u(t))\|_{L^\infty(x_0+\sqrt{\tau}A_{R_0})}
\ge c_1\tau^{-1}.
}
\]
The same lower bound holds on the containing ball \(B_{e^S R_0\sqrt{\tau}}(x_0)\). It holds at every sufficiently late time, not merely along a sequence of times.

This is a conditional local Type-I vorticity lower bound. It does not assert that the maximizing points are fixed in space, nor does it supply a Type-I upper bound.

## 7. Verification boundary

This improvement depends on:
1. The uniform velocity-level far-field expansion with \(O(r^{-3}(1+\log r))\) error.
2. The \(W^{1,\infty}\) regularity and full \(S\)-period of the limiting trace \(F\), derived from the stated \(W,\nabla W\) bounds; the half-period symmetry is used only through its twisted covariance and the resulting \(L\)-periodicity of scalar angular moments.
3. The nonvanishing \(\Gamma_3>0\), proved by the ESS endpoint obstruction in Section 2; its suitability and terminal local-energy passage still require independent review.
4. The spherical Hodge/Fourier spectral inequality.
5. Uniform \(H^1\) bounds for the rescaled actual profiles and weak lower semicontinuity.
6. The whole-space \(\dot H^1\) tracking estimate of Theorem 1.1.

It does not depend on \(|\nabla E|\lesssim r^{-4}\) or on \(|\nabla^3W|\lesssim r^{-4}\). The certificate and its interval-arithmetic verification remain separate, decisive gates.

## References

- L. Alpöge and T. Buckmaster, [*Finite-time blow-up for the Navier--Stokes equations*](https://github.com/tristanbuckmaster/navier-stokes), 2026, Theorem 1.1 and Remark 1.2.
- L. Escauriaza, G. Seregin and V. Šverák, *\(L_{3,\infty}\)-solutions of the Navier--Stokes equations and backward uniqueness*, Russian Mathematical Surveys 58 (2003), 211--250, DOI: 10.1070/RM2003v058n02ABEH000609.

## Status

Conditional analytic derivation with the half-period covariance corrected. Independent review of the projected-tail estimate, ESS endpoint passage, spectral decomposition, and compactness transfer remains required. The accompanying arithmetic/scaling tests check exact algebraic identities and similarity exponents only; they are not a proof of the PDE lemmas or the computer-assisted profile.


## 8. Executed checks (2026-12-06)

The following commands were run at low priority with `nice -n 19` and `ionice -c3`:

- `python3 -B research/test_ns_dss_vorticity_weak_h1_transfer_20261206.py`: PASS, 1,024 exact spectral samples, an exact twisted-period witness, and the stated scaling exponents.
- `python3 -B research/test_ns_dss_fixed_shell_typei_20261206.py`: PASS, all 7 existing fixed-shell tests.

These checks verify algebraic identities and scaling bookkeeping only. They do not verify the PDE tail estimate, the spherical spectral decomposition for the actual profile, the weak-compactness transfer, the tracking theorem, or the authors' numerical certificate.
