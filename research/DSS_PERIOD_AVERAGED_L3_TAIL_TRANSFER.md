# Growing-annulus transfer of the period-averaged DSS \(L^3\) tail

**Date:** 2026-12-05
**Status:** conditional bridge theorem from a strong DSS profile to a physical singularity; not a profile construction or certificate verification.

## 1. Purpose

The repository already has two ingredients:

1. A strong-profile energy/trace theorem giving a logarithmic, period-averaged lower bound for the critical \(L^3\) mass:
   \[
   \int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
   \ge K\log\frac R{R_*},\qquad R\ge R_*,
   \tag{1}
   \]
   with \(K=K_{P,L}>0\) for a nonzero profile satisfying the stated smooth-profile hypotheses.
2. A profile-to-solution transfer estimate in a profile space \(X\), with a bounded field-reading map \(V:X\to L^6(\mathbb R^3)\), of the form
   \[
   \|D_\mu u(T-\mu)-w(-\log\mu)\|_X
   \le C\mu^\kappa,\qquad \kappa>0.
   \tag{2}
   \]

The profile-level \(L^3\) divergence does not transfer by a global \(L^6\)-to-\(L^3\) embedding, because \(\mathbb R^3\) has infinite measure. The result below uses **growing annuli** whose rescaled volume increases slowly enough that the \(L^6\) transfer error still tends to zero, while their physical radii shrink to the singular point.

## 2. Hypotheses and notation

Let \(W(s,y)=V(w(s))(y)\) be a smooth backward-DSS profile with period \(P>0\) up to an orthogonal spatial isometry. Assume the profile tail estimate (1) for constants \(R_*>0\), \(K>0\), and all \(R\ge R_*\). Orthogonal DSS recurrence preserves centered annuli, so the same integral lower bound holds on every similarity-time interval of length \(P\).

Let \(u(t,x)\) be a physical solution smooth for \(t<T\), with candidate singular point \(x_0\). Set
\[
\mu=T-t=e^{-s},\qquad t(s)=T-e^{-s},
\]
and define the rescaled physical velocity
\[
U(s,y)=e^{-s/2}u\!\left(T-e^{-s},\,x_0+e^{-s/2}y\right).
\tag{3}
\]
Assume the transfer estimate, after applying the field-reading map,
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\le C_E e^{-\kappa s}
\qquad(s\ge s_*).
\tag{4}
\]
Here \(C_E\) includes the operator norm of \(V\) and the constant in (2).

For a radius \(R>R_*\), write
\[
A_R=\{y\in\mathbb R^3:R_*<|y|<R\}.
\]

## 3. Growing-annulus choice

Choose any
\[
0<\gamma<\min\{2\kappa,\tfrac12\}.
\tag{5}
\]
For \(s_n=s_0+nP\) sufficiently large, let
\[
I_n=[s_n,s_n+P],\qquad R_n=R_*e^{\gamma s_n}.
\tag{6}
\]
By period recurrence and (1),
\[
\|W\|_{L^3(I_n\times A_{R_n})}^3
\ge K\log\frac{R_n}{R_*}
=K\gamma s_n.
\tag{7}
\]

The transfer error on the same cylinder is controlled by finite-volume Hölder:
\[
\begin{aligned}
\|U-W\|_{L^3(I_n\times A_{R_n})}
&\le P^{1/3}|A_{R_n}|^{1/6}
       \sup_{s\in I_n}\|U(s)-W(s)\|_6\\
&\le P^{1/3}|B_1|^{1/6}R_n^{1/2}
       C_Ee^{-\kappa s_n}\\
&=C_0e^{-(\kappa-\gamma/2)s_n},
\end{aligned}
\tag{8}
\]
where \(C_0=P^{1/3}|B_1|^{1/6}C_ER_*^{1/2}\). The exponent is positive by (5). Thus the error tends to zero exponentially, whereas the profile \(L^3\) norm in (7) grows like \(s_n^{1/3}\).

For all sufficiently large \(n\), (8) is at most
\(\frac12(K\gamma s_n)^{1/3}\). Minkowski's inequality then gives
\[
\boxed{
\int_{I_n}\int_{A_{R_n}}|U(s,y)|^3\,dy\,ds
\ge \frac{K\gamma}{8}s_n.
}
\tag{9}
\]

This is the key transfer: the global \(L^6\) error is converted to an \(L^3\) error only on a finite, growing annulus. The growth is chosen to be slower than the exponential decay of the transfer error.

## 4. Physical-space consequence

The \(L^3\) similarity scaling is exactly invariant. For each \(s\),
\[
\int_{A_{R_n}}|U(s,y)|^3\,dy
=
\int_{\mathcal A_n(s)}|u(t(s),x)|^3\,dx,
\tag{10}
\]
where
\[
\mathcal A_n(s)=
\left\{x:
R_*e^{-s/2}<|x-x_0|<R_ne^{-s/2}
\right\}.
\tag{11}
\]
Combining (9) and (10), and averaging over an interval of length \(P\), yields
\[
\boxed{
\operatorname*{ess\,sup}_{s\in I_n}
\int_{\mathcal A_n(s)}|u(t(s),x)|^3\,dx
\ge \frac{K\gamma}{8P}s_n.
}
\tag{12}
\]
The corresponding physical-time window is
\[
J_n=[T-e^{-s_n},\,T-e^{-(s_n+P)}],
\]
which has positive length \(e^{-s_n}(1-e^{-P})\) and accumulates at \(T\). Since \(s\mapsto t(s)\) is a smooth increasing diffeomorphism on each \(I_n\), the essential-supremum statement transfers to \(J_n\).

Consequently the physical \(L^\infty_tL^3_x\) norm is unbounded near \(T\), with a quantitative lower bound of order \(s_n^{1/3}\) on successive logarithmic-time windows.

More importantly, the physical annuli shrink uniformly to \(x_0\). Since \(s\ge s_n\) on \(I_n\),
\[
\sup_{s\in I_n}R_ne^{-s/2}
\le R_*e^{-(1/2-\gamma)s_n}
\longrightarrow0.
\tag{13}
\]
If \(u\) extended smoothly across \((T,x_0)\), it would be bounded by some \(M\) on a space-time neighborhood of that point. For all sufficiently large \(n\), every annulus (11) lies in that neighborhood and
\[
\int_{\mathcal A_n(s)}|u(t(s),x)|^3\,dx
\le M^3|B_1|R_*^3e^{-3(1/2-\gamma)s_n}
\longrightarrow0
\]
uniformly for \(s\in I_n\). This contradicts the lower bound (12), which grows linearly in \(s_n\).

Therefore:

> **Conditional growing-annulus transfer theorem.** Under the strong-profile logarithmic tail bound (1), the uniform \(L^6\) transfer estimate (4), and the DSS recurrence hypotheses, the physical solution cannot extend smoothly across \((T,x_0)\). In particular, the period-averaged profile \(L^3\) tail is sufficient to force a physical finite-time singularity; one does not need to first find a single similarity phase with infinite \(L^3\) norm.

## 5. Quantitative positive-measure strengthening

Assume additionally the uniform Type-I envelope
\[
|W(s,y)|\le \frac{C_W}{1+|y|},\qquad R_*\ge1.
\]
For \(A_R(s)=\int_{A_R}|W(s,y)|^3\,dy\), this gives the phasewise upper bound
\[
A_R(s)\le C_U\log(R/R_*),\qquad C_U=4\pi C_W^3.
\tag{15}
\]
Set \(b_3=K/P\). The period-averaged lower bound gives
\[
\frac1P\int_{I_n}A_{R_n}(s)\,ds
\ge b_3\log(R_n/R_*)=b_3\gamma s_n.
\tag{16}
\]
Consistency requires \(0<b_3\le C_U\), as in the companion positive-measure phase theorem.

For each \(n\), define
\[
E_n=\left\{s\in I_n:
A_{R_n}(s)\ge \frac{b_3}{2}\gamma s_n\right\}.
\]
Writing \(\delta_n=|E_n|/P\), the phasewise upper bound and (16) imply
\[
b_3\le \frac{b_3}{2}(1-\delta_n)+C_U\delta_n,
\]
and hence
\[
\boxed{
|E_n|\ge \delta_0P,\qquad
\delta_0=\frac{b_3}{2C_U-b_3}>0.
}
\tag{17}
\]
This is the same sharp measure-theoretic fraction as the fixed positive-measure phase theorem, now applied at each growing radius.

For \(s\in E_n\),
\[
\|W(s)\|_{L^3(A_{R_n})}
\ge \left(\frac{b_3\gamma s_n}{2}\right)^{1/3}.
\]
The per-phase transfer error satisfies
\[
\|U(s)-W(s)\|_{L^3(A_{R_n})}
\le |B_1|^{1/6}R_n^{1/2}C_Ee^{-\kappa s_n}
=C_1e^{-(\kappa-\gamma/2)s_n}.
\]
For all sufficiently large \(n\), this is at most half the profile lower bound. Thus, for every \(s\in E_n\),
\[
\boxed{
\int_{\mathcal A_n(s)}|u(t(s),x)|^3\,dx
=\int_{A_{R_n}}|U(s,y)|^3\,dy
\ge \frac{b_3\gamma}{16}s_n.
}
\tag{18}
\]
The corresponding set of physical times \(t(E_n)\subset J_n\) has measure
\[
\boxed{
|t(E_n)|
=\int_{E_n}e^{-s}\,ds
\ge \delta_0P e^{-(s_n+P)}.
}
\tag{19}
\]
Therefore the local critical-\(L^3\) mass grows at least linearly in \(s_n\) on a quantitatively positive-measure subset of every sufficiently late logarithmic-time window, not merely at an exceptional sequence of times. Since the physical annuli still shrink uniformly to \(x_0\), the smooth-extension contradiction follows on these positive-measure sets as well.

This strengthening uses the phasewise Type-I upper envelope in addition to the period-averaged lower bound. The average-only theorem in Section 4 does not need that extra upper-envelope hypothesis.

## 6. Why the choice of growth rate is nonempty

For every \(\kappa>0\), one explicit admissible choice is
\[
\gamma=\min\{\kappa,\tfrac14\}.
\tag{14}
\]
Then
\[
\kappa-\gamma/2>0,\qquad
1/2-\gamma\ge1/4.
\]
The first inequality makes the transfer error decay; the second makes the physical annuli shrink to the singular point.

The proof uses only the bounded \(L^6\) field-reading map, finite-volume Hölder, Minkowski, exact \(L^3\) scaling, and the period-averaged lower bound. It does not require a global \(L^3\) estimate for the perturbation.

## 7. Relationship to existing endpoint-transfer arguments

- \`DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md\` supplies the period-averaged profile tail (1), but explicitly leaves its transfer to the localized physical solution open.
- \`LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md\` transfers a non-\(L^3\) profile at one fixed phase, using weak continuity and phase persistence.
- \`DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md\` gives a quantitative positive-measure phase set with infinite profile \(L^3\) norm from the same Type-I envelope and period-averaged tail. Section 5 here transfers a finite-radius version of that measure bound to physical time windows, with the set allowed to vary with the growing radius.
- \`NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md\` transfers essential unboundedness obtained from a nonzero weak-* blow-down tangent.

The present argument is different: it starts from the period-averaged logarithmic lower bound itself and uses one growing annulus over each full DSS period. It therefore does not assume a fixed phase with infinite \(L^3\) norm and does not require a nonzero weak-* tangent.

## 8. Proof obligations and limitations

1. The strong-profile hypotheses and the positive coefficient \(K\) in (1) must be proved for the actual profile, not inferred from a numerical plot.
2. The transfer estimate (4) must hold uniformly on every sufficiently late full similarity period, with a verified exponent \(\kappa>0\).
3. The field-reading map must identify the rescaled physical velocity with \(U\) and the profile velocity with \(W\).
4. The profile must satisfy the orthogonal DSS recurrence so that (1) repeats on every interval \(I_n\).
5. This theorem does not construct the profile, produce the missing numerical certificate, or independently establish the nonlinear stability estimate (4).

**Classification:** a conditional profile-to-physical-solution bridge. If the existing strong-profile tail theorem and the claimed stability estimate are both validated, this closes the critical-\(L^3\) localization gap and gives a direct smooth-extension contradiction.
