# Schatten-class upgrade for the DSS monodromy finite-rank rate

**Date:** 2026-12-06  
**Status:** conditional operator-ideal estimate; strengthens the finite-rank approximation, but does not prove profile existence or blow-up.

## 1. Main result

The Hilbert–Schmidt truncation in the preceding monodromy notes used only the operator norm of the local restriction map \(J_R:X\to L^2(B_R)\). A stronger estimate is available: the restriction map belongs to the Schatten class \(\mathfrak S_4\), with norm \(O(R)\). Combining this with the Hilbert–Schmidt Oseen kernel gives a Schatten-\(4/3\) bound for the truncated monodromy correction.

Together with the \(O(R^{-1})\) spatial cutoff error and \(O(\varepsilon^{1/2})\) short-lag error, this improves the balanced finite-rank approximation rate to
\[
\boxed{\inf_{\operatorname{rank}G\leq N}
\|\mathcal C-G\|_{X\to X}=O(N^{-3/16}).}
\]
More generally, every fixed \(p>3\) gives a rate \(O(N^{-(1/8+1/(4p))})\).

## 2. Schatten estimate for the local restriction map

Let \(X=\dot H^1_{\rm div}(\mathbb R^3)\), with norm \(\|f\|_X=\|\nabla f\|_2\), and define
\[
J_R:X\to L^2(B_R),\qquad J_Rf=f|_{B_R}.
\]
For \(R=1\), factor \(J_1=iT\), where
\[
T:X\to H^1(B_1),\qquad Tf=f|_{B_1},
\]
and \(i:H^1(B_1)\hookrightarrow L^2(B_1)\) is the compact Sobolev embedding. The Sobolev inequality gives
\[
\|Tf\|_{H^1(B_1)}
\leq \left(1+|B_1|^{1/3}C_S\right)\|f\|_X.
\]
The approximation numbers of the embedding \(i\) satisfy
\[
s_n(i)\leq C n^{-1/3}.
\]
For example, approximate an \(H^1\) function by its averages on a partition into \(O(M^3)\) cubes of side \(O(M^{-1})\); the Poincaré inequality gives an \(O(M^{-1})\) \(L^2\) error. Hence
\[
s_n(J_1)\leq C n^{-1/3},\qquad
\|J_1\|_{\mathfrak S_4}<\infty,
\]
because \(\sum_{n\geq1}n^{-4/3}<\infty\).

The scaling \(S_Rf(x)=R^{-1/2}f(x/R)\) is an isometry on \(X\), while \(T_Rg(x)=R^{-3/2}g(x/R)\) is unitary from \(L^2(B_1)\) to \(L^2(B_R)\). They satisfy
\[
J_RS_R=R\,T_RJ_1.
\]
Therefore
\[
\boxed{\|J_R\|_{\mathfrak S_4}
=R\|J_1\|_{\mathfrak S_4}\leq C_4R.}
\tag{1}
\]

The same argument gives \(J_R\in\mathfrak S_p\) and \(\|J_R\|_{\mathfrak S_p}\leq C_pR\) for every fixed \(p>3\).

## 3. Schatten-\(4/3\) bound for the truncated monodromy

Use the cutoff \(u_R\), linearized evolution \(H(t)\), and truncated correction
\[
\mathcal C_{R,\varepsilon}\chi
=2\rho_R^{-1}D_\lambda
\int_0^{t_1-\varepsilon}
K(t_1-t')(u_R(t'),H(t')\chi)\,dt'.
\]
Use the constants from the preceding kernel estimate: \(C_O\) satisfies
\[
\|\widetilde K_\tau(u,\cdot)\|_{\mathfrak S_2(L^2(B_R),X)}
\leq C_O\|u\|_2\tau^{-7/4},
\]
and \(C_{\rm cut}\) satisfies \(\sup_t\|u_R(t)\|_2\leq C_{\rm cut}R^{1/2}\).
For each lag \(\tau>0\), the extended Oseen kernel operator
\[
A_{\tau,t'}:L^2(B_R)\to X,\qquad
A_{\tau,t'}f=\widetilde K_\tau(u_R(t'),f),
\]
is Hilbert–Schmidt and satisfies
\[
\|A_{\tau,t'}\|_{\mathfrak S_2}
\leq C_O\|u_R(t')\|_2\tau^{-7/4}
\leq C_OC_{\rm cut}R^{1/2}\tau^{-7/4}.
\]
The integrand of \(\mathcal C_{R,\varepsilon}\) factors as
\[
A_{\tau,t'}J_RH(t').
\]
Schatten Hölder with \(1/(4/3)=1/2+1/4\), equation (1), and \(\|H(t')\|\leq U_*\) imply
\[
\|A_{\tau,t'}J_RH(t')\|_{\mathfrak S_{4/3}}
\leq C_OC_{\rm cut}C_4U_*R^{3/2}\tau^{-7/4}.
\]
Since \(\mathfrak S_{4/3}\) is a Banach ideal, integrate in time and use
\[
\int_\varepsilon^{t_1}\tau^{-7/4}\,d\tau
\leq\frac43\varepsilon^{-3/4}.
\]
Including the dilation factor \(2\lambda^{1/4}\) gives
\[
\boxed{
\|\mathcal C_{R,\varepsilon}\|_{\mathfrak S_{4/3}}
\leq
\frac83 C_OC_{\rm cut}C_4
\lambda^{1/4}U_*R^{3/2}\varepsilon^{-3/4}.
}
\tag{2}
\]

## 4. Improved finite-rank approximation

For \(T\in\mathfrak S_{4/3}\), its \((N+1)\)-st singular value satisfies
\[
s_{N+1}(T)\leq
\|T\|_{\mathfrak S_{4/3}}(N+1)^{-3/4}.
\]
Thus \(\mathcal C_{R,\varepsilon}\) has a rank-\(N\) approximation \(G_N\) with
\[
\|\mathcal C_{R,\varepsilon}-G_N\|_{X\to X}
\leq C_3R^{3/2}\varepsilon^{-3/4}(N+1)^{-3/4},
\]
where
\[
C_3=\frac83 C_OC_{\rm cut}C_4\lambda^{1/4}U_*.
\]

The smooth-coefficient Oseen estimate and vector-potential tail estimate from the preceding note give
\[
\|\mathcal C-\mathcal C_{R,\varepsilon}\|_{X\to X}
\leq C_1R^{-1}+C_2\varepsilon^{1/2}.
\]
Combining,
\[
\boxed{
\|\mathcal C-G_N\|_{X\to X}
\leq C_1R^{-1}
+C_2\varepsilon^{1/2}
+C_3R^{3/2}\varepsilon^{-3/4}(N+1)^{-3/4}.
}
\tag{3}
\]

## 5. Balanced rate

Choose
\[
R=N^{3/16},\qquad \varepsilon=N^{-3/8},
\]
for sufficiently large \(N\) so that \(\varepsilon<t_1\). Then
\[
R^{-1}=N^{-3/16},\qquad
\varepsilon^{1/2}=N^{-3/16},
\]
and
\[
R^{3/2}\varepsilon^{-3/4}N^{-3/4}
=N^{9/32+9/32-24/32}=N^{-3/16}.
\]
Therefore
\[
\boxed{\inf_{\operatorname{rank}G\leq N}
\|\mathcal C-G\|_{X\to X}=O(N^{-3/16}).}
\]

For general \(p>3\), Schatten Hölder gives
\[
\mathcal C_{R,\varepsilon}\in\mathfrak S_r,\qquad
\frac1r=\frac12+\frac1p.
\]
The rank tail is \(O(N^{-(1/2+1/p)})\), and balancing yields
\[
O\left(N^{-\left(\frac18+\frac{1}{4p}\right)}\right).
\]
The \(p=4\) choice gives the concrete \(N^{-3/16}\) estimate without taking the embedding constant close to its \(p=3\) threshold.

## 6. Limits and obligations

- The estimate is conditional on the exact DSS profile, the vector-potential cutoff bounds, and boundedness of the linearized evolution.
- The local Sobolev embedding and Schatten-Hölder steps are standard, but the full operator factorization and Bochner measurability should be checked in the final formal write-up.
- The constants \(C_O,C_{\rm cut},C_4,U_*\) must be bounded from the profile/certificate before numerical use.
- The finite-rank factors and residual still require validated interval computation.
- This improves the compact-operator approximation rate; it does not establish a Floquet eigenvalue, profile existence, or blow-up.

## References

DSS monodromy effective compactness note merged in MatthewUtzig/navier-stokes PR #882; follow-up smooth-coefficient cutoff estimate.

Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, version 20 November 2026, monodromy decomposition and vector-potential cutoff lemma.

**Research classification:** conditional Schatten-class strengthening of the monodromy approximation; no complete blow-up proof.
