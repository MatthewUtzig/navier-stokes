# Weak DSS-profile hypotheses imply BKM divergence under vanishing \dot H^1 tracking

**Date:** 2026-12-05  
**Status:** conditional transfer theorem; exact-rational regression supplied.  
**Research target:** unforced three-dimensional incompressible Navier–Stokes.  
**Relation to prior work:** extends \`DSS_GLOBAL_H1_TRACKING_TO_BKM_TRANSFER.md\` from smooth decaying profiles and exponential tracking to the weak periodic-profile class in \`lean/Challenge.lean\` and mere convergence of the global \dot H^1 tracking error.

This is not a profile construction, a certificate verification, or an unconditional blow-up theorem.

## 1. Weak profile hypotheses

Let \(P>0\), \(Q\in O(3)\), and let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) be measurable. For each similarity time \(s\), suppose:

1. \(W(s)\in L^6(\mathbb R^3)\).
2. \(G(s,\cdot)\) is its weak spatial gradient, viewed pointwise as a linear map \(\mathbb R^3\to\mathbb R^3\).
3. \(\nabla\cdot W(s)=0\) distributionally.
4. For finite constants \(C_6,C_G\),
   \[
   \|W(s)\|_6^6\le C_6,\qquad
   \int_{\mathbb R^3}\|G(s,y)\|_{\rm op}^2\,dy\le C_G.
   \tag{1}
   \]
5. The profile is relatively periodic:
   \[
   W(s+P,y)=QW(s,Q^{-1}y).
   \tag{2}
   \]
6. \(W\) is not zero almost everywhere on \([0,P]\times\mathbb R^3\).

The weak profile predicate in \`lean/Challenge.lean\` supplies these properties together with additional second-derivative and profile-equation conditions. The transfer below uses only the listed subset.

**Norm convention matters.** The weak-gradient field \(G(y)\) is a continuous linear map, so \(\|G(y)\|_{\rm op}\) is its operator norm. The Hodge identity uses the Hilbert–Schmidt/Frobenius norm of the full gradient matrix. In dimension three,
\[
|\nabla W|_{\rm HS}^2
=\sum_{j=1}^3|G e_j|^2
\le 3\|G\|_{\rm op}^2.
\tag{3}
\]
Consequently,
\[
\int_{\mathbb R^3}|\nabla W(s,y)|_{\rm HS}^2\,dy
\le 3C_G.
\tag{4}
\]
The factor \(3\) in (3) must not be omitted when translating the operator-norm bound in the formal predicate into an \(L^2\) bound for the full gradient.

## 2. Positive vorticity mass in a finite ball

For \(v\in L^6(\mathbb R^3)\) with weak gradient in \(L^2(\mathbb R^3;\mathrm{HS})\), the homogeneous Hodge identity is
\[
\|\nabla v\|_2^2
=\|\nabla\times v\|_2^2+\|\nabla\cdot v\|_2^2.
\tag{5}
\]
It follows by approximation and Plancherel from
\[
|\xi|^2|\widehat v(\xi)|^2
=|\xi\times\widehat v(\xi)|^2
 +|\xi\cdot\widehat v(\xi)|^2.
\]
Since \(W(s)\) is divergence-free, (4)–(5) give
\[
\int_{\mathbb R^3}|\nabla\times W(s,y)|^2\,dy
=\int_{\mathbb R^3}|\nabla W(s,y)|_{\rm HS}^2\,dy
\le 3C_G.
\tag{6}
\]

Define the total one-period vorticity mass
\[
A_\infty
=\int_0^P\int_{\mathbb R^3}
       |\nabla\times W(s,y)|^2\,dy\,ds.
\]
Then
\[
0<A_\infty\le 3C_G P.
\tag{7}
\]

To prove strict positivity, suppose \(A_\infty=0\). Equations (5)–(6) imply \(\nabla W=0\) almost everywhere on the period cylinder. For almost every \(s\), \(W(s,\cdot)\) is therefore spatially constant. Its \(L^6(\mathbb R^3)\) membership forces that constant to be zero. Relative periodicity then forces \(W=0\) almost everywhere on every period, contradicting hypothesis 6.

By monotone convergence, there is a finite \(R>0\) for which
\[
e_R(s):=\int_{B_R}|\nabla\times W(s,y)|^2\,dy,
\qquad
A_R:=\int_0^P e_R(s)\,ds>0.
\tag{8}
\]
The function \(e_R\) is measurable and \(P\)-periodic. Indeed, under (2),
\[
\nabla\times W(s+P,y)
=\det(Q)\,Q(\nabla\times W)(s,Q^{-1}y),
\]
and the ball, Lebesgue measure, and Euclidean norm are invariant under \(Q\in O(3)\).

Moreover,
\[
0\le e_R(s)\le 3C_G\quad\text{for a.e. }s.
\tag{9}
\]
Let \(M_R=\operatorname*{ess\,sup}_{s\in[0,P]}e_R(s)\). Then
\[
0<M_R\le 3C_G,\qquad 0<A_R\le PM_R.
\tag{10}
\]

## 3. A sharp phase-average inequality

Put
\[
F_R(s)=\|\nabla\times W(s)\|_{L^2(B_R)}
       =\sqrt{e_R(s)}.
\]
For every \(0\le e\le M_R\),
\[
\sqrt e\ge \frac{e}{\sqrt{M_R}},
\tag{11}
\]
because \(e^2\le M_R e\). Integrating (11) over one period gives
\[
\boxed{
\int_0^P F_R(s)\,ds
\ge \frac{A_R}{\sqrt{M_R}}
\ge \frac{A_R}{\sqrt{3C_G}}>0.
}
\tag{12}
\]

The scalar inequality (11) is sharp given only \(0\le e\le M_R\): equality holds when \(e\) takes only the values \(0\) and \(M_R\). This direct integral estimate is stronger for the BKM objective than selecting one superlevel set and optimizing its threshold; no positive-measure phase-set extraction is needed.

## 4. Transfer to the actual solution with only vanishing tracking error

Suppose \(U=W+E\) is the similarity representation of a classical unforced Navier–Stokes solution on \([t_0,T)\), and both \(U\) and \(W\) are divergence-free. Assume
\[
E(s)\in\dot H^1(\mathbb R^3),\qquad
\|\nabla E(s)\|_{L^2(\mathrm{HS})}\longrightarrow0
\quad(s\to\infty).
\tag{13}
\]
The homogeneous Hodge identity gives
\[
\delta(s):=\|\nabla\times E(s)\|_2
=\|\nabla E(s)\|_{L^2(\mathrm{HS})}\longrightarrow0.
\tag{14}
\]

For almost every \(s\), the reverse triangle inequality on \(B_R\) and Hölder imply
\[
\begin{aligned}
\|\nabla\times U(s)\|_\infty
&\ge |B_R|^{-1/2}
       \|\nabla\times U(s)\|_{L^2(B_R)}\\
&\ge |B_R|^{-1/2}\big(F_R(s)-\delta(s)\big)_+.
\end{aligned}
\tag{15}
\]

Fix \(\varepsilon>0\). By (14), there is \(s_\varepsilon\) such that \(\delta(s)\le\varepsilon\) for all \(s\ge s_\varepsilon\). Every complete profile period \(I_n=[s_0+nP,s_0+(n+1)P]\) lying after \(s_\varepsilon\) therefore satisfies
\[
\begin{aligned}
\int_{I_n}\|\nabla\times U(s)\|_\infty\,ds
&\ge |B_R|^{-1/2}
       \left(\int_{I_n}F_R(s)\,ds-P\varepsilon\right)\\
&\ge |B_R|^{-1/2}
       \left(\frac{A_R}{\sqrt{M_R}}-P\varepsilon\right).
\end{aligned}
\tag{16}
\]
Choose \(\varepsilon=A_R/(2P\sqrt{M_R})\). Then all sufficiently late complete periods obey
\[
\boxed{
\int_{I_n}\|\nabla\times U(s)\|_\infty\,ds
\ge \frac{A_R}{2\sqrt{M_R|B_R|}}
\ge \frac{A_R}{2\sqrt{3C_G|B_R|}}>0.
}
\tag{17}
\]
In fact, letting \(\varepsilon\downarrow0\) in (16) gives the sharper asymptotic statement
\[
\liminf_{n\to\infty}
\int_{I_n}\|\nabla\times U(s)\|_\infty\,ds
\ge \frac{A_R}{\sqrt{M_R|B_R|}}.
\tag{18}
\]

Only convergence in (13) is required. No exponential rate, uniform-in-phase lower bound for \(F_R\), or smoothness of \(W\) is used.

## 5. Physical-time BKM divergence

Set \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}U(s,y).
\]
Then
\[
\omega(t,x)=\nabla_x\times u(t,x)
=\tau^{-1}(\nabla_y\times U)(s,y),
\qquad dt=\tau\,ds.
\]
Consequently,
\[
\int_{t_0}^{T}\|\omega(t)\|_\infty\,dt
=\int_{s_0}^{\infty}\|\nabla_y\times U(s)\|_\infty\,ds.
\tag{19}
\]
By (17), every sufficiently late complete similarity period contributes a fixed positive amount. Summing over periods proves
\[
\boxed{
\int_{t_0}^{T}\|\omega(t)\|_{L^\infty(\mathbb R^3)}\,dt=\infty.
}
\tag{20}
\]
The Beale–Kato–Majda continuation criterion therefore rules out a smooth extension through \(T\).

## 6. Conservative exact-rational certificate interface

For a finite-ball lower bound \(a_R>0\) satisfying \(a_R\le A_R\), an upper bound \(C_G\) in (1), a period \(P\), and an integer radius \(R\ge1\), define rational upper bounds
\[
q_G\ge\sqrt{3C_G},\qquad
q_V\ge\sqrt{\frac{88R^3}{21}}.
\]
The second follows from \(\pi<22/7\) and \(|B_R|=4\pi R^3/3\).

If a certified late-tail tracking bound satisfies
\[
\sup_{s\ge s_*}\|\nabla E(s)\|_2
\le \frac{a_R}{2Pq_G},
\tag{21}
\]
then every complete period after \(s_*\) has the conservative BKM lower bound
\[
\boxed{
\int_{I_n}\|\nabla\times U(s)\|_\infty\,ds
\ge \frac{a_R}{2q_Gq_V}.
}
\tag{22}
\]

\`check_dss_weak_profile_to_bkm_transfer.py\` performs this rational arithmetic using only the Python standard library. It checks positivity and consistency of the supplied mass/gradient bounds, computes outward rational square-root upper bounds, verifies the tracking tolerance, and returns a per-period BKM lower bound. The accompanying unit tests include rejection cases and the sharp two-level equality case for (11).

The checker does **not** establish \(a_R>0\) for an actual profile, prove (13), verify the profile equation, or replace interval verification of the missing numerical certificate.

## 7. Relation to the existing proof programme

This result strengthens the conditional chain in two precise ways:

1. It derives positive local vorticity mass from the weak-profile assumptions used by the Lean challenge, rather than assuming a smooth decaying profile and arguing that its curl is nonzero.
2. It weakens the exponential tracking estimate in \`DSS_GLOBAL_H1_TRACKING_TO_BKM_TRANSFER.md\` to the qualitative convergence \(\|\nabla E(s)\|_2\to0\), and supplies the sharp scalar phase-average estimate (12).

The resulting BKM-period lower bound can be used as the input \(b_0\) in \`DSS_BKM_SOBOLEV_BESOV_HIERARCHY.md\`.

## 8. Remaining proof gates

This conditional transfer does not establish:

- that the Alpöge–Buckmaster numerical certificate exists or satisfies its printed hash;
- that the exact weak profile is nonzero and meets every paper/Lean hypothesis;
- that the constructed physical solution tracks the profile in global \(\dot H^1\);
- that localization and finite-dimensional correction preserve smooth, divergence-free, finite-energy initial data;
- that the final physical equation is exactly unforced.

In particular, the weak-profile predicate alone does not imply the tracking hypothesis (13). The paper's precise stability norm must be checked before applying this bridge to its construction.

**Conclusion:** a nonzero weak relatively periodic profile plus vanishing global \(\dot H^1\) tracking forces BKM-integral divergence. This is a sharper and weaker-hypothesis transfer lemma, not an independent resolution of the Navier–Stokes problem.
