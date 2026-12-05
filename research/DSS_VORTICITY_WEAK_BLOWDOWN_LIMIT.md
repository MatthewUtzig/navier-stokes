# Weak blow-down limits for DSS vorticity tails

**Status:** conditional compactness theorem derived from first-derivative tail bounds  
**Target:** three-dimensional backward discretely self-similar Navier–Stokes profiles  
**Purpose:** obtain a far-field log-periodic structure without assuming pointwise decay of \(D^2W\) or \(D^3W\).

## 1. Hypotheses

Let \(W(s,y)\) be a smooth divergence-free profile on
\(\mathbb R_s\times\{|y|>R_0\}\) satisfying
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\tag{1}
\]
and the DSS relation
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in SO(3).
\tag{2}
\]
Assume only the first-order far-field estimates
\[
|W(s,y)|\le C r^{-1},\qquad
|\nabla W(s,y)|\le C r^{-2},\qquad r=|y|\ge R_0,
\tag{3}
\]
uniformly in \(s\). No pointwise estimate on \(D^2W\) or \(D^3W\) is assumed.

Let \(\Omega=\nabla\times W\). Then \(|\Omega|\le Cr^{-2}\).

## 2. Logarithmic rescaling

Set \(r=e^\tau\), \(\theta=y/r\in S^2\), and define
\[
A(s,\tau,\theta)=rW(s,r\theta),\qquad
B(s,\tau,\theta)=r^2\Omega(s,r\theta).
\tag{4}
\]
Hypotheses (3) imply
\[
\|A\|_{L^\infty}+\|\nabla_{\tau,\theta}A\|_{L^\infty}
+\|B\|_{L^\infty}\le C_1.
\tag{5}
\]
In particular, \(A\) is uniformly \(W^{1,\infty}\) on logarithmic cylinders, while \(B\) is uniformly \(L^\infty\).

Taking curl of (1) gives
\[
\partial_s\Omega+\Omega+\frac12(y\cdot\nabla)\Omega
-\nu\Delta\Omega+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W=0.
\tag{6}
\]
The pressure is absent.

For a scalar component, the identity
\[
\Delta(r^{-2}B)
=r^{-4}\left(
\partial_{\tau\tau}B-3\partial_\tau B+2B+\Delta_{S^2}B
\right)
\tag{7}
\]
holds componentwise. Define the second-order cylinder operator
\[
\mathcal L_2
=\partial_{\tau\tau}-3\partial_\tau+2+\Delta_{S^2}.
\]
Also define the first-order cylinder operators
\[
\mathcal D_2B:=r^3\nabla_y(r^{-2}B),\qquad
\mathcal D_1A:=r^2\nabla_y(r^{-1}A).
\tag{8}
\]
Their coefficients are smooth functions of \(\theta\), independent of \(r\). In particular, \(\mathcal D_1A\) is bounded by (3), while \(\mathcal D_2B\) is interpreted distributionally.

The exact transformed vorticity equation is
\[
\boxed{
\left(\partial_s+\frac12\partial_\tau\right)B
=e^{-2\tau}
\left[
\nu\mathcal L_2B
-A\cdot\mathcal D_2B
+B\cdot\mathcal D_1A
\right].
}
\tag{9}
\]
The convection term is meaningful in distributions: since
\(\nabla\cdot W=0\), it can be integrated by parts once, placing the derivative on the bounded Lipschitz coefficient \(A\) and on the test function.

## 3. Vanishing of the rescaled residual in distributions

Let \(\tau_n\to+\infty\), and define translated fields
\[
A_n(s,\sigma,\theta)=A(s,\tau_n+\sigma,\theta),\qquad
B_n(s,\sigma,\theta)=B(s,\tau_n+\sigma,\theta).
\tag{10}
\]
On every compact cylinder in \((s,\sigma,\theta)\), (5) gives uniform bounds
\[
\|A_n\|_{L^\infty_s W^{1,\infty}_{\sigma,\theta}}\le C_K,\qquad
\|B_n\|_{L^\infty}\le C_K.
\tag{11}
\]
Equation (9) becomes
\[
\left(\partial_s+\frac12\partial_\sigma\right)B_n
=\mathcal E_n,
\tag{12}
\]
where \(\mathcal E_n\) contains the factor \(e^{-2(\tau_n+\sigma)}\).

For every compact cylinder \(K\) and every
\(\varphi\in C_c^\infty(K)\), integration by parts gives
\[
|\langle\mathcal E_n,\varphi\rangle|
\le C_K e^{-2\tau_n}\|\varphi\|_{W^{2,1}(K)}.
\tag{13}
\]
The three terms are controlled as follows:

- **Diffusion:** move the two derivatives in \(\mathcal L_2B_n\) onto
  \(e^{-2\sigma}\varphi\); only the \(L^\infty\) bound on \(B_n\) is used.
- **Convection:** integrate \(\mathcal D_2B_n\) by parts once; use the
  \(W^{1,\infty}\) bound on \(A_n\) and the \(L^\infty\) bound on \(B_n\).
- **Stretching:** \(B_n\cdot\mathcal D_1A_n\) is bounded in \(L^\infty\).

Thus \(\mathcal E_n\to0\) in distributions. This step does not require
pointwise estimates for \(\nabla\Omega\), \(\Delta\Omega\), \(D^2W\), or \(D^3W\).

## 4. Weak tangent-profile theorem

**Theorem.** Under (1)–(3), for every sequence \(\tau_n\to+\infty\) there is a subsequence, still denoted \(\tau_n\), and a field
\[
B_\infty\in L^\infty_{\mathrm{loc}}
(\mathbb R_s\times\mathbb R_\sigma\times S^2)
\]
such that
\[
B_n\rightharpoonup^\ast B_\infty
\quad\text{locally in }L^\infty,
\tag{14}
\]
and
\[
\boxed{
\left(\partial_s+\frac12\partial_\sigma\right)B_\infty=0
}
\quad\text{in distributions.}
\tag{15}
\]

**Proof.** The uniform \(L^\infty\) bound on \(B_n\) gives local weak-* compactness. Estimate (13) shows that the right-hand side of (12) converges to zero in distributions. Passing to the limit in (12) proves (15). \(\square\)

The general distributional solution of (15) is
\[
B_\infty(s,\sigma,\theta)=F(\sigma-s/2,\theta)
\tag{16}
\]
for some \(F\in L^\infty_{\mathrm{loc}}(\mathbb R_\xi\times S^2)\).

The DSS relation passes exactly to the weak-* limit:
\[
B_\infty(s+S,\sigma,\theta)
=QB_\infty(s,\sigma,Q^{-1}\theta).
\tag{17}
\]
Substituting (16) into (17) yields the twisted log-periodicity
\[
\boxed{
F(\xi+S/2,\theta)=Q^{-1}F(\xi,Q\theta).
}
\tag{18}
\]
For \(Q=I\), the tangent vorticity profile is periodic in log-radius with
period \(S/2\). For a nontrivial DSS rotation, it is periodic modulo the
rotation.

## 5. Interpretation

This theorem gives a subsequential far-field structure for the vorticity
using only the first-derivative bounds (3):

1. Every large-radius sequence has a weak-* tangent subsequence.
2. Every such tangent solves a linear transport equation in similarity time
   and logarithmic radius.
3. Every tangent inherits the DSS rotation and therefore has twisted
   log-periodicity in \(\log r\).
4. Different sequences \(\tau_n\) may produce different \(F\); uniqueness of
   the far-field tangent is not asserted.

The limit may be zero. To prove a nonzero tail, one needs a lower bound or
information from the validated profile certificate. The result does not
establish a pointwise asymptotic expansion, a global energy identity, or
finite-time blow-up.

## 6. Why this improves the pointwise-tail route

A pointwise characteristic-limit argument would require control of
\(|\nabla\Omega|\) and \(|\Delta\Omega|\), hence higher derivatives of \(W\).
The weak blow-down argument instead transfers derivatives to compactly
supported test functions. The small factor \(e^{-2\tau_n}\) then forces the
nonlinear and viscous residuals to vanish in distributions.

This avoids assuming that first-derivative decay automatically implies
second- or third-derivative decay. Such an implication is not available from
the pointwise bounds (3) alone.

## 7. Next proof obligations

1. Check that the precise DSS profile theorem supplies the uniform bounds
   (3) on the entire exterior region and the rotation relation (2).
2. Obtain a nontrivial lower bound for at least one vorticity tangent \(F\),
   or use the certificate to rule out the zero-tangent alternative.
3. Reconstruct velocity tangents from vorticity tangents, controlling the
   curl-free harmonic component.
4. Use the twisted log-periodic tangent structure to evaluate the complete
   cutoff fluxes, including pressure and the similarity-drift boundary term.

The theorem is a conditional structural result for candidate DSS profiles,
not an independent verification of any claimed blow-up construction.


## Velocity-level refinement

The companion note `DSS_VELOCITY_TANGENT_LIOUVILLE.md` uses the vorticity transport limit, incompressibility, and a harmonic Liouville lemma to show that every compatible velocity tangent is itself transported. It also proves zero log-period-averaged leading drift for the tangent profile, while keeping the passage to the original quadratic cutoff flux as a separate compactness problem.
