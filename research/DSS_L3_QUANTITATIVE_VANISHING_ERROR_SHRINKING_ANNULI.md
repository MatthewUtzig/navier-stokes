# Quantitative DSS critical-\(L^3\) transfer with vanishing tracking error and shrinking physical annuli

**Date:** 2026-12-05
**Status:** conditional quantitative transfer theorem. It strengthens the fixed-radius vanishing-error lemma by giving a lower bound on a positive-measure subset of every sufficiently late similarity period, without prescribing a convergence rate. The physical annuli carrying the lower bound shrink to the candidate blow-up point. This is not a profile construction or a blow-up theorem.

**Depends on:**
- \`DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md\`: period-averaged logarithmic profile-tail mass;
- \`DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md\`: positive-measure phase-set mechanism;
- \`DSS_L3_TRANSFER_VANISHING_TRACKING_ERROR.md\`: profile-to-physical transfer under merely vanishing global \(L^6\) tracking error.

## 1. Improvement

Two existing results leave a useful gap between them:

1. Exponential \(L^6\) tracking gives a quantitative \(n^{1/3}\) physical \(L^3\) lower bound on positive-measure subsets of late similarity periods.
2. Merely vanishing \(L^6\) tracking gives qualitative \(L^\infty_tL^3_x\) divergence, but its proof fixes the profile radius before sending time to the singularity. It does not give a radius and lower-bound formula simultaneously for every late period.

The result below chooses the comparison radius from the actual per-period tracking-error envelope. It therefore needs no exponential, algebraic, or other prescribed rate. A slowly growing cap on that radius ensures that the corresponding physical annuli shrink to the singular point.

## 2. Hypotheses and notation

Normalize \(T=1\), put \(\tau=1-t=e^{-s}\), and let \(W(s,y)\) be a relative-periodic profile:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,\quad Q\in O(3).
\]
Fix \(R_*\ge1\). Assume the uniform Type-I envelope
\[
|W(s,y)|\le \frac{C_W}{1+|y|}.
\tag{1}
\]
For \(R\ge R_*\), define the centered annulus and its phasewise critical mass by
\[
A_R=\{y:R_*<|y|<R\},\qquad
m_R(s)=\int_{A_R}|W(s,y)|^3\,dy.
\]
Assume the period-averaged lower bound
\[
\int_0^P m_R(s)\,ds
\ge K\log(R/R_*),\qquad K>0.
\tag{2}
\]
The Type-I envelope gives the phasewise upper bound
\[
m_R(s)\le C_U\log(R/R_*),\qquad C_U:=4\pi C_W^3.
\tag{3}
\]
In particular, (2)–(3) imply \(K\le PC_U\).

Let \(U(s)\) be the similarity-rescaled physical velocity, with
\[
u(t,x)=\tau^{-1/2}
U\!\left(s,\frac{x-x_0}{\sqrt{\tau}}\right),
\qquad s=-\log\tau,
\tag{4}
\]
and assume only
\[
e(s):=\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
\longrightarrow0\qquad(s\to\infty).
\tag{5}
\]
No rate in (5) is assumed.

## 3. A uniform positive-measure phase set at every radius

For each \(R>R_*\), define
\[
E_R=\left\{s\in[0,P):
m_R(s)>\frac{K}{4P}\log(R/R_*)\right\}.
\tag{6}
\]
On the complement of \(E_R\), use the threshold in (6); on \(E_R\), use (3). Combining with (2),
\[
\begin{aligned}
K\log(R/R_*)
&\le \int_0^P m_R(s)\,ds\\
&\le \frac K4\log(R/R_*)+
C_U|E_R|\log(R/R_*).
\end{aligned}
\]
Thus
\[
\boxed{|E_R|\ge \delta_0:=\frac{3K}{4C_U}>0.}
\tag{7}
\]
Relative periodicity and orthogonal invariance of centered annuli imply \(m_R(s+P)=m_R(s)\), so \(E_R+nP\) is a phase set of the same measure in every period.

This estimate is uniform in \(R\). It is the key point that permits the radius to depend on the tracking error separately in each period.

## 4. Radius selected from the tracking error

For integers \(n\ge1\), set
\[
\eta_n=\sup_{s\in[nP,(n+1)P]}e(s).
\]
Since (5) is a full limit as \(s\to\infty\), \(\eta_n\to0\). Define the positive error envelope
\[
\epsilon_n=\max\left\{\eta_n,\frac1{n+1}\right\},
\qquad
R_n=\frac{R_*}{\epsilon_n}.
\tag{8}
\]
For all sufficiently large \(n\), \(0<\epsilon_n<1\), and
\[
\epsilon_n\to0,\qquad
R_n\to\infty,\qquad
R_n\le R_*(n+1).
\tag{9}
\]
Let \(E_n=E_{R_n}\). By (6)–(7), for every \(s\in E_n+nP\),
\[
\|W(s)\|_{L^3(A_{R_n})}
>
\left(\frac{K}{4P}\log\frac1{\epsilon_n}\right)^{1/3}.
\tag{10}
\]

## 5. Transfer the lower bound with no convergence rate

Finite-volume Hölder and (5) give, for \(s\in E_n+nP\),
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^3(A_{R_n})}
&\le |B_{R_n}|^{1/6}e(s)\\
&\le (4\pi/3)^{1/6}R_n^{1/2}\eta_n\\
&\le (4\pi/3)^{1/6}R_*^{1/2}\epsilon_n^{1/2}.
\end{aligned}
\tag{11}
\]
The last expression tends to zero. Meanwhile, the profile lower bound in (10) tends to infinity. Hence there is \(n_0\) such that for every \(n\ge n_0\), the error in (11) is at most half the right-hand side of (10). The triangle inequality yields
\[
\boxed{
\|U(s)\|_{L^3(A_{R_n})}
\ge \frac12
\left(\frac{K}{4P}\log\frac1{\epsilon_n}\right)^{1/3},
\quad s\in E_n+nP,\ n\ge n_0.
}
\tag{12}
\]
This is a per-period quantitative lower bound expressed directly in terms of the observed tracking-error envelope. Since \(\epsilon_n\to0\), its right-hand side diverges.

## 6. Physical localization and positive time measure

Critical \(L^3\) scaling is exact:
\[
\|u(t)\|_{L^3(x_0+\sqrt{\tau}\,A_{R_n})}
=\|U(s)\|_{L^3(A_{R_n})}.
\tag{13}
\]
For \(s\in[nP,(n+1)P]\), (9) implies that the outer physical radius satisfies
\[
\sqrt{\tau}\,R_n
\le R_*(n+1)e^{-nP/2}\longrightarrow0.
\tag{14}
\]
Thus the annuli on which (12) holds shrink to \(x_0\), not merely to infinity in physical space.

Let
\[
J_n=\{\,1-e^{-s}:s\in E_n+nP\,\}.
\]
Because \(dt/ds=e^{-s}\), (7) gives
\[
\boxed{|J_n|\ge \delta_0 e^{-(n+1)P}>0.}
\tag{15}
\]
Combining (12)–(15), for every sufficiently large \(n\),
\[
\boxed{
\operatorname*{ess\,sup}_{t\in J_n}
\|u(t)\|_{L^3(\mathbb R^3)}
\ge
\frac12\left(\frac{K}{4P}
\log\frac1{\epsilon_n}\right)^{1/3}
\longrightarrow\infty.
}
\tag{16}
\]
The lower bound holds on a positive-measure subset of every sufficiently late similarity period, and the supporting physical annuli contract to the candidate singular point.

## 7. Optional exponential floor and comparison with the previous rate theorem

The polynomial floor \(1/(n+1)\) in (8) is chosen to make the shrinking-radius estimate immediate. More generally, fix \(a\in(0,1/2)\) and replace it by
\[
\epsilon_n^{(a)}=\max\{\eta_n,e^{-a nP}\}.
\]
Then \(\epsilon_n^{(a)}\to0\), \(R_n=R_*/\epsilon_n^{(a)}\le R_*e^{a nP}\), and the physical outer radius is bounded by
\[
R_*e^{-(1/2-a)nP}\to0.
\]
The proof of (10)–(16) is unchanged with \(\epsilon_n^{(a)}\). This gives at least a linear-in-\(n\) logarithmic profile-mass lower bound when the tracking error is smaller than the chosen exponential floor, while retaining validity for arbitrarily slow convergence.

The earlier exponential-rate theorem can give sharper constants when an explicit decay exponent is known. The present theorem's improvement is that it requires only (5), yet still gives a quantitative lower bound in terms of the actual error envelope and localizes the growth to shrinking physical annuli.

## 8. Scope and proof obligations

This theorem is conditional on:
1. the period-averaged profile-tail estimate (2);
2. the uniform Type-I profile envelope (1);
3. relative DSS periodicity up to an orthogonal map;
4. global \(L^6\) tracking convergence (5);
5. the exact physical similarity representation (4).

It does not establish the profile, its numerical certificate, the convergence (5) for the Alpöge–Buckmaster solution, or a new blow-up theorem. It does not replace the profile-to-solution stability proof. It supplies a stronger consequence once those inputs are available.

**Research consequence:** a merely vanishing global \(L^6\) tracking error is enough to transfer the logarithmic DSS critical-\(L^3\) tail to the localized physical solution with a quantitative, per-period lower bound on shrinking annuli. No prescribed convergence rate is needed.

## 9. Reproducibility

Run:

    python3 -B research/check_dss_l3_quantitative_vanishing_error_shrinking_annuli.py
