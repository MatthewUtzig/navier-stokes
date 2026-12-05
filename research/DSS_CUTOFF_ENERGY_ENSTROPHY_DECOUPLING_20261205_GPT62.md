# Energy–enstrophy decoupling in the DSS cutoff family

**Date:** 2026-12-05
**Status:** conditional scaling consequence of the smooth DSS profile and the vector-potential cutoff/correction construction.

## 1. Main result

For the smooth backward-DSS profile cutoff family \(u_0^{(R)}\), the kinetic energy grows linearly with cutoff radius while the initial enstrophy remains bounded above and below:
\[
\boxed{
\|u_0^{(R)}\|_2^2=\Theta(R),\qquad
\|\nabla u_0^{(R)}\|_2^2=\Theta(1),\qquad
\|\omega_0^{(R)}\|_2^2=\Theta(1).
}
\tag{1}
\]
Here \(\omega_0=\nabla\times u_0\), and the last equivalence uses \(\nabla\cdot u_0=0\) and the standard whole-space identity
\(\|\nabla u_0\|_2^2=\|\nabla\times u_0\|_2^2+\|\nabla\cdot u_0\|_2^2\).

The same family has \(\|u_0^{(R)}\|_3^3=\Theta(\log R)\), as established in the DSS cutoff \(L^p\) phase-diagram note. Thus large kinetic energy does not require large initial enstrophy in this construction.

## 2. DSS scaling of the gradient shell

Assume the spatial DSS relation
\[
u^*(0,\Lambda x)=\Lambda^{-1}Q\,u^*(0,x),\qquad \Lambda>1,
\]
with orthogonal monodromy. Differentiating gives a gradient scaling with amplitude \(\Lambda^{-2}\); the orthogonal actions on vector and spatial indices preserve the Frobenius norm.

Choose a base annulus \(A_g=\{r_g<|x|<\Lambda r_g\}\) outside the fixed support of the finite-dimensional correction space, with
\[
g_*:=\int_{A_g}|\nabla u^*(0,x)|^2\,dx>0.
\]
Such an annulus exists outside every fixed radius. Otherwise the smooth profile would be spatially constant on the entire exterior region; its decay would force it to vanish there, and DSS would then force the profile to vanish everywhere.

For \(A_{g,k}=\Lambda^k A_g\), change of variables gives
\[
\int_{A_{g,k}}|\nabla u^*(0,x)|^2\,dx
=\Lambda^{-k}g_*.
\tag{2}
\]
The exponent is \(3-4=-1\): the volume contributes \(\Lambda^{3k}\), and the squared gradient contributes \(\Lambda^{-4k}\).

## 3. Lower bound for the final smooth data

Let \(u_0^{(R)}=\bar u_R(0)+\gamma_R\), with \(\bar u_R=u^*(0)\) on \(B_{R/2}\), and \(\gamma_R\) supported in a fixed ball \(B_{R_E}\). Choose \(r_g>R_E\).

For every complete shell \(A_{g,k}\subset B_{R/2}\), the final datum equals the profile there. If
\[
N_R^g=\max\left\{0,\left\lfloor\log_\Lambda\frac{R}{2r_g}\right\rfloor\right\},
\]
then
\[
\|\nabla u_0^{(R)}\|_2^2
\geq
g_*\sum_{k=0}^{N_R^g-1}\Lambda^{-k}
=
g_*\frac{1-\Lambda^{-N_R^g}}{1-\Lambda^{-1}}.
\tag{3}
\]
For all sufficiently large \(R\), \(N_R^g\geq1\), so
\[
\|\nabla u_0^{(R)}\|_2^2\geq g_*>0.
\tag{4}
\]
As \(R\to\infty\), the shell lower bound approaches \(g_*/(1-\Lambda^{-1})\).

## 4. Uniform upper bound

The profile has finite \(\dot H^1\) norm: its gradient shell masses form the convergent geometric series in (2), and the fixed core is smooth. The explicit vector-potential estimate gives
\[
\|\bar u_R(0)-u^*(0)\|_{\dot H^1}
\leq K_\eta R^{-1/2}.
\]
The finite-dimensional correction map is uniformly bounded in \(\dot H^1\) on the prescribed stability neighborhood. Therefore, for fixed stability threshold \(\varepsilon_0\),
\[
\|\nabla u_0^{(R)}\|_2
\leq
\|\nabla u^*(0)\|_2+K_\eta R^{-1/2}+C_E\varepsilon_0
=O(1).
\tag{5}
\]
Equations (4)–(5) give \(\|\nabla u_0^{(R)}\|_2^2=\Theta(1)\).

The cutoff transition annulus is also consistent with this estimate. The derivative bounds on \(u^*\), its vector potential, and the cutoff give
\[
|\nabla\bar u_R(0,x)|\leq C/R^2
\quad (R/2\leq|x|\leq R).
\]
Its enstrophy contribution is at most
\[
\frac{7\pi R^3}{6}\frac{C^2}{R^4}=O(R^{-1}).
\tag{6}
\]
The fixed-support correction contributes only \(O(1)\).

## 5. Combine with the energy and critical-norm estimates

The \(L^p\) phase diagram gives
\[
\|u_0^{(R)}\|_2^2=\Theta(R),\qquad
\|u_0^{(R)}\|_3^3=\Theta(\log R).
\]
Together with (1), this yields
\[
\boxed{
\text{kinetic energy }\sim R,\quad
\text{initial enstrophy }\sim 1,\quad
\text{critical }L^3\text{ mass }\sim\log R.
}
\tag{7}
\]

This is a structural property of the cutoff family, not a claim that the subsequent flow has bounded enstrophy. Vortex stretching may amplify vorticity after \(t=0\); the result only quantifies the initial-data cost.

## 6. Scope and obligations

- Conditional on a nonzero smooth DSS profile with the stated orthogonal scaling and the Proposition 2.1 fixed-support correction.
- The result does not establish profile existence or verify the missing numerical certificate.
- The lower bound uses a nonzero gradient shell outside the correction support; it is not inferred merely from nonzero velocity.
- The statement is about the smooth-profile cutoff family, not automatically the separate weak-profile approximation route.

## 7. Exact-rational regression

Run:
\`\`\`sh
python3 -B -W error research/check_dss_energy_enstrophy_shells.py
\`\`\`
The checker verifies the geometric shell sums and cutoff-annulus scaling exponents. It does not verify the DSS PDE or profile existence.

## References

- Explicit vector-potential cutoff estimates: \`research/DSS_VECTOR_POTENTIAL_CUTOFF_EXPLICIT_CONSTANTS_20261205_GPT62.md\`
- DSS cutoff \(L^p\) phase diagram: \`research/DSS_CUTOFF_INITIAL_DATA_LP_PHASE_DIAGRAM_20261205_GPT62.md\`
- Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*: https://github.com/tristanbuckmaster/navier-stokes
