# Conditional phase-modulus upgrade for weak-DSS positive-trace estimates

**Status:** elementary conditional lemma; PDE regularity hypothesis not yet proved.

Let (h:[0,P]\to[0,\infty)) be continuous, periodic, absolutely continuous on the circle, with mean at least (m>0) and (|h'|\le K) almost everywhere. Then, for (K>0),
[
\boxed{|\{s:h(s)>m/2\}|\ge\min(P,m/K).}
]
Indeed, some (s_0) has (h(s_0)\ge m). On the circular arc (d_P(s,s_0)<m/(2K)), absolute continuity gives (h(s)\ge m-Kd_P(s,s_0)>m/2). That arc has measure (min(P,m/K)). If (K=0), (h) is constant and the superlevel set has full measure.

For (h_R(s)=\int_{B_R}|W(s,y)|^3dy) and the positive-trace lower bound (\int_0^P h_R\ge c_1\log R), a proven periodic Lipschitz estimate (\|h_R'\|_\infty\le K_R) would imply
[
|E_R|\ge\min\left(P,\frac{c_1\log R}{P K_R}\right).
]
If (K_R\le CR^\beta) with (\beta<3/2), this improves the (R^{-3/2}\log R) scale supplied by the uniform (L^6) cap, until the trivial ceiling (P) is reached. The physical-time map has Jacobian bounded below by a constant times (R^{-2}), so the corresponding time-set estimate gains the same phase-measure improvement.

**Critical limitation.** The literal weak-profile predicate does not automatically provide this (L^\infty) phase derivative bound. Formally differentiating gives (h_R'=3\int_{B_R}|W|W\cdot\partial_sW), but this requires a justified dual pairing, boundary treatment, and uniform-in-phase estimates. The sharp-ball indicator is not a smooth test. A legitimate PDE derivation should first use a smooth radial cutoff, establish absolute continuity of the cutoff functional, estimate its derivative from the weak similarity equation and pressure gauge, and quantify the cutoff-transition error before taking a sharp-ball limit.

No (K_R) bound is asserted here. The next decisive task is to derive the best (K_R) or weaker (W^{1,q}) phase modulus from the literal weak hypotheses. If its growth exponent is at least (3/2), this route does not improve the phase-measure power and should be recorded as an obstruction. This lemma neither constructs a weak DSS profile nor proves blowup.
