# DSS profile-to-physical L3 transfer from a measurable set of phases

**Date:** 2026-12-05  
**Status:** conditional transfer theorem; removes time-continuity of the profile from the earlier transfer arguments. This is not a profile construction or a blow-up theorem.

## 1. Improvement

The earlier transfer argument used continuity of \(s\mapsto W(s)|_{B_R}\) in local \(L^3\) to turn one large phase into an interval of large phases. That regularity is unnecessary.

The period-integrated logarithmic lower bound already implies that the profile has large local \(L^3\) norm on a **positive-measure set of phases**. Relative periodicity repeats this set every period. A tracking error tending to zero uniformly for all sufficiently late similarity times transfers the lower bound to the physical solution on positive-measure time sets.

Thus the transfer requires only measurability and finite local \(L^3\) norm almost everywhere, not time-continuity of the profile.

## 2. Hypotheses

Let \(P,K,R_*>0\). Assume:

1. \(W\) is measurable in similarity time with \(W(s)|_{B_R}\in L^3(B_R)\) for almost every \(s\), for each finite \(R\).
2. The centered-ball \(L^3\) norm is \(P\)-periodic:
   \[
   \|W(s+P)\|_{L^3(B_R)}=\|W(s)\|_{L^3(B_R)}
   \quad\text{for a.e. }s.
   \]
   Orthogonal relative periodicity is sufficient.
3. For every \(R\ge R_*\),
   \[
   \int_0^P\|W(s)\|_{L^3(B_R)}^3\,ds
   \ge K\log(R/R_*).
   \]
4. \(U\) is defined for all sufficiently large \(s\), and for every fixed finite \(R\),
   \[
   \|U(s)-W(s)\|_{L^3(B_R)}\longrightarrow0
   \quad(s\to\infty).
   \]
   Global \(L^6(\mathbb R^3)\) convergence is a sufficient condition by finite-ball Hölder.
5. \(u\) is obtained from \(U\) by the critical Navier--Stokes similarity scaling
   \[
   u(t,x)=(T-t)^{-1/2}U\left(-\log(T-t),
       \frac{x-x_0}{\sqrt{T-t}}\right).
   \]

## 3. Theorem

Under hypotheses 1--5,
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]

### Proof

Fix \(M>0\). Choose \(R\ge R_*\) so large that
\[
\frac KP\log(R/R_*)>(2M)^3.
\]
Set \(f(s)=\|W(s)\|_{L^3(B_R)}^3\). The average of \(f\) on \([0,P]\) is greater than \((2M)^3\), hence greater than \((3M/2)^3\). Therefore the measurable set
\[
E=\{s\in[0,P]:\|W(s)\|_{L^3(B_R)}>3M/2\}
\]
has positive measure. Otherwise \(f\le(3M/2)^3\) almost everywhere and its average could not exceed that threshold.

By periodicity, the same lower bound holds on \(E+nP\) for every integer \(n\). Since \(R\) is fixed and the local tracking error tends to zero, there is \(S\) such that
\[
s\ge S\implies
\|U(s)-W(s)\|_{L^3(B_R)}<M/2.
\]
Choose \(n\) sufficiently large that \(E+nP\) lies after \(S\) and inside the domain of \(U\). Then for almost every \(s\in E+nP\),
\[
\|U(s)\|_{L^3(B_R)}
\ge\|W(s)\|_{L^3(B_R)}
-\|U(s)-W(s)\|_{L^3(B_R)}
>M.
\]

Let \(t(s)=T-e^{-s}\). This is a smooth strictly increasing diffeomorphism from similarity time to physical time, with derivative \(e^{-s}\). The image \(J_n=t(E+nP)\) has positive Lebesgue measure. More explicitly, because \(E\subset[0,P]\),
\[
|J_n|=\int_{E+nP}e^{-s}\,ds
\ge e^{-(n+1)P}|E|>0.
\]
The critical \(L^3\) scaling gives
\[
\|u(t(s))\|_{L^3(B_{R\sqrt{T-t(s)}}(x_0))}
=\|U(s)\|_{L^3(B_R)}.
\]
Thus the physical global \(L^3\) norm exceeds \(M\) on a positive-measure set \(J_n\). As \(n\to\infty\), these sets approach \(T\). Since \(M\) was arbitrary, the essential-supremum divergence follows. \(\square\)

## 4. Exact logical gain

The earlier continuity-based argument produces intervals of large phases and therefore positive-measure physical-time intervals. This theorem produces positive-measure phase sets and positive-measure physical-time sets, without requiring profile time-continuity.

The tracking hypothesis is also stated in its local form. It is enough that the \(L^3(B_R)\) tracking error tends to zero for each fixed \(R\). A global \(L^6\) error tending to zero implies this through
\[
\|g\|_{L^3(B_R)}
\le (4\pi/3)^{1/6}R^{1/2}\|g\|_{L^6(\mathbb R^3)}.
\]

## 5. What remains open

This theorem does not construct:

- a nonzero profile satisfying the logarithmic local \(L^3\) lower bound;
- a physical solution tracking that profile;
- smooth finite-energy unforced initial data;
- the pressure, energy, interface, and perturbative estimates needed by a full blow-up construction.

It is a conditional transfer implication only. It does not prove the unforced Navier--Stokes blow-up problem.

## 6. Reproducibility

Run:
\`\`\`sh
python3 research/check_dss_l3_measurable_phase_set.py
\`\`\`

The checker validates the averaging threshold, the positive-measure set implication, the period-shift selection, the physical-time Jacobian lower bound, and critical \(L^3\) scaling. It does not prove the analytic hypotheses or a PDE solution.
