# Critical-L3 cost of the DSS cutoff initial data

**Date:** 2026-12-05
**Status:** conditional quantitative consequence of the smooth-profile DSS construction and the vector-potential cutoff estimate.
**Scope:** this concerns the paper's smooth-profile / Proposition 2.1 initial-data construction. Do not automatically transfer it to a different weak-profile approximation unless that approximation preserves the DSS annuli.

## 1. Setup

Let \(u^*(t,x)\) be a nonzero backward discretely self-similar profile solution at \(T=1\), smooth at \(t=0\), with spatial scale ratio \(\Lambda>1\) and an orthogonal monodromy. At \(t=0\), the DSS relation has the form
\[
u^*(0,\Lambda x)=\Lambda^{-1}Q\,u^*(0,x)
\tag{1}
\]
after fixing the convention for the orthogonal map \(Q\). The exact orientation of \(Q\) is immaterial below; only orthogonality and the amplitude factor \(\Lambda^{-1}\) are used.

Let \(A_*=\{x:r_*<|x|<\Lambda r_*\}\) be a base annulus outside the common support of the finite-dimensional correction space \(E\) in Proposition 2.1. Write
\[
m_*=\int_{A_*}|u^*(0,x)|^3\,dx.
\tag{2}
\]
Choose \(r_*\) so that \(m_*>0\). Such an annulus exists outside every fixed radius: a nonzero discretely self-similar smooth field cannot have compact support, since repeated application of (1) would force it to vanish everywhere.

By the change of variables \(x=\Lambda^k y\) and orthogonality of \(Q\),
\[
\int_{\Lambda^k A_*}|u^*(0,x)|^3\,dx
=\int_{A_*}|\Lambda^{-k}Q_k u^*(0,y)|^3\Lambda^{3k}\,dy
=m_*
\tag{3}
\]
for every integer \(k\geq0\). Thus every geometrically scaled shell carries the same critical \(L^3\) mass.

## 2. The cutoff datum preserves an increasing number of shells

Use the vector-potential cutoff from
\`DSS_VECTOR_POTENTIAL_CUTOFF_EXPLICIT_CONSTANTS_20261205_GPT62.md\`:
\[
\bar u_R(0)=\nabla\times(\eta_R A(0)),\qquad
\bar u_R(0)=u^*(0)\quad\text{on }B_{R/2},
\]
and \(\bar u_R(0)\) is supported in \(B_R\). Let
\[
u_0^{(R)}=\bar u_R(0)+\gamma_R,\qquad \gamma_R\in E.
\tag{4}
\]
Since \(E\) is finite dimensional and consists of compactly supported fields, there is a fixed \(R_E\) such that every \(\gamma_R\) is supported in \(B_{R_E}\). Choose \(r_*>R_E\). For every \(k\) satisfying
\[
\Lambda^{k+1}r_*\leq R/2,
\tag{5}
\]
the full shell \(\Lambda^kA_*\) lies in the region where \(\bar u_R=u^*\), and outside the support of \(\gamma_R\). Hence
\[
u_0^{(R)}=u^*(0)\quad\text{on }\Lambda^kA_*.
\]

The number of such full shells is exactly
\[
N_R=
\max\left\{0,\left\lfloor
\log_\Lambda\!\left(\frac{R}{2r_*}\right)
\right\rfloor\right\}.
\tag{6}
\]
Combining (3)–(6) gives the lower bound
\[
\boxed{\|u_0^{(R)}\|_{L^3}^3\geq m_*N_R.}
\tag{7}
\]

## 3. Matching upper bound: logarithmic asymptotics

The inner core and the correction contribute an \(R\)-independent amount: \(u^*(0)\) is smooth on fixed balls, and the Lipschitz correction map into the fixed finite-dimensional space \(E\) gives a uniform bound on \(\|\gamma_R\|_{L^3}\).

The full DSS shells contribute \(m_*N_R\). The one possible incomplete shell at the outer edge contributes at most \(m_*\). On the cutoff transition annulus \(R/2\leq|x|\leq R\), the pointwise estimate from the vector-potential cutoff proof is
\[
|\bar u_R(0,x)|\leq \frac{C_0(2+M_1)}R.
\]
Since this annulus has volume \(7\pi R^3/6\),
\[
\int_{R/2\leq|x|\leq R}|\bar u_R(0,x)|^3\,dx
\leq \frac{7\pi}{6}C_0^3(2+M_1)^3,
\tag{8}
\]
uniformly in \(R\). Therefore
\[
\boxed{\|u_0^{(R)}\|_{L^3}^3=m_*N_R+O(1)
=\frac{m_*}{\log\Lambda}\log R+O(1).}
\tag{9}
\]
The \(O(1)\) constant may depend on the profile, the chosen base annulus, the cutoff, and the correction space, but not on \(R\).

In particular,
\[
\|u_0^{(R)}\|_{L^3}\asymp(\log R)^{1/3}
\]
for this family, up to profile-dependent constants.

## 4. Combine with the \(\dot H^1\) stability radius

The explicit cutoff estimate gives
\[
\|\bar u_R(0)-u^*(0)\|_{\dot H^1}\leq K_\eta R^{-1/2}.
\]
Thus every
\[
R\geq R_{\min}:=\max\{1,K_\eta^2\varepsilon_0^{-2}\}
\tag{10}
\]
satisfies the Proposition 2.1 smallness requirement. There is no upper restriction on \(R\): increasing \(R\) only improves the \(\dot H^1\) approximation.

For \(R_{\min}\geq2r_*\), (7) yields
\[
\|u_0^{(R_{\min})}\|_3^3
\geq m_*
\left\lfloor
\log_\Lambda\!\left(
\frac{K_\eta^2}{2r_*\varepsilon_0^2}
\right)
\right\rfloor.
\tag{11}
\]
More importantly, for fixed \(\varepsilon_0>0\), one may take \(R\to\infty\) while retaining the stability condition. Equation (9) then shows that the construction produces smooth compactly supported blow-up data with arbitrarily large \(L^3\) norm.

The previous cutoff estimate gives \(\|u_0^{(R)}\|_2^2=O(R)\), while (9) gives \(\|u_0^{(R)}\|_3^3\sim(m_*/\log\Lambda)\log R\). This is a concrete energy/critical-norm trade-off:
\[
\boxed{\|u_0^{(R)}\|_2^2=O(R),\qquad
\|u_0^{(R)}\|_3^3=\Theta(\log R).}
\tag{12}
\]

## 5. Interpretation and limits

- The cutoff data remain finite-energy and smooth for each finite \(R\), while their critical \(L^3\) norm grows logarithmically as more DSS shells are retained.
- This is consistent with small-data \(L^3\) regularity: the construction is not a small-\(L^3\) construction. It gives a family whose \(L^3\) norm can be made arbitrarily large.
- The result explains why \(\dot H^1\)-closeness to the DSS profile does not control the critical \(L^3\) norm. The cutoff error decays like \(R^{-1/2}\), while each additional DSS shell contributes the same positive \(L^3\) mass.
- This is a conditional consequence of the smooth DSS profile and the finite-dimensional compactly supported correction in Proposition 2.1. It is not an independent existence proof for the profile and does not verify the missing certificate.
- Do not transfer (9) to the Lean weak-profile route without proving that its smooth approximating initial data preserve the same annuli and fixed-support correction structure.

## 6. Exact-rational shell-count regression

Run:
\`\`\`sh
python3 -B -W error research/check_dss_cutoff_critical_l3_shell_count.py
\`\`\`

The checker verifies the integer shell count, full-shell containment, and monotonicity for rational \(\Lambda,r_*,R\). It does not verify DSS symmetry or the analytic \(L^3\) mass identity.

## References

- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Proposition 2.1 and backward DSS profile: https://github.com/tristanbuckmaster/navier-stokes
- Explicit vector-potential cutoff constants: \`research/DSS_VECTOR_POTENTIAL_CUTOFF_EXPLICIT_CONSTANTS_20261205_GPT62.md\`
- All-phase critical-\(L^3\) profile analysis: \`research/DSS_LOG_PERIODIC_ALL_PHASE_CRITICAL_L3_DIVERGENCE_20261205.md\`
