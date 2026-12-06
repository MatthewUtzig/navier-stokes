# Pressure resonance in the cubic far-field profile equation

**Date:** 2026-12-05
**Status:** exact spherical-harmonic solvability condition for a homogeneous pressure ansatz; source projection not yet evaluated for the candidate profile.

## 1. Pressure Poisson equation

For a smooth divergence-free velocity, taking the divergence of the unforced Navier–Stokes equation gives
\[
-\Delta q=\partial_iW_j\,\partial_jW_i.
\]
Let the leading velocity tail be
\[
a(y)=r^{-1}A(\theta),\qquad r=|y|,\quad \theta=y/r,
\]
and suppose the leading pressure has the homogeneous form
\[
q(y)=r^{-2}Q(\theta)+o(r^{-2}).
\]
Define the angular source
\[
G_A(\theta)=r^4\partial_i a_j(y)\,\partial_j a_i(y),
\]
which is independent of \(r\) by homogeneity. Since the scalar Laplacian satisfies
\[
\Delta(r^\lambda Q(\theta))
=r^{\lambda-2}\big(\lambda(\lambda+1)Q+\Delta_{S^2}Q\big),
\]
the pressure equation at order \(r^{-4}\) becomes
\[
\boxed{-(\Delta_{S^2}+2)Q=G_A.}
\]

## 2. The degree-one spherical-harmonic resonance

On a spherical harmonic of degree \(\ell\),
\[
-(\Delta_{S^2}+2)Y_{\ell m}
=\big(\ell(\ell+1)-2\big)Y_{\ell m}.
\]
The eigenvalue vanishes exactly at \(\ell=1\). Therefore a smooth angular solution \(Q\) to the pure-power pressure ansatz exists only if
\[
\boxed{\Pi_{\ell=1}G_A=0,}
\]
where \(\Pi_{\ell=1}\) is orthogonal projection onto the three-dimensional space of degree-one spherical harmonics.

This is a genuine solvability condition for the homogeneous pressure ansatz. It must be checked from the actual angular field \(A\); it cannot be inferred from the pointwise decay \(|a|=O(r^{-1})\).

## 3. Logarithmic pressure if the compatibility condition fails

For \(Y_1\) of degree one,
\[
\Delta(r^{-2}\log r\,Y_1)=-3r^{-4}Y_1.
\]
Consequently, if the degree-one component of the source is \(g_1Y_1\), the corresponding pressure term is
\[
q_{\log}(y)=\frac{g_1}{3}r^{-2}\log r\,Y_1(\theta),
\]
because \(-\Delta q_{\log}=g_1r^{-4}Y_1\).

Thus failure of the degree-one compatibility condition forces a logarithmic correction to the pressure asymptotics (up to homogeneous harmonic terms and the chosen normalization). Its gradient is of order \(r^{-3}\log r\), so the pure-power cubic expansion used in the resonant equation must then be modified.

## 4. Relation to the resonant velocity correction

The cubic velocity coefficient equation from `RESONANT_CUBIC_FAR_FIELD_EQUATION.md` uses a pure-power pressure coefficient \(Q\). Before solving that equation, one must:

1. Compute \(G_A\) from the candidate angular velocity field.
2. Project \(G_A\) onto the three degree-one harmonics.
3. Prove the projection vanishes, or include the required logarithmic pressure term.
4. Solve the remaining spherical elliptic equation with a fixed pressure normalization.
5. Substitute the pressure into the degree-\(-3\) velocity correction.

This check is prior to any attempt to infer a sign for the renormalized energy.

## 5. Scope and caveats

The calculation assumes a sufficiently differentiable homogeneous leading tail and a pressure expansion whose leading order is \(r^{-2}\). It does not show that the degree-one source projection is nonzero for any admissible profile. The projection may vanish due to divergence-free structure or additional symmetries; that must be proved for the specific profile class.

**Conclusion:** the leading pressure equation has a degree-one angular resonance. The pure-power cubic far-field ansatz therefore carries an explicit three-component compatibility condition. If it fails, logarithmic pressure terms enter at the same stage and alter the next-order profile analysis.


## 6. Reconciliation with the formal profile hypotheses

The pinned Lean profile structure in `navier-stokes-interface-audit/lean/Breakdown/Profile/StatementsSlice.lean` defines `IsSimilarityProfile` with the uniform bounds
\[
\|D^jW(s,y)\|\le C(1+|y|)^{-j-1},\qquad j=0,1,2,
\]
and
\[
\|\nabla q(s,y)\|\le C(1+|y|)^{-3}.
\]
The same definition requires smoothness, the similarity residual equation, and incompressibility. The pressure-gradient bound is an explicit hypothesis; it is not derived merely from the velocity decay in that structure. The source implementation is in `Breakdown/Profile/Slice.lean`, where the pressure-gradient estimate is used directly in the similarity-derivative bound.

This gives a useful conditional test. If a leading homogeneous velocity tail \(a=r^{-1}A(\theta)\) exists with enough derivative convergence to pass to the pressure Poisson equation, then a nonzero degree-one component of \(G_A\) would force an \(r^{-2}\log r\) pressure term. Its gradient is of order \(r^{-3}\log r\), which violates the formal uniform \(C(1+r)^{-3}\) pressure-gradient bound. Hence any such asymptotic leading field compatible with the formal profile hypotheses must satisfy \(\Pi_{\ell=1}G_A=0\).

Important limitation: the formal profile structure supplies upper bounds, not the homogeneous asymptotic expansion \(W=r^{-1}A+o(r^{-1})\), nor convergence of derivatives to a limiting angular field. The compatibility condition is therefore not yet an unconditional theorem about the profile. First prove existence of the leading angular trace and convergence strong enough to pass to the pressure Poisson equation; only then apply the degree-one projection test.


## 7. The degree-one compatibility condition is automatic for a homogeneous divergence-free velocity

The apparent three-component obstruction in Section 2 can be resolved without knowing the detailed angular profile. Let
\[
a(r\theta)=r^{-1}A(\theta),\qquad \nabla\cdot a=0,
\]
and set
\[
N=(a\cdot\nabla)a.
\]
Since \(\nabla\cdot a=0\),
\[
N_i=\partial_j(a_i a_j)=r^{-3}B_i(\theta)
\]
for some angular vector field \(B\).

Fix \(0<r_1<r_2\). The divergence theorem on the annulus gives
\[
\begin{aligned}
\int_{r_1<|y|<r_2}N_i\,dy
&=\int_{|y|=r_2}a_i(a\cdot\theta)\,dS
 -\int_{|y|=r_1}a_i(a\cdot\theta)\,dS\\
&=\int_{S^2}A_iA_r\,d\theta
 -\int_{S^2}A_iA_r\,d\theta=0,
\end{aligned}
\]
because \(a_i(a\cdot\theta)=r^{-2}A_iA_r\) and the surface measure is \(r^2d\theta\). On the other hand, homogeneity gives
\[
\int_{r_1<|y|<r_2}N_i\,dy
=\log(r_2/r_1)\int_{S^2}B_i\,d\theta.
\]
Hence
\[
\boxed{\int_{S^2}B(\theta)\,d\theta=0.}
\]

Now the angular pressure source is
\[
G_A=r^4\nabla\cdot N
=-B_r+\operatorname{div}_{S^2}B_T,
\]
where \(B=B_r\theta+B_T\) and \(B_T\cdot\theta=0\). For each coordinate function \(\theta_k\),
\[
\begin{aligned}
\int_{S^2}G_A\theta_k\,d\theta
&=-\int_{S^2}B_r\theta_k\,d\theta
 -\int_{S^2}B_T\cdot\nabla_{S^2}\theta_k\,d\theta\\
&=-\int_{S^2}(B_r\theta_k+B_{T,k})\,d\theta
=-\int_{S^2}B_k\,d\theta=0.
\end{aligned}
\]
The coordinate functions span the degree-one spherical harmonics. Therefore
\[
\boxed{\Pi_{\ell=1}G_A=0}
\]
for every sufficiently smooth, exactly homogeneous, divergence-free degree-\(-1\) velocity field.

**Consequence:** the degree-one Fredholm compatibility condition for the pure-power pressure equation is automatic for such a leading tail. The logarithmic pressure term in Section 3 is not forced by the quadratic Navier–Stokes pressure source in this homogeneous divergence-free setting. A degree-one harmonic component of \(Q\) remains in the kernel and is fixed only by the pressure normalization or additional matching conditions.

This strengthens the earlier conditional pressure analysis: the resonance is real at the level of the spherical operator, but its forcing is orthogonal to the resonant space by a flux identity. The proof still requires an actual leading homogeneous tail and enough derivative convergence to pass from the profile to this limiting field; the formal upper decay bounds alone do not produce that tail.

For the specific Alpöge–Buckmaster profile, the remaining homogeneous dipole Q_1=b(s)·θ is also eliminated by the exact rotations about y_3 and y_1; see RESONANT_CUBIC_PRESSURE_SYMMETRY_CLOSURE.md. This is a separate symmetry argument: the annular flux identity proves source orthogonality, while the two spatial symmetries remove the kernel itself.
