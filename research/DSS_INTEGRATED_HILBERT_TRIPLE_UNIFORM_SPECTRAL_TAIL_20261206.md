# Uniform spectral-tail tightness from the Hilbert triple with only integrated enstrophy

Date: 2026-12-06  
Status: exact abstract compactness lemma plus a conditional vorticity estimate; not a blow-up theorem.

## Theorem (periodic Hilbert-triple spectral tails)

Let V=D(A^{1/2}) continuously and densely embed into H, with H identified with its dual and V' = D(A^{-1/2}), where A is a nonnegative self-adjoint frequency operator. Let f be P-periodic in phase and satisfy
[
f\in L^2(0,P;V),\qquad \partial_s f\in L^2(0,P;V').
]
Use the canonical continuous H-valued representative supplied by the Hilbert-triple embedding. Let Q_j be mutually orthogonal spectral projections onto dyadic bands [N_j,2N_j], N_j=2^jN_0, and define
[
K_j=\int_0^P\|A^{1/2}Q_jf(s)\|_H^2ds,
\qquad
M_j=\|\partial_s Q_jf\|_{L^2(0,P;V')}.
]
Then for every phase s0 and every band,
[
\|Q_jf(s_0)\|_H^2
\le 16 M_j\sqrt{K_j}
+\frac{32K_j}{P N_j^2}.
]
Consequently,
[
\boxed{
\sup_{s\in[0,P]}\|1_{[N_J,\infty)}(A)f(s)\|_H^2
\le
16\left(\sum_{j\ge J}M_j^2\right)^{1/2}
 \left(\sum_{j\ge J}K_j\right)^{1/2}
+\frac{32}{P N_J^2}\sum_{j\ge J}K_j.
}
]
Both right-hand terms tend to zero as J tends to infinity. Thus high-frequency H tails are uniformly tight using only integrated V-energy and an L2-in-time V' derivative; no uniform-in-phase V bound and no L-infinity-in-time V' derivative are needed.

## Proof of the one-band estimate

Fix a phase s0 and put a=||Q_jf(s0)||H. On the band [N_j,2N_j], the spectral inequalities are
[
\|Q_jg\|_{V'}\ge \frac{\|Q_jg\|_H}{2N_j},
\qquad
\|Q_jg\|_V\ge N_j\|Q_jg\|_H.
]
Let M_j be the L2-in-time V' derivative norm. Absolute continuity in V' and Cauchy–Schwarz imply
[
\|Q_j(f(s)-f(s_0))\|_{V'}\le M_j|s-s_0|^{1/2}.
]

If M_j>0, set delta=a^2/(16N_j^2M_j^2). When delta<=P/2, the initial V' norm is at least a/(2N_j), while the variation over a one-sided interval of length delta is at most a/(4N_j). Hence throughout that interval the V' norm is at least a/(4N_j). Since ||Q_jg||_{V'}<=||Q_jg||_H/N_j on the band, its H norm is at least a/4. The V norm is then at least N_j a/4, so
[
K_j\ge \delta N_j^2(a/4)^2
=\frac{a^4}{256M_j^2}.
]
Thus a^2<=16M_j sqrt(K_j).

If delta>P/2, the same variation estimate on a one-sided interval of length P/2 is strictly smaller than a/(4N_j). Therefore the H norm stays at least a/4 over length P/2, and
[
K_j\ge \frac{P N_j^2a^2}{32},
]
which gives the second term. If M_j=0, the band is constant in V', hence in H, and the same second estimate follows by integrating its constant V norm over one period.

Sum over j>=J. For the first terms, Cauchy–Schwarz gives
[
\sum_{j\ge J}16M_j\sqrt{K_j}
\le16(\sum M_j^2)^{1/2}(\sum K_j)^{1/2}.
]
For the second terms, N_j>=N_J. Orthogonality and the hypotheses make both dyadic tail sums finite and tending to zero. This proves the claim.

## Conditional Navier–Stokes vorticity application

For a sufficiently regular divergence-free unforced solution on R^3, write Omega=curl u. Suppose on the phase interval
[
\Omega\in L^\infty_sL^2_y\cap L^2_sH^1_y,
\qquad
u\in L^\infty_sL^6_y,
\qquad
\nabla u\in L^\infty_sL^2_y.
]
The vorticity equation is
[
\partial_s\Omega+\operatorname{div}(u\otimes\Omega)
=(\Omega\cdot\nabla)u+\nu\Delta\Omega.
]
Interpolation gives Omega in L2_s L3_y. Therefore:
- u tensor Omega belongs to L2_s L2_y, so its divergence belongs to L2_s H^-1_y;
- (Omega dot grad)u belongs to L2_s L^{6/5}_y, which embeds into L2_s H^-1_y;
- Delta Omega belongs to L2_s H^-1_y because grad Omega belongs to L2_s L2_y.

It follows that partial_s Omega belongs to L2_s H^-1_y. Combined with Omega in L2_s H1_y, the abstract theorem yields uniform-in-phase high-frequency L2 tightness of vorticity, without assuming sup_s ||Omega(s)||H1.

For a smooth finite-energy divergence-free velocity, the displayed L6 and gradient bounds follow from the Sobolev and div-curl estimates when sup_s ||Omega(s)||2 is finite. The substantive assumption is the integrated H1 bound on Omega.

## DSS boundary and limitations

For an exact DSS profile with orthogonal spatial monodromy, use rotation-invariant dyadic spectral bands. Orthogonal transformations preserve these bands and their Hilbert norms, so the endpoint identification is unitary.

The similarity-profile vorticity equation also contains dilation/drift terms. The physical-time vorticity estimate above does not automatically bound those terms in H^-1. A DSS application must separately prove that the full profile equation gives partial_s Omega in L2_sH^-1; it cannot discard or silently absorb the drift.

This lemma does not derive integrated enstrophy from the Leray energy inequality, construct a DSS profile, validate the Alpöge–Buckmaster certificate, or prove blow-up. It removes the unnecessary uniform-in-phase H1 assumption once the two Hilbert-triple integrability conditions are independently established.
