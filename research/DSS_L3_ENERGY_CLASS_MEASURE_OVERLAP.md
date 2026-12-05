# Energy-class convergence-in-measure bridge for DSS L3 phase overlap

**Date:** 2026-12-05  
**Parent:** \`DSS_L3_LOCAL_INTERPOLATION_BRIDGE.md\`, \`DSS_L3_ENDPOINT_UNIFORM_INTEGRABILITY.md\`  
**Status:** conditional phase-overlap theorem; no profile construction or blow-up theorem.

## 1. Key observation

The nonextendibility argument needs positive-measure overlap with a high-\(L^3\) profile phase set. It does **not** require the stronger conclusion
\[
\int_{I_n}\|U(s)-W(s)\|_{L^3(B_R)}^3\,ds\to0.
\]
It is enough that the scalar function \(s\mapsto\|U(s)-W(s)\|_{L^3(B_R)}\) converges to zero in measure on each similarity period.

That weaker conclusion follows directly from local \(L^2\) tracking and a bounded energy-class \(L^2_sH^1_x\) tracking moment. No \(q>3\) moment and no cubic uniform-integrability hypothesis are needed for the phase-overlap step.

## 2. Setup

Let \(P,R>0\), \(I_n=[nP,(n+1)P]\), and \(v_n(s)=U(s)-W(s)\). Define
\[
a_n(s)=\|v_n(s)\|_{L^2(B_{2R})},\qquad
b_n(s)=\|v_n(s)\|_{H^1(B_{2R})},
\]
\[
A_n(R)=\int_{I_n}a_n(s)^2\,ds,\qquad
B_n(R)=\int_{I_n}b_n(s)^2\,ds.
\]
Assume
\[
A_n(R)\to0,\qquad \sup_n B_n(R)\le B_R<\infty.
\]
Let \(C_R\) be a local Sobolev constant such that
\[
\|f\|_{L^6(B_R)}\le C_R\|f\|_{H^1(B_{2R})}.
\]

## 3. Quantitative convergence-in-measure theorem

**Theorem.** For every threshold \(\eta>0\),
\[
\boxed{
\left|\left\{s\in I_n:
\|v_n(s)\|_{L^3(B_R)}\ge\eta\right\}\right|
\le
C_R\eta^{-2}\sqrt{A_n(R)B_n(R)}.}\tag{1}
\]
In particular, the \(L^3(B_R)\) error converges to zero in measure on the similarity periods.

**Proof.** Interpolation gives
\[
\|v_n(s)\|_{L^3(B_R)}^2
\le
\|v_n(s)\|_{L^2(B_R)}
\|v_n(s)\|_{L^6(B_R)}
\le C_R a_n(s)b_n(s).
\]
On the set where the \(L^3\) norm is at least \(\eta\), its square is at least \(\eta^2\). Therefore
\[
\eta^2|\{\|v_n\|_3\ge\eta\}|
\le C_R\int_{I_n}a_n(s)b_n(s)\,ds.
\]
Cauchy–Schwarz yields
\[
\int_{I_n}a_nb_n\,ds
\le
\left(\int_{I_n}a_n^2\,ds\right)^{1/2}
\left(\int_{I_n}b_n^2\,ds\right)^{1/2}.
\]
Combining these inequalities proves (1). Since \(A_n(R)\to0\) and \(B_n(R)\) is uniformly bounded, the right-hand side tends to zero. QED.
## 4. Positive-measure phase-overlap corollary

Suppose the candidate profile has a measurable high phase set \(E_M\subset[0,P)\) with
\[
|E_M|=\delta_M>0,\qquad
\|W(s)\|_{L^3(B_{R_M})}>\frac{3M}{2}
\quad\text{for a.e. }s\in E_M.
\]
Apply (1) with \(R=R_M\) and \(\eta=M/2\). The bad-time set satisfies
\[
\left|\left\{s\in I_n:
\|U(s)-W(s)\|_{L^3(B_{R_M})}\ge M/2\right\}\right|
\le
4C_{R_M}M^{-2}\sqrt{A_n(R_M)B_n(R_M)}
\longrightarrow0.
\]
For all sufficiently large \(n\), this measure is at most \(\delta_M/2\). Hence
\[
\left|\left\{s\in E_M+nP:
\|U(s)-W(s)\|_{L^3(B_{R_M})}<M/2\right\}\right|
\ge\delta_M/2.
\]
On this overlap set,
\[
\|U(s)\|_{L^3(B_{R_M})}
\ge \|W(s)\|_{L^3(B_{R_M})}
-\|U(s)-W(s)\|_{L^3(B_{R_M})}>M.
\]
Thus the positive-measure phase-overlap conclusion follows under energy-class \(L^2_sH^1_x\) control alone.

## 5. Why this avoids the cubic-moment obstruction

The earlier \(q>3\) and endpoint-uniform-integrability bridges prove the stronger space-time statement
\[
\int_{I_n}\|U-W\|_{L^3(B_R)}^3\,ds\to0.
\]
The shear-flow obstruction shows that this stronger integral need not vanish under energy-class bounds: large \(L^3\) errors can concentrate on time sets of vanishing measure.

The phase-overlap argument only needs those bad-time sets to shrink. Estimate (1) gives exactly that and is consistent with the shear-flow example. The stronger interpolation results remain useful when full \(L^3_sL^3_x\) convergence is independently needed, but they are unnecessary for this particular nonextendibility gate.

## 6. Remaining PDE obligation and scope

The theorem is purely functional. Its application to the candidate DSS construction still requires proving, on every fixed local ball \(B_{2R}\),
\[
\int_{I_n}\|U-W\|_{L^2(B_{2R})}^2\,ds\to0,
\qquad
\sup_n\int_{I_n}\|U-W\|_{H^1(B_{2R})}^2\,ds<\infty.
\]
The first is the existing tracking input. The second is now the only moment bound needed for phase overlap; it must be established in similarity variables and must not be inferred automatically from the unweighted physical-time energy inequality.

**Classification:** a weaker, energy-class sufficient condition for the positive-measure phase-overlap/nonextendibility step. It does not construct the DSS profile, establish the two tracking hypotheses for the candidate solution, verify the external certificate, or prove blow-up.
