# A nonzero pressure resonance can occur at every subleading DSS order

**Date:** 2026-12-05  
**Status:** analytic algebraic lemma with exact-rational regression checks; not a Navier–Stokes profile or blow-up construction.

## 1. Statement

Let \(k\ge1\), \(r=|\mathbf x|\), \(\mathbf x=(x,y,z)\), and
\[
H_{2k}(x,y)=\operatorname{Re}(x+iy)^{2k},\qquad
U(\mathbf x)=\frac{e_3}{r}+\frac{z\mathbf x}{r^3},
\]
\[
V_k(\mathbf x)=\nabla\!\left(\frac{H_{2k}(x,y)}{r^{4k}}\right)\times e_2.
\]
Then:
- \(U\) and \(V_k\) are divergence-free;
- \(U\) is homogeneous of degree \(-1\);
- \(V_k\) is homogeneous of degree \(-1-2k\).

Define the bilinear pressure source
\[
S_k=\partial_i\partial_j(U_i(V_k)_j+(V_k)_iU_j).
\]
Its azimuthal Fourier mode \(m=2k+1\) is exactly
\[
\boxed{
\Pi_{m=2k+1}S_k
=-8k^2\,r^{-4k-5}\operatorname{Re}(x+iy)^{2k+1}
=-8k^2\,r^{-2k-4}Y_{2k+1}(\theta),
}
\]
where
\[
Y_{2k+1}(\theta)=\operatorname{Re}(\theta_1+i\theta_2)^{2k+1}
\]
is a nonzero spherical harmonic of degree \(2k+1\).

Thus, for every \(k\ge1\), there is a divergence-free homogeneous pair of the required orders whose cross-pressure source has a nonzero component in the \(k\)-th resonant pressure channel.

## 2. Divergence and homogeneity

For \(U=e_3/r+z\mathbf x/r^3\),
\[
\nabla\cdot(e_3/r)=-z/r^3,\qquad
\nabla\cdot(z\mathbf x/r^3)=z/r^3,
\]
so \(\nabla\cdot U=0\).

Put \(g_k=H_{2k}/r^{4k}\). Since \(V_k=\nabla g_k\times e_2\),
\[
\nabla\cdot V_k=0.
\]
The scalar \(g_k\) has degree \(-2k\), hence \(V_k\) has degree \(-1-2k\).

## 3. Exact cross-source calculation

For divergence-free \(U,V_k\), differentiating the cross tensor and relabeling indices gives
\[
S_k=2\,\partial_i U_j\,\partial_j(V_k)_i.
\]
Write \(\lambda=-1-2k\), the homogeneity degree of \(V_k\). Direct contraction with
\[
\partial_i U_j
=-\frac{(e_3)_j x_i}{r^3}
+\frac{(e_3)_i x_j}{r^3}
+\frac{z\delta_{ij}}{r^3}
-\frac{3zx_ix_j}{r^5}
\]
and Euler's identity \(\mathbf x\cdot\nabla V_k=\lambda V_k\) yields
\[
S_k=2\left[
-r^{-3}(x\,g_{k,zz}-z\,g_{k,xz})
-\lambda r^{-3}g_{k,x}
-3\lambda z r^{-5}(xg_{k,z}-zg_{k,x})
\right].
\]
Using \(g_k=H_{2k}r^{-4k}\) and differentiating,
\[
\boxed{
S_k=
2(2k+1)\frac{H_{2k,x}}{r^{4k+3}}
-(20k+6)\frac{z^2H_{2k,x}}{r^{4k+5}}
-16k^2\frac{xH_{2k}}{r^{4k+5}}.
}
\]

Now
\[
H_{2k,x}=2k\operatorname{Re}(x+iy)^{2k-1},
\]
so the first two terms have azimuthal order \(2k-1\), not \(2k+1\). The identity
\[
xH_{2k}
=\frac12\operatorname{Re}(x+iy)^{2k+1}
+\frac12(x^2+y^2)\operatorname{Re}(x+iy)^{2k-1}
\]
shows that the \(m=2k+1\) component of \(xH_{2k}\) is exactly one half of \(\operatorname{Re}(x+iy)^{2k+1}\). Therefore the resonant coefficient is \(-16k^2/2=-8k^2\), as claimed.

## 4. Pressure consequence

For the log-cylinder pressure coefficient at order \(k\), use
\[
\mathcal L_k
=\partial_{\eta\eta}-(3+4k)\partial_\eta
 +(2+6k+4k^2)+\Delta_{\mathbb S^2}.
\]
At \(l=2k+1\),
\[
2+6k+4k^2=l(l+1),\qquad
\Delta_{\mathbb S^2}Y_l=-l(l+1)Y_l,
\]
so
\[
\mathcal L_k(\eta Y_l)=-(4k+3)Y_l.
\]
With the convention \(\mathcal L_kP_k=-S_k\), the resonant source above requires
\[
\boxed{
P_k^{\mathrm{res}}
=-\frac{8k^2}{4k+3}\,\eta Y_{2k+1}.
}
\]
The corresponding physical pressure term is \(r^{-2-2k}\eta Y_{2k+1}\); its gradient is \(O(r^{-3-2k}\log r)\). For \(k\ge1\), this is lower order than a leading \(O(r^{-3})\) pressure-gradient bound.

## 5. Interpretation and limitations

This proves that **incompressibility by itself does not force the resonant pressure projection to vanish at any subleading order**. A proof that assumes all higher pressure coefficients are log-free needs additional profile-specific identities.

The construction is a family of bilinear homogeneous coefficient pairs: \(U\) is fixed and \(V_k\) depends on \(k\). It does not assert that all these fields occur simultaneously in one expansion. Neither field has been shown to satisfy the nonlinear Navier–Stokes profile recurrence, the finite-energy matching conditions, or the stability/certificate constraints.

The actual profile equations may impose further cancellations; alternatively, logarithmic pressure terms may be required and may be compatible with the leading decay assumptions. The next task is to evaluate this resonant functional on coefficients satisfying the full profile recurrence.

**No Navier–Stokes solution, finite-time singularity, or Clay-problem resolution is claimed.**

## 6. Reproducibility

The accompanying `check_dss_all_order_pressure_resonance.py`:
- uses only the Python standard library and exact rational arithmetic;
- constructs \(U,V_k\) and differentiates the cross source directly;
- verifies divergence, homogeneity, and equality with the closed-form source;
- extracts the highest azimuthal mode and checks its coefficient \(-8k^2\);
- checks the pressure resonance and secular coefficient for \(k=1,\ldots,8\).
