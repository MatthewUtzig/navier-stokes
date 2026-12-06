# Endpoint Lorentz–Schatten upgrade for the DSS monodromy approximation

**Date:** 2026-12-06  
**Status:** conditional functional-analytic improvement; not a profile-existence result, certificate verification, or blow-up proof.  
**Follows:** PR #882 (Hilbert–Schmidt finite-rank approximation), PR #885 (Schatten-4 improvement), and the smooth-coefficient cutoff estimate in \`DSS_MONODROMY_L2_CUTOFF_RATE_20261206_GPT62.md\`.

## 1. Main result

The localized restriction map has the endpoint weak-Schatten estimate
\[
J_R:\dot H^1_{\rm div}(\mathbb R^3)\to L^2(B_R),
\qquad
s_n(J_R)\le C_J R\,n^{-1/3}.
\]
Thus \(J_R\in\mathfrak S_{3,\infty}\), not merely \(\mathfrak S_p\) for each fixed \(p>3\).

Combining this with the Hilbert–Schmidt Oseen factor gives an
\(\mathfrak S_{6/5,2}\) bound for the truncated monodromy correction. Its
singular values therefore have an \(N^{-5/6}\) tail. With the
\(O(R^{-1})\) spatial-cutoff error and \(O(\varepsilon^{1/2})\) short-lag
error already derived in the smooth-coefficient cutoff note, balancing yields
\[
\boxed{
\inf_{\operatorname{rank}G\le N}
\|\mathcal C-G\|_{X\to X}=O(N^{-5/24}).
}
\]
This improves the \(N^{-3/16}\) estimate of PR #885 and attains the endpoint
of this particular Hilbert–Schmidt/weak-Schatten factorization without a
logarithmic loss. It is not an optimality theorem for the full monodromy
operator.

## 2. Endpoint weak-Schatten estimate for the restriction map

Let \(X=\dot H^1_{\rm div}(\mathbb R^3)\), with
\(\|f\|_X=\|\nabla f\|_2\), and define
\[
J_R f=f|_{B_R}.
\]
For \(R=1\), factor \(J_1=iT\), where
\[
T:X\to H^1(B_1),\qquad Tf=f|_{B_1},
\]
and \(i:H^1(B_1)\hookrightarrow L^2(B_1)\) is the compact embedding.
Sobolev gives
\[
\|Tf\|_{H^1(B_1)}
\le (1+|B_1|^{1/3}C_S)\|f\|_X.
\]

For completeness, the singular-value estimate for \(i\) follows from a
bounded extension \(E:H^1(B_1)\to H^1(Q)\) to a fixed cube \(Q\). Partition
\(Q\) into \(O(M^3)\) cubes of side \(O(M^{-1})\), and let \(P_M\) be the
piecewise-constant cell-average projection. Poincaré gives
\[
\|g-P_Mg\|_{L^2(Q)}
\le C M^{-1}\|g\|_{H^1(Q)}.
\]
The map \(f\mapsto(P_ME f)|_{B_1}\) has rank \(O(M^3)\), so the approximation
numbers, hence the singular values, obey
\[
s_n(i)\le C n^{-1/3}.
\]
The vector-valued case changes only the fixed multiplicity. Consequently
\[
s_n(J_1)\le C_J n^{-1/3},
\qquad
\|J_1\|_{\mathfrak S_{3,\infty}}
:=\sup_{n\ge1}n^{1/3}s_n(J_1)\le C_J.
\]

The scaling maps
\[
S_R f(x)=R^{-1/2}f(x/R),\qquad
T_R g(x)=R^{-3/2}g(x/R)
\]
are respectively isometric on \(X\) and unitary from \(L^2(B_1)\) to
\(L^2(B_R)\), and satisfy \(J_RS_R=R\,T_RJ_1\). Therefore
\[
\boxed{
\|J_R\|_{\mathfrak S_{3,\infty}}\le C_JR.
}
\tag{1}
\]

## 3. Product lemma: \(\mathfrak S_2\cdot\mathfrak S_{3,\infty}
\subset\mathfrak S_{6/5,2}\)

For a compact operator \(T\), use the Lorentz–Schatten norm
\[
\|T\|_{\mathfrak S_{6/5,2}}^2
:=\sum_{k\ge1} k^{2/3}s_k(T)^2.
\]
This is a Banach ideal (equivalent standard norms may be used).

Let \(A\in\mathfrak S_2\) and \(B\in\mathfrak S_{3,\infty}\), and put
\(b=\sup_n n^{1/3}s_n(B)\). The singular-value product inequality gives
\[
s_{2n-1}(AB)\le s_n(A)s_n(B)\le b\,n^{-1/3}s_n(A).
\]
One way to see the first inequality is to take codimension-\((n-1)\)
subspaces on which \(A\) and \(B\) attain their \(n\)-th singular-value
bounds; intersect the \(B\)-good subspace with the preimage of the
\(A\)-good subspace. The intersection has codimension at most \(2n-2\),
so the min–max characterization gives the \(2n-1\) bound.

Since \(s_{2n}(AB)\le s_{2n-1}(AB)\), pairing the terms \(2n-1,2n\)
yields
\[
\begin{aligned}
\|AB\|_{\mathfrak S_{6/5,2}}^2
&\le \sum_{n\ge1}
\big((2n-1)^{2/3}+(2n)^{2/3}\big)
b^2n^{-2/3}s_n(A)^2\\
&\le 2^{5/3}b^2\sum_{n\ge1}s_n(A)^2.
\end{aligned}
\]
Hence
\[
\boxed{
\|AB\|_{\mathfrak S_{6/5,2}}
\le 2^{5/6}\|A\|_{\mathfrak S_2}
\|B\|_{\mathfrak S_{3,\infty}}.
}
\tag{2}
\]

For any \(T\in\mathfrak S_{6/5,2}\), monotonicity of its singular values
and summation over \(k=\lceil N/2\rceil,\ldots,N\) give
\[
\boxed{
s_N(T)\le 2^{5/6}N^{-5/6}
\|T\|_{\mathfrak S_{6/5,2}}.
}
\tag{3}
\]
Thus the best rank-\(N\) approximation in operator norm has an
\(O(N^{-5/6})\) error.

## 4. Apply the product lemma to the truncated monodromy

Use the notation of PR #882 and the smooth-coefficient cutoff note.
For \(\tau=t_1-t'\ge\varepsilon\), define
\[
A_{\tau,t'}:L^2(B_R)\to X,\qquad
A_{\tau,t'}f=\widetilde K_\tau(u_R(t'),f).
\]
The Oseen kernel estimate and vector-potential cutoff give
\[
\|A_{\tau,t'}\|_{\mathfrak S_2}
\le C_O C_{\rm cut}R^{1/2}\tau^{-7/4}.
\]
Also, by (1) and \(\|H(t')\|_{X\to X}\le U_*\),
\[
\|J_RH(t')\|_{\mathfrak S_{3,\infty}}
\le C_J R U_*.
\]
The integrand factors as \(A_{\tau,t'}J_RH(t')\). Equation (2) therefore
gives
\[
\|A_{\tau,t'}J_RH(t')\|_{\mathfrak S_{6/5,2}}
\le
2^{5/6}C_OC_{\rm cut}C_JU_*R^{3/2}\tau^{-7/4}.
\]

The ideal \(\mathfrak S_{6/5,2}\) is separable and Banach. Strong
measurability follows by finite-rank approximation of the
Hilbert–Schmidt factor, as in PR #882: finite-rank coefficients are weakly
measurable under strong continuity of \(H(t')\), and separability gives
strong measurability. Thus the truncated time integral is a Bochner
integral in this ideal. Including the factor \(2\lambda^{1/4}\) and
\[
\int_\varepsilon^{t_1}\tau^{-7/4}\,d\tau
\le\frac43\varepsilon^{-3/4}
\]
gives
\[
\boxed{
\|\mathcal C_{R,\varepsilon}\|_{\mathfrak S_{6/5,2}}
\le
\frac83\,2^{5/6}\lambda^{1/4}
C_OC_{\rm cut}C_JU_*R^{3/2}\varepsilon^{-3/4}.
}
\tag{4}
\]

Combining (3) and (4), there is a rank-\(N\) operator \(G_N\) with
\[
\|\mathcal C_{R,\varepsilon}-G_N\|_{X\to X}
\le C R^{3/2}\varepsilon^{-3/4}(N+1)^{-5/6}.
\tag{5}
\]

## 5. Balanced finite-rank rate

The smooth-coefficient cutoff estimate supplies
\[
\|\mathcal C-\mathcal C_{R,\varepsilon}\|_{X\to X}
\le C_1R^{-1}+C_2\varepsilon^{1/2}.
\]
Together with (5),
\[
\|\mathcal C-G_N\|
\le C_1R^{-1}+C_2\varepsilon^{1/2}
+C_3R^{3/2}\varepsilon^{-3/4}(N+1)^{-5/6}.
\tag{6}
\]

Choose
\[
R=N^{5/24},\qquad \varepsilon=N^{-5/12}.
\]
For sufficiently large \(N\), \(R\ge1\) and \(0<\varepsilon<t_1\).
The three terms in (6) are all \(O(N^{-5/24})\), since
\[
R^{-1}=N^{-5/24},\qquad
\varepsilon^{1/2}=N^{-5/24},
\]
and
\[
R^{3/2}\varepsilon^{-3/4}N^{-5/6}
=N^{5/16+5/16-5/6}=N^{-5/24}.
\]
Therefore
\[
\boxed{
\inf_{\operatorname{rank}G\le N}
\|\mathcal C-G\|_{X\to X}=O(N^{-5/24}).
}
\]

## 6. Limits and outstanding obligations

- This is conditional on the exact DSS profile bounds, vector-potential
  cutoff estimates, and bounded linearized evolution.
- The Oseen Hilbert–Schmidt kernel estimate and its time-integrability
  assumptions are inherited from PR #882.
- The \(O(R^{-1})+O(\varepsilon^{1/2})\) truncation estimate is inherited
  from the smooth-coefficient cutoff note and remains conditional on its
  stated profile/vector-potential hypotheses.
- The finite-rank factors and their residual still require validated
  numerical enclosures before any Floquet eigenvalue count can be certified.
- This does not construct a DSS profile, supply the missing certificate,
  prove a Floquet instability, or establish Navier–Stokes blow-up.

**Research classification:** endpoint Lorentz–Schatten improvement of the
conditional monodromy approximation; no complete blow-up proof.
