# NS-29 — Phase-uniform local velocity $L^p$ core concentration

- **Task:** NS-29
- **Parent:** NS-04 (exact DSS profile and profile-to-blowup route)
- **Base:** `main@5a6039e463546297ade06fad1501039be8db3497`
- **Evidence level:** R1 — conditional analytic consequence; independent review required
- **Status:** derived in this branch; not yet merged
- **Primary source:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Theorem 1.1, profile decay (1.3), and Lemma 4.2.

## 1. Result

This note derives local velocity concentration directly from the **physical-space tracking estimates stated in Theorem 1.1**. It does not assume a global similarity-frame $\dot H^1$ tracking estimate for the torus construction.

Let $W(s,y)$ be a nonzero smooth backward discretely self-similar profile, periodic up to an orthogonal spatial return, with
[
|W(s,y)|\le C_W(1+|y|)^{-1}.
]
Use the nondegeneracy supplied by Lemma 4.2,
[
\inf_s\|\nabla W(s)\|_{L^2(\mathbb R^3)}>0.
]
Let $\tau=T-t$ and $s=\log(T/\tau)$. Suppose the physical solution and the profile solution satisfy either of the Theorem 1.1 tracking estimates:

- **Whole space:** $\|\nabla_x(u-u^*)(t)\|_2\le C\tau^{\kappa-1/4}$.
- **Torus:** $\|u_{\rm per}(t)-u_T^*(t)\|_{H^1(B_\rho)}\le C\tau^{\kappa-1/4}$, with $\rho=1/16$.

Here $u^*(t,x)=\tau^{-1/2}W(s,x/\sqrt\tau)$ (with the corresponding local chart and center on the torus), and $\kappa>0$ is the exponent in the paper.

**Conclusion.** There are a fixed $R>0$ and, for every $p\in[1,\infty]$, constants $c_p>0$ and $t_p<T$ such that
[
\|u(t)\|_{L^p(B_{R\sqrt\tau}(x_*))}
\ge c_p\,\tau^{-1/2+3/(2p)},\qquad t_p<t<T,
]
where $3/(2p)=0$ for $p=\infty$.

In particular,
[
0<c_3\le\|u(t)\|_{L^3(B_{R\sqrt\tau}(x_*))}\le C_3,
\qquad
\|u(t)\|_{L^\infty}\ge c_\infty\tau^{-1/2}.
]
Thus the exact profile plus the stated tracking estimate yields a nonvanishing critical $L^3$ core and a Type-I velocity lower bound. This is a conditional blowup fingerprint, not a certificate for profile existence.

## 2. Uniform local $L^6$ mass of the profile

Lemma 4.2 gives a positive lower bound for $\|\nabla W(s)\|_2$ at every phase. Hence $W(s)$ is nonzero and $\|W(s)\|_6>0$. Smoothness, the uniform $r^{-1}$ envelope, and the orthogonal DSS return make $s\mapsto\|W(s)\|_6$ continuous and periodic. Compactness of one phase period gives
[
m_6:=\inf_s\|W(s)\|_{L^6(\mathbb R^3)}>0.
]

The profile envelope gives the explicit uniform tail estimate
[
\int_{|y|>R}|W(s,y)|^6\,dy
\le4\pi C_W^6 J_6(R),
\quad
J_6(R)=\int_R^\infty\frac{r^2}{(1+r)^6}\,dr.
]
Direct integration yields
[
J_6(R)=\frac{1}{3(1+R)^3}
-\frac{1}{2(1+R)^4}
+\frac{1}{5(1+R)^5}.
]
Choose $R$ so that $4\pi C_W^6J_6(R)\le(m_6/4)^6$. Then, for every phase,
[
\|W(s)\|_{L^6(B_R)}\ge\frac{3m_6}{4},
\qquad
\|W(s)\|_{L^\infty(B_R)}\le C_W.
]

For $1\le p\le6$, pointwise interpolation on the fixed ball gives
[
\|W(s)\|_{L^6(B_R)}^6
\le C_W^{6-p}\|W(s)\|_{L^p(B_R)}^p.
]
Consequently,
[
\|W(s)\|_{L^p(B_R)}
\ge a_p:=
\left(\frac{3m_6}{4}\right)^{6/p}
C_W^{-(6-p)/p}>0,
\qquad 1\le p\le6.
]
This is the step that supplies the lower-$p$ range. It uses the profile's uniform pointwise envelope, not finite-volume monotonicity in the wrong direction.

## 3. Rescaled tracking error from the paper's physical estimates

Define
[
U(s,y)=\sqrt\tau\,u(t,x_*+\sqrt\tau y),
\qquad
H(s,y)=U(s,y)-W(s,y).
]

**Whole space.** With $e=u-u^*$, change of variables gives
[
\|\nabla_y(\sqrt\tau e(t,\sqrt\tau y))\|_2
=\tau^{1/4}\|\nabla_xe(t)\|_2
\le C\tau^\kappa.
]
The homogeneous Sobolev inequality therefore gives
[
\|H(s)\|_{L^6(\mathbb R^3)}\le C\tau^\kappa.
]

**Torus.** The physical $H^1(B_\rho)$ estimate and the local Sobolev embedding give
[
\|e(t)\|_{L^6(B_\rho)}
\le C\|e(t)\|_{H^1(B_\rho)}
\le C\tau^{\kappa-1/4}.
]
For $R\sqrt\tau\le\rho$, rescaling gives
[
\|H(s)\|_{L^6(B_R)}
=\tau^{1/4}\|e(t)\|_{L^6(B_{R\sqrt\tau})}
\le C\tau^\kappa.
]
Thus in both settings the required fixed-core estimate is
[
\boxed{\|H(s)\|_{L^6(B_R)}\le C_R\tau^\kappa.}
]
No global similarity-frame $\dot H^1$ estimate is used for the torus case.

## 4. Transfer to every $1\le p\le\infty$

For $1\le p\le6$, finite-volume Hölder gives
[
\|H(s)\|_{L^p(B_R)}
\le |B_R|^{1/p-1/6}\|H(s)\|_{L^6(B_R)}
\le C_{p,R}\tau^\kappa=o(1).
]
The triangle inequality and the profile lower bound $a_p$ imply, for all sufficiently late phases,
[
\|U(s)\|_{L^p(B_R)}\ge\frac{a_p}{2},
\qquad 1\le p\le6.
]

For $p\ge6$, first use the $L^6$ triangle inequality:
[
\|U(s)\|_{L^6(B_R)}
\ge\|W(s)\|_{L^6(B_R)}-\|H(s)\|_{L^6(B_R)}
\ge\frac{m_6}{2}
]
for $t$ sufficiently close to $T$. Finite-volume norm monotonicity now has the correct direction:
[
\|U(s)\|_{L^p(B_R)}
\ge |B_R|^{1/p-1/6}\|U(s)\|_{L^6(B_R)}
\ge\frac{m_6}{2}|B_R|^{1/p-1/6},
\quad 6\le p\le\infty.
]

Finally, the Navier–Stokes similarity scaling gives
[
\|u(t)\|_{L^p(B_{R\sqrt\tau}(x_*))}
=\tau^{-1/2+3/(2p)}\|U(s)\|_{L^p(B_R)}.
]
This proves the stated lower bounds. For $p=3$, the profile envelope also gives a uniform upper bound for $\|W(s)\|_{L^3(B_R)}$, and the rescaled error is $o(1)$ in $L^3(B_R)$, so the local critical norm is bounded above and below by positive constants.

A smooth continuation through $T$ would make $u$ bounded near $(T,x_*)$, forcing the $L^3$ norm on $B_{R\sqrt\tau}(x_*)$ to tend to zero like $O(\tau^{1/2})$. This contradicts the positive lower bound. The $L^\infty$ estimate similarly gives the explicit Type-I lower rate $\tau^{-1/2}$.

## 5. Why the uniform profile envelope matters

An $L^6$ lower bound and a bounded $\dot H^1$ norm alone do **not** imply an $L^2$ lower bound. If $\phi\in C_c^\infty(B_1)$ is nonzero and divergence-free, then
[
f_\epsilon(x)=\epsilon^{-1/2}\phi(x/\epsilon)
]
satisfies
[
\|f_\epsilon\|_6=\|\phi\|_6,
\quad
\|\nabla f_\epsilon\|_2=\|\nabla\phi\|_2,
\quad
\|f_\epsilon\|_2=\epsilon\|\phi\|_2\to0.
]
Thus a proof based only on $L^6$-to-$L^p$ finite-volume monotonicity would be invalid for $p<6$. The present argument repairs that gap using the profile's uniform $L^\infty$ envelope and fixed-ball $L^6$ mass, then transfers the lower-$p$ norms using the actual physical tracking estimate.

## 6. Relationship to existing work

- **PR #841** studies near-parabolic localized DSS $L^3$ concentration under a global similarity-frame $\dot H^1$ tracking hypothesis. NS-29 instead uses the physical-space estimates explicitly stated in Theorem 1.1 and proves a fixed-core all-$p$ velocity hierarchy.
- **PR #186** concerns a local $L^p$ tracking criterion for the velocity gradient, not the velocity itself.
- **PR #1063** concerns log-periodic far-field tail integrability. NS-29 is a local-core statement and does not assume a nonzero inverse-radius tail coefficient.

## 7. Scope and remaining obligations

This result is conditional on the exact DSS profile and the physical tracking estimates. It does not:

1. Recover or verify the missing Appendix B numerical certificate.
2. Establish existence of the nonzero exact profile.
3. Independently validate the paper's finite-codimension stability theorem.
4. Prove global $L^3$ boundedness or global $L^3$ divergence; the result is local to a shrinking core.
5. Replace the remaining smooth finite-energy initial-data and certificate obligations in NS-04/NS-07.

The result is classified **R1**: a derived analytic consequence under explicitly stated paper hypotheses. The accompanying checker validates only rational scaling exponents, the radial tail antiderivative, and elementary interpolation exponents; it is not a PDE proof or a certificate verifier.

## 8. Sources and reproduction

Primary source (author repository, paper PDF):
<https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf>

Relevant locations: profile decay (1.3); Theorem 1.1, especially the whole-space and torus tracking estimates (1.6)–(1.7); Lemma 4.2 for the phase-uniform gradient lower bound.

Related research:
- <https://github.com/MatthewUtzig/navier-stokes/pull/841>
- <https://github.com/MatthewUtzig/navier-stokes/pull/186>
- <https://github.com/MatthewUtzig/navier-stokes/pull/1063>

Run the algebra/scaling regression:
```sh
python3 -B research/check_ns29_local_velocity_lp_core.py
python3 -O -B research/check_ns29_local_velocity_lp_core.py
python3 -OO -B research/check_ns29_local_velocity_lp_core.py
git diff --check
```
