# Pressure dipole controlled by the DSS tail Hodge defect

## Scope

This is a whole-space, conditional tail estimate. It concerns the global Riesz pressure associated with a smooth divergence-free field whose far-field velocity has a homogeneous degree -1 tail. It is not a construction of a Navier–Stokes profile and does not prove blowup.

Let
[
a(y)=|y|^{-1}A(\theta),\qquad \theta=y/|y|,
]
where
[
A=A_r\theta+A_T,\qquad A_r+\operatorname{div}_{S^2}A_T=0.
]
Assume a smooth divergence-free extension satisfies
[
W(y)=a(y)+O(|y|^{-2})
]
with differentiated remainders sufficient to pass the stress boundary limit below. Set
[
h=\partial_i\partial_j(W_iW_j),\qquad \Delta q=-h,
]
and choose the global Riesz pressure
[
q(y)=\frac1{4\pi}\int_{\mathbb R^3}\frac{h(z)}{|y-z|}\,dz.
]
Assume the differentiated tail remainder satisfies
[
\partial^\alpha(W-a)=O(|y|^{-2-|\alpha|}),\qquad |\alpha|\leq2.
]
The first moment below is a **spherical principal value**, not an assertion that
\(\int |y|\,|h(y)|\,dy\) is finite:
[
d=\frac1{4\pi}\lim_{R\to\infty}\int_{|y|<R}y\,h(y)\,dy.
]
This is the coefficient of the degree-one far-field pressure,
[
q_1(y)=\frac{d\cdot\theta}{|y|^2}+O(|y|^{-3}).
]

To justify this convention, write
[
h_4=\partial_i\partial_j(a_i a_j)=|y|^{-4}H(\theta).
]
Apply the stress boundary formula on an annulus
\(R_1<|y|<R_2\), so no integration through the singular origin is involved.
For the exactly homogeneous field \(a\), every term on \(|y|=R\) has
total scaling degree zero and the boundary functional is independent of
\(R\). Subtracting the inner and outer boundary terms gives
[
0=\int_{R_1<|y|<R_2}y\,h_4(y)\,dy
=\log(R_2/R_1)\int_{S^2}\theta\,H(\theta)\,d\omega.
]
Hence
[
\int_{S^2}\theta\,H(\theta)\,d\omega=0.
]
Thus the degree-one spherical harmonic of the leading \(|y|^{-4}\) source
vanishes. The differentiated remainder assumption gives
\(h-h_4=O(|y|^{-5})\), so the degree-one component of \(h\) has an
absolutely convergent radial first moment. If that component is written
\(h_1(r,\theta)=g(r)\cdot\theta\), the degree-one part of the global
Riesz potential is
[
q_1(r,\theta)=
\left[
\frac1{3r^2}\int_0^r\rho^3g(\rho)\,d\rho
+\frac r3\int_r^\infty g(\rho)\,d\rho
\right]\cdot\theta.
]
The second term is \(O(r^{-3})\), and the first has coefficient
\(\frac13\int_0^\infty\rho^3g(\rho)\,d\rho=d\). This proves the
stated pressure-dipole expansion and explains why spherical truncation is
the correct moment convention for a critical \(|y|^{-1}\) velocity tail.

Define the angular kinetic and vorticity-tail masses
[
L_A=\int_{S^2}|A|^2\,d\omega,
\qquad
V_A=\int_{S^2}|\mathcal C A|^2\,d\omega,
]
where
[
\nabla\times(|y|^{-1}A(\theta))
=|y|^{-2}\mathcal C A(\theta).
]
Let
[
D_A=V_A-\frac43L_A.
]

## Theorem

Let (A_{\rm St}) be the orthogonal projection of (A) onto the degree-one poloidal subspace
[
A_{\rm St}(b)=b+(b\cdot\theta)\theta,
\qquad b\in\mathbb R^3.
]
The sharp spherical Hodge stability estimate gives
[
\|A-A_{\rm St}\|_{L^2(S^2)}^2
\leq\frac32D_A.
]
The global pressure dipole obeys
[
\boxed{
|d|\leq\frac{3\sqrt6}{4\pi}
\sqrt{L_A D_A}.
}
]
Equivalently, when (L_A>0),
[
\boxed{
D_A\geq\frac{8\pi^2}{27}
\frac{|d|^2}{L_A}.
}
]

In particular, exact saturation of the (4/3) Hodge bound forces the global pressure dipole to vanish. A nonzero pressure dipole requires a strictly positive angular Hodge defect.

## Proof

### 1. Global pressure moment as a tail functional

Because W is divergence-free,
[
h=\partial_i\partial_j(W_iW_j).
]
Twice integrating by parts on (B_R) gives
[
\int_{B_R}y_kh\,dy
=
\int_{\partial B_R}
\left(
y_kn_i\partial_j(W_iW_j)
-n_jW_kW_j
\right)dS.
]
Write (a=r^{-1}A(\theta)). Its convective derivative has the form
[
(a\cdot\nabla)a=r^{-3}b(\theta),
\qquad
b=-A_rA+(A_T\cdot\nabla_{S^2})A.
]
Its radial component is
[
b_r=-A_r^2+A_T\cdot\nabla_{S^2}A_r-|A_T|^2.
]
The differentiated (O(r^{-2})) remainder contributes (o(1)) to the boundary integral. Therefore
[
\int y_kh\,dy
=
\int_{S^2}(\theta_kb_r-A_kA_r)\,d\omega.
]
Use
[
\operatorname{div}_{S^2}A_T=-A_r,
\qquad
\nabla_{S^2}\theta_k=e_k-\theta_k\theta
]
and integrate the (A_T\cdot\nabla_{S^2}A_r) term by parts. The result is
[
\boxed{
4\pi d_k
=
-\int_{S^2}
\left(\theta_k|A|^2+2A_rA_{T,k}\right)d\omega.
}
]

### 2. The equality profile has zero pressure dipole

For
[
A_{\rm St}(b)=b+(b\cdot\theta)\theta,
]
the radial component is (b\cdot\theta), while the tangential component is
[
A_{T,\rm St}=b-(b\cdot\theta)\theta.
]
The integrand in the pressure moment is odd under (\theta\mapsto-\theta). Hence
[
d(A_{\rm St})=0.
]

### 3. Control by the Hodge remainder

Set (E=A-A_{\rm St}). Subtract the zero Stokeslet moment from the moment formula. Pointwise,
[
\big||A|^2-|A_{\rm St}|^2\big|
\leq (|A|+|A_{\rm St}|)|E|,
]
and
[
|A_rA_T-A_{r,\rm St}A_{T,\rm St}|
\leq (|A|+|A_{\rm St}|)|E|.
]
Since (|\theta|=1), integration and Cauchy–Schwarz yield
[
4\pi|d|
\leq
3(\|A\|_2+\|A_{\rm St}\|_2)\|E\|_2
\leq6\sqrt{L_A}\,\|E\|_2.
]
The Hodge stability estimate gives
[
4\pi|d|
\leq6\sqrt{L_A}\sqrt{\frac32D_A}
=3\sqrt6\sqrt{L_AD_A}.
]
This proves both inequalities.

## Exact example

Take (\mu=\cos\theta), (P_2(\mu)=(3\mu^2-1)/2), and
[
\psi(\mu)=\mu+P_2(\mu),
\qquad
A_r=-\Delta_{S^2}\psi=9\mu^2+2\mu-3,
\qquad
A_T=\nabla_{S^2}\psi.
]
A smooth divergence-free extension is obtained by taking
[
W=\nabla\times(\chi(r)V),
\qquad
V=\sin\theta(1+3\mu)e_\phi,
]
with a smooth radial cutoff that vanishes near the origin and equals one for (r\geq2). This extension has the prescribed (r^{-1}A) tail. It is an example for the pressure and tail identities, not a Navier–Stokes profile.

Exact angular integration gives
[
L_A=\frac{208\pi}{5},
\qquad
V_A=\frac{2752\pi}{15},
\qquad
D_A=128\pi,
\qquad
d_z=-4.
]
Thus the pressure dipole is nonzero when the Hodge defect is positive. The theorem gives the lower bound
[
D_A\geq\frac{40\pi}{351},
]
which is satisfied by this example.

## Interpretation and limitations

- The exact Stokeslet equality mode has zero global pressure dipole.
- A nonzero global pressure dipole quantitatively measures departure from that equality mode.
- The estimate is a necessary condition for smooth whole-space tails with global Riesz pressure and the stated moment/decay assumptions.
- It does not establish that any such tail extends to an exact similarity profile.
- It does not imply finite-time blowup or rule out the unforced blowup claim.
- The periodic-domain pressure problem requires a separate formulation.

The next useful step is to combine this defect lower bound with certified profile data and the log-periodic (l=1) pressure-flux identity, while keeping the global pressure normalization explicit.
