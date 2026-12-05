# DSS coefficient recurrence and pressure-resonance solvability

**Date:** 2026-12-05  
**Status:** formal coefficient identities under a differentiable asymptotic expansion; not a profile-existence or blow-up theorem.

## 1. Similarity equation and expansion

Use the backward similarity variables
\[
s=-\log(T-t),\qquad y=\frac{x}{\sqrt{T-t}},
\qquad u(x,t)=(T-t)^{-1/2}W(y,s),
\qquad p(x,t)=(T-t)^{-1}P(y,s).
\]
The incompressible Navier–Stokes equation becomes
\[
\partial_sW+\frac12(y\cdot\nabla W+W)
=\nu\Delta W-(W\cdot\nabla)W-\nabla P,
\qquad \nabla\cdot W=0.
\]

For a formal exterior expansion, put \(r=|y|\), \(\theta=y/r\), and
\(\eta=\log r-s/2\), and write
\[
W(s,r\theta)\sim\sum_{k\ge0}r^{-1-2k}F_k(\eta,\theta),
\qquad
P(s,r\theta)\sim\sum_{k\ge0}r^{-2-2k}G_k(\eta,\theta).
\]
Here \(F_k\) is an ambient \(\mathbb R^3\)-valued angular field and \(G_k\) is scalar. The formulas below are coefficient identities provided the expansion and the required derivatives are controlled sufficiently to justify termwise matching.

## 2. Radial operators

For \(W_k=r^{-1-2k}F_k(\eta,\theta)\), direct differentiation gives
\[
\left[\partial_s+\frac12(y\cdot\nabla+1)\right]W_k
=-kW_k.
\]
The Laplacian acts componentwise on the ambient vector coefficient:
\[
\Delta W_k
=r^{-3-2k}\mathcal A_kF_k,
\qquad
\mathcal A_k
=(\partial_\eta-1-2k)(\partial_\eta-2k)+\Delta_{\mathbb S^2}.
\]

For the pressure coefficient,
\[
\Delta(r^{-2-2k}G_k)
=r^{-4-2k}\mathcal L_kG_k,
\]
where
\[
\boxed{
\mathcal L_k
=\partial_{\eta\eta}-(3+4k)\partial_\eta
 +(2+6k+4k^2)+\Delta_{\mathbb S^2}.
}
\]

The pressure-gradient operator is
\[
\nabla(r^{-2-2k}G_k)
=r^{-3-2k}\mathcal G_kG_k,
\quad
\mathcal G_kG_k
=\theta(\partial_\eta-2-2k)G_k+\nabla_{\mathbb S^2}G_k.
\]

## 3. Full velocity-coefficient recurrence

For \(a+b=k\), the nonlinear interaction has the same radial order as \(\Delta W_k\):
\[
(W_a\cdot\nabla)W_b
=r^{-3-2k}\mathcal N_{a,b},
\]
with
\[
\mathcal N_{a,b}
=(F_a\cdot\theta)(\partial_\eta-1-2b)F_b
 +(F_a-(F_a\cdot\theta)\theta)\cdot\nabla_{\mathbb S^2}F_b.
\]
The surface derivative acts componentwise on the ambient vector field.

Matching the coefficient of \(r^{-3-2k}\) in the similarity equation gives
\[
\boxed{
-(k+1)F_{k+1}
=\nu\mathcal A_kF_k
 -\sum_{a+b=k}\mathcal N_{a,b}
 -\mathcal G_kG_k.
}
\]
This is the coefficient recurrence that must be satisfied by an actual DSS profile. In particular, the pressure coefficient \(G_k\) depends on the **complete** quadratic sum over all pairs \(a+b=k\), not just one selected cross term.

The divergence constraint on each coefficient is
\[
(\partial_\eta+1-2k)F_{k,r}
 +\operatorname{div}_{\mathbb S^2}F_{k,T}=0,
\]
where \(F_{k,r}=F_k\cdot\theta\) and
\(F_{k,T}=F_k-F_{k,r}\theta\).

## 4. Pressure equation and resonant solvability

Taking the divergence of the similarity equation and using \(\nabla\cdot W=0\) gives
\[
\Delta P=-\partial_i\partial_j(W_iW_j).
\]
At coefficient order \(k\), define the full source
\[
\mathcal S_k(\eta,\theta)
=r^{4+2k}\,
\partial_i\partial_j
\sum_{a+b=k}W_{a,i}W_{b,j}.
\]
Then
\[
\boxed{\mathcal L_kG_k=-\mathcal S_k.}
\]

At spherical-harmonic degree \(l=2k+1\),
\[
2+6k+4k^2=(2k+1)(2k+2)=l(l+1),
\]
so the zero-frequency eigenvalue of \(\mathcal L_k\) vanishes. In particular,
\[
\mathcal L_k(\eta Y_l)=-(4k+3)Y_l.
\]
A nonzero resonant forcing therefore has a secular, nonperiodic particular solution. If the DSS ansatz requires \(G_k\) to be periodic in \(\eta\), the forcing must instead have zero projection onto the adjoint zero-Floquet kernel.

For trivial relative rotation, this condition is
\[
\boxed{
\Pi_{l=2k+1}
\left[
\frac1\tau\int_0^\tau\mathcal S_k(\eta,\cdot)\,d\eta
\right]=0,
}
\]
where \(\tau\) is the coefficient period in \(\eta\). With a nontrivial relative rotation, replace this by projection onto the fixed subspace of the induced degree-\(l\) rotation representation (equivalently, the adjoint zero-Floquet kernel for the covariant boundary condition).

## 5. Connection to the all-order algebraic construction

The all-order homogeneous pair in `DSS_ALL_ORDER_PRESSURE_RESONANCE_NONCANCELLATION_20261205.md` shows that a single divergence-free cross interaction can have a nonzero \(l=2k+1\) projection for every \(k\ge1\).

The full source \(\mathcal S_k\), however, contains every pair \((F_a,F_b)\) with \(a+b=k\). Other interactions and the actual velocity recurrence may cancel the selected pair. Thus the algebraic construction does not contradict existence of a DSS profile; it shows why the full recurrence and full quadratic sum must be checked.

## 6. Concrete certificate-audit procedure

For each order \(k\):
1. Recover all coefficient fields \(F_0,\ldots,F_k\), the DSS period, and the relative rotation from the candidate profile/certificate.
2. Form the complete sum \(\mathcal S_k\), retaining all pairs \(a+b=k\).
3. Project onto degree \(2k+1\) and the zero-Floquet/fixed-rotation subspace.
4. Compute an outward-rounded interval enclosure for this projection.
5. A strictly nonzero interval rules out a periodic pressure coefficient at that order; an interval containing zero is inconclusive until tightened or proved exactly zero.
6. Separately verify the vector recurrence for \(F_{k+1}\) and the remainder estimates needed to justify the asymptotic expansion.

**Limitations:** this is a formal asymptotic coefficient analysis. It does not establish that a candidate profile exists, that its expansion converges, or that a finite-time singularity occurs. The interval audit requires actual serialized coefficient data; no such certificate is assumed here.
