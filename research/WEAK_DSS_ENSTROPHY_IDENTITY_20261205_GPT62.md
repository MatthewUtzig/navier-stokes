# Enstrophy identity under the weak DSS profile hypotheses

**Date:** 2026-12-05
**Status:** new analytic closure draft; exponent bookkeeping checked exactly; independent PDE/proof review and Lean formalization remain outstanding.
**Target:** the exact predicate \`WeakPeriodicSimilarityProfileExists\` in \`lean/Challenge.lean\`, for the unforced three-dimensional profile with viscosity normalized to one.

## 1. Why this matters

The existing smooth-profile enstrophy identity yields strong necessary strain-moment inequalities, but the certificate theorem in the Lean package first produces a weak profile. Applying the smooth identity before proving the weak-to-smooth bridge would leave a logical gap. This note gives a route to the same *period-averaged vorticity identity directly in the weak certificate class*, using only its stated Sobolev bounds, the divergence-free weak equation, and twisted periodicity.

The proposed conclusion is conditional on the precise weak predicate and the standard local Hilbert-triple chain rule. It does not verify the missing numerical certificate and does not construct a profile.

## 2. Exact weak-profile data

Write \(G=\nabla W\), \(H=\nabla G\), and let \(P>0\) be the similarity period. The weak predicate supplies, on one period:

\[
W\in L^\infty_sL^6_y,\qquad
G\in L^\infty_sL^2_y,\qquad
H\in L^2_{s,y},
\]

together with \(\nabla\cdot W=0\), the distributional profile equation tested against compactly supported divergence-free fields, and

\[
W(s+P,y)=R\,W(s,R^{-1}y)
\]

for a linear isometry \(R\). The formal profile equation is the unit-viscosity equation

\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W-\Delta W+\nabla q=0.
\]

The pressure is not part of the weak predicate, but it is not needed below: testing the weak momentum equation against \(\operatorname{curl}\psi\), for arbitrary compactly supported smooth \(\psi\), takes its curl and eliminates the pressure.

Set

\[
\Omega=\operatorname{curl}W,\qquad
S=\frac12(G+G^{\mathsf T}).
\]

The weak derivative identities imply

\[
\Omega\in L^\infty_sL^2_y,\qquad
\nabla\Omega\in L^2_{s,y}.
\]

Since \(G\in L^2_sH^1_y\), the Sobolev inequality also gives
\(G\in L^2_sL^6_y\), and hence \(\Omega\in L^2_sL^6_y\).

## 3. Integrability needed for the nonlinear terms

Interpolation between \(L^\infty_sL^2_y\) and \(L^2_sL^6_y\) gives

\[
G,\Omega\in L^4_sL^3_y.
\]

In particular,

\[
\int_0^P\!\!\int_{\mathbb R^3}
 |G|\,|\Omega|^2\,dy\,ds<\infty,
\]

because the three factors \(G,\Omega,\Omega\) have spatial reciprocal exponents
\(1/3+1/3+1/3=1\) and time reciprocal exponents
\(1/4+1/4+1/4=3/4<1\) on the finite period interval.

Similarly,

\[
W\,\Omega\,\nabla\Omega\in L^1((0,P)\times\mathbb R^3),
\]

using spatial reciprocal exponents \(1/6+1/3+1/2=1\) and time reciprocal exponents \(0+1/4+1/2=3/4<1\).

For the transport cutoff error, interpolate spatially at almost every time:

\[
\|\Omega(s)\|_{12/5}^{8}
 \leq \|\Omega(s)\|_2^{6}\|\Omega(s)\|_6^{2}.
\]

Thus \(\Omega\in L^8_sL^{12/5}_y\), and consequently

\[
W|\Omega|^2\in L^1((0,P)\times\mathbb R^3)
\]

since \(1/6+2(5/12)=1\) in space and \(W\in L^\infty_sL^6_y\).

These estimates also show that \(W\Omega\in L^4_sL^2_y\), so
\(\operatorname{div}(W\otimes\Omega)\in L^4_sH^{-1}_{\rm loc}\subset
L^2_sH^{-1}_{\rm loc}\) on the finite period interval. The stretching product
\(G\Omega\) belongs locally to \(L^2_sL^{3/2}_y\), which embeds into
\(L^2_sH^{-1}_{\rm loc}\) on bounded spatial sets. The remaining terms in the
vorticity equation are also locally in \(L^2_sH^{-1}\), because \(y\) is bounded
on each such set and \(\nabla\Omega\in L^2_{s,y}\). Thus
\(\partial_s\Omega\in L^2_sH^{-1}_{\rm loc}\). Together with
\(\Omega\in L^2_sH^1_{\rm loc}\), the standard Hilbert-triple chain rule justifies
the localized enstrophy pairing below. This chain-rule step should be written out
with space-time mollification in a formal proof.

## 4. Distributional vorticity equation

Testing the weak momentum equation with \(\operatorname{curl}\psi\) and using
\(\nabla\cdot W=0\) gives

\[
\partial_s\Omega-\Delta\Omega
 +(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
 +\frac12(y\cdot\nabla)\Omega+\Omega=0
\]

in distributions. The final \(+\Omega\) is important: one \(\Omega/2\) comes
from curling \(W/2\), and the other \(\Omega/2\) comes from
\(\operatorname{curl}((y\cdot\nabla)W)=(y\cdot\nabla)\Omega+\Omega\).

The stretching contraction is

\[
((\Omega\cdot\nabla)W)\cdot\Omega
 = \Omega\cdot S\Omega,
\]

because the antisymmetric part of \(G\) has zero quadratic form.

## 5. Localized enstrophy identity

Choose a smooth radial cutoff \(\chi_R(y)=\chi(y/R)\), equal to one on
\(|y|\leq R\) and zero on \(|y|\geq 2R\). The local Hilbert-triple chain rule
allows testing the vorticity equation with \(\chi_R\Omega\). Using
\(\nabla\cdot W=0\), the result is

\[
\begin{aligned}
\frac12\frac{d}{ds}\int\chi_R|\Omega|^2
&+\int\chi_R|\nabla\Omega|^2
 +\frac14\int\chi_R|\Omega|^2
 -\int\chi_R\,\Omega\cdot S\Omega\\
&+\int \nabla\Omega:(\Omega\otimes\nabla\chi_R)
 -\frac12\int (W\cdot\nabla\chi_R)|\Omega|^2\\
&-\frac14\int (y\cdot\nabla\chi_R)|\Omega|^2=0.
\end{aligned}
\]

All spatial integrals here are over \(\mathbb R^3\). The coefficient \(+1/4\)
is the net similarity-drift contribution: the term
\(\frac12(y\cdot\nabla)\Omega\) contributes \(-3/4\|\Omega\|_2^2\),
while the explicit \(+\Omega\) contributes \(+\|\Omega\|_2^2\).

## 6. Periodicity and removal of the cutoff

The twisted periodicity of \(W\), differentiated in the weak sense, gives

\[
\Omega(s+P,y)=\det(R)\,R\Omega(s,R^{-1}y)
\]

for almost every \(y\). Since \(R\) is an isometry and \(\chi_R\) is radial,
the localized enstrophy has equal traces at \(s=0\) and \(s=P\). Thus the
time-derivative term integrates to zero over a period.

The three spatial cutoff errors vanish as \(R\to\infty\):

\[
\left|\int_0^P\!\!\int
 \nabla\Omega:(\Omega\otimes\nabla\chi_R)\right|
 \leq \frac{C}{R}\|\nabla\Omega\|_{L^2_{s,y}}\|\Omega\|_{L^2_{s,y}}
 \longrightarrow0,
\]

\[
\left|\int_0^P\!\!\int
 (W\cdot\nabla\chi_R)|\Omega|^2\right|
 \leq \frac{C}{R}\int_0^P\!\!\int |W||\Omega|^2
 \longrightarrow0,
\]

and

\[
\left|\int_0^P\!\!\int
 (y\cdot\nabla\chi_R)|\Omega|^2\right|
 \leq C\int_0^P\!\!\int_{|y|\geq R}|\Omega|^2
 \longrightarrow0.
\]

The main terms converge by the integrability established in Section 3.
Therefore the candidate global identity is

\[
\boxed{
\frac1P\int_0^P\!\!\int_{\mathbb R^3}\Omega\cdot S\Omega
=
\frac1P\int_0^P\|\nabla\Omega(s)\|_2^2\,ds
+\frac14\frac1P\int_0^P\|\Omega(s)\|_2^2\,ds.
}
\tag{1}
\]

For a profile with viscosity \(\nu\), the first term on the right is multiplied
by \(\nu\). The Lean weak-profile predicate in this repository is normalized
to \(\nu=1\).

## 7. Extension of the strain-excess hierarchy to the weak class

Define

\[
A=\frac1P\int_0^P\|\nabla\Omega(s)\|_2^2\,ds,\qquad
B=\frac1P\int_0^P\|\Omega(s)\|_2^2\,ds.
\]

For a nonzero divergence-free \(W\in L^6(\mathbb R^3)\), \(B>0\):
otherwise \(\operatorname{curl}W=0\) and \(\operatorname{div}W=0\), so
\(\Delta W=0\); the harmonic \(L^6(\mathbb R^3)\) field must vanish.
Likewise \(A>0\), since \(\nabla\Omega=0\) and \(\Omega\in L^2\) would force
\(\Omega=0\).

Let \(\lambda=\lambda_{\max}(S)\). Since
\(\Omega\cdot S\Omega\leq\lambda|\Omega|^2\), (1) gives

\[
\overline{\int\lambda|\Omega|^2}\geq A+\frac14B.
\]

For any real \(c\), using \((\lambda-c)_+\geq\lambda-c\),

\[
M_1(c):=\overline{\int(\lambda-c)_+|\Omega|^2}
 \geq A+\left(\frac14-c\right)B.
\]

The right side is positive when \(c<\frac14+A/B\). Jensen's inequality with
the finite enstrophy measure \(P^{-1}|\Omega|^2\,ds\,dy\), of total mass \(B\),
then yields, for every \(p\geq1\),

\[
\boxed{
\overline{\int(\lambda-c)_+^p|\Omega|^2}
\geq
\frac{\left[A+(\frac14-c)B\right]^p}{B^{p-1}},
\qquad c<\frac14+\frac AB.
}
\tag{2}
\]

If the left side is infinite, the inequality is understood in the extended
sense and is automatic. Formula (2) extends the previously recorded smooth
profile threshold hierarchy to the weak certificate predicate, conditional
on the analytic closure of (1).

## 8. Exact scope and remaining checks

- The result uses the actual weak predicate's \(L^\infty_sL^6_y\),
  \(L^\infty_sL^2_y\), and \(L^2_{s,y}\) second-derivative bounds.
- The proof uses no pressure decay or pointwise far-field derivative bound;
  curl removes pressure and the cutoff errors are controlled by global
  Sobolev integrability.
- The local Hilbert-triple chain rule, weak curl identity, and twisted
  periodic trace must be independently checked and then formalized.
- The result is a necessary condition on any weak DSS profile. It does not
  show that the certificate's missing numerical data satisfy or violate it.
- It does not prove profile existence, stability, smooth-data matching, or
  finite-time blow-up.
- The companion exact-rational script checks only the Hölder/interpolation
  exponent bookkeeping and cutoff powers, not the PDE argument.

**Disposition:** promising analytic extension of the smooth enstrophy barrier
to the weak certificate class. Keep it as an uncommitted research draft until
an independent reviewer checks the local chain rule and all limiting steps.


## 9. Conditional blow-up sequence from the nonzero weak profile

The positivity \(B>0\) also gives a direct nontriviality witness for the
similarity-generated velocity. Since pointwise
\(|\operatorname{curl}W|^2\leq 2|\nabla W|^2\), there is a phase \(s_0\)
with \(\|\Omega(s_0)\|_2>0\), hence \(\|G(s_0)\|_2>0\). Differentiating the
twisted periodicity relation shows

\[
G(s_0+nP,y)=R\,G(s_0,R^{-1}y)\,R^{-1},
\qquad
\|G(s_0+nP)\|_2=\|G(s_0)\|_2
\]

for every integer \(n\), with the identities understood for the weak-gradient
representatives.

For the usual backward similarity variables
\(\tau=T-t=e^{-s}\), \(y=x/\sqrt{\tau}\), and
\(u(t,x)=\tau^{-1/2}W(s,y)\),

\[
\|\nabla_xu(t)\|_2=\tau^{-1/4}\|G(s)\|_2.
\]

Taking \(s_n=s_0+nP\) and \(t_n=T-e^{-s_n}\) gives \(t_n\uparrow T\) and

\[
\|\nabla_xu(t_n)\|_2
=e^{(s_0+nP)/4}\|G(s_0)\|_2\longrightarrow\infty.
\]

Thus any similarity-generated solution associated with such a nonzero exact
weak DSS profile has an explicit H^1 blow-up sequence. This is conditional on
the profile-to-physical-solution construction and does not by itself establish
that the profile exists, that it matches admissible smooth initial data, or
that the missing certificate is valid.


## 10. Certificate and Lean follow-up

### Interval-verifier consistency check

If the released certificate or a derived interval artifact supplies rigorous enclosures for
\(A\), \(B\), and \(M_1(c)\), the verifier should add the necessary check

\[
M_1(c)\geq A+\left(\frac14-c\right)B.
\]

Use outward-rounded interval arithmetic for the right-hand side. If its certified
lower endpoint is \(D_->0\), and \(B\leq B_+\), then the second-moment consequence
also gives

\[
M_2(c)\geq \frac{D_-^2}{B_+}.
\]

A certified upper endpoint for \(M_1(c)\) or \(M_2(c)\) below the corresponding
lower bound falsifies the supplied certificate data. Passing this check is only
a necessary consistency test; it does not prove existence of the exact profile.
The standalone exact-rational helper is
research/weak_dss_enstrophy_interval_check_20261205_GPT62.py, with tests in
research/test_weak_dss_enstrophy_interval_check_20261205_GPT62.py. It combines
already-certified rational endpoints exactly, rejects floating-point endpoints,
checks optional first/second-moment bounds and an upper envelope for the strain-excess moment,
and does not validate the Arb/FLINT enclosures or the missing certificate itself.

### Suggested Lean decomposition

1. Extract \(W,G,H,P,R\) from WeakPeriodicSimilarityProfileExists.
2. Define weak vorticity and prove its \(L^\infty_sL^2_y\) and
   \(L^2_sH^1_y\) bounds from \(G,H\).
3. Prove the \(L^4_sL^3_y\) and \(L^8_sL^{12/5}_y\) interpolation lemmas.
4. Derive the distributional curl equation by testing the weak momentum
   equation against curls of compactly supported smooth fields.
5. Prove local \(H^{-1}\) time-derivative regularity and state a reusable
   Hilbert-triple chain-rule lemma.
6. Prove the localized enstrophy identity for radial cutoffs.
7. Derive twisted periodicity of vorticity and cancel the endpoint traces.
8. Prove each cutoff error tends to zero, then pass to the global averaged
   identity.
9. Prove nontriviality implies \(B>0\), and derive the threshold/Jensen
   hierarchy.
10. Connect the nonzero profile phase to the similarity-generated \(H^1\)
    blow-up sequence, keeping the smooth-data matching theorem separate.


## 11. Closure of the previously open localized cutoff-flux condition

The existing note LOCALIZED_STRAIN_EXCESS_CUTOFF_IDENTITY.md identifies the
velocity-weighted annular flux

\[
\frac1R\overline{\int_{R\leq|y|\leq2R}|W||\Omega|^2}
\]

as an outstanding condition for passing from the localized to the global
enstrophy identity. The weak-profile bounds above close this condition
directly: \(W|\Omega|^2\in L^1((0,P)\times\mathbb R^3)\), so

\[
\frac1R\int_0^P\!\!\int_{R\leq|y|\leq2R}|W||\Omega|^2
\leq
\frac1R\int_0^P\!\!\int_{\mathbb R^3}|W||\Omega|^2
\longrightarrow0.
\]

The other tail condition in that note follows from
\(\Omega\in L^2((0,P)\times\mathbb R^3)\). Thus the weak certificate
hypotheses supply both cutoff-removal conditions (5) in the localized
identity without assuming a uniform pointwise bound or pointwise decay
for \(W\). The proof still requires the local chain rule and twisted
periodic endpoint argument already recorded above.


### Quantitative bound for the velocity-weighted flux

The cutoff argument can be made quantitative. Let \(C_S\) be a vector-valued
Sobolev constant for \(\|\Omega\|_6\leq C_S\|\nabla\Omega\|_2\), and set

\[
M_W=\|W\|_{L^\infty_sL^6_y},\quad
M_\Omega=\|\Omega\|_{L^\infty_sL^2_y},\quad
D_\Omega=\|\nabla\Omega\|_{L^2_{s,y}}.
\]

The pointwise interpolation inequality and Sobolev give

\[
\int_0^P\|\Omega(s)\|_{12/5}^{8}\,ds
\leq C_S^2 M_\Omega^6D_\Omega^2.
\]

Finite-interval embedding \(L^8(0,P)\subset L^2(0,P)\) therefore yields

\[
\int_0^P\!\!\int |W||\Omega|^2
\leq C_S^{1/2}P^{3/4}
M_W M_\Omega^{3/2}D_\Omega^{1/2}.
\]

The Lean predicate measures \(G\) and \(H\) as nested continuous-linear maps,
so their pointwise norms are operator norms. For a \(3\times3\) matrix,
\(\|G\|_F\leq\sqrt3\|G\|_{\rm op}\) and
\(|\operatorname{curl}W|\leq\sqrt2\|G\|_F\), giving
\(M_\Omega\leq\sqrt6\|G\|_{L^\infty L^2}\).
For the Hessian tensor, its Hilbert--Schmidt norm is at most three times
its bilinear operator norm; applying the curl estimate to its three
spatial slices gives
\(\|\nabla\Omega\|_2\leq3\sqrt2\|H\|_2\). Thus the common certificate
constant gives
\[
M_W\leq C_0^{1/6},\quad
M_\Omega\leq(6C_0)^{1/2},\quad
D_\Omega\leq(18C_0)^{1/2}.
\]
Consequently,
\[
\boxed{
\int_0^P\!\!\int |W||\Omega|^2
\leq 2\cdot3^{5/4}C_S^{1/2}P^{3/4}C_0^{7/6}.
}
\]

This supplies an explicit upper bound for the annular transport flux from
the weak predicate's own norm bounds. It can be evaluated against the
released certificate's \(C_0\) and \(P\), once those data are public.


## 12. Duplication-control note

The checkout already contains WEAK_CERTIFICATE_ENSTROPHY_BARRIER_20261205.md
and an open periodic-profile-balance PR. Treat this document as an independent
proof audit and explicit quantitative closure of the velocity-weighted cutoff
flux, not as an automatic claim of a wholly new theorem. Before integration,
compare line by line with the existing weak barrier and PR #11; retain only the
newly justified estimates, operator-norm constants, and proof obligations.
Do not open a duplicate PR.


## 13. Explicit twisted-periodic endpoint trace

For an orthogonal isometry \(R\), the curl transformation is

\[
\Omega(s+P,y)=\det(R)\,R\Omega(s,R^{-1}y),
\qquad |\det(R)|=1.
\]

For the radial cutoff \(\chi_R(y)=\chi(|y|/R)\), change of variables
\(y=Rz\) therefore gives

\[
\int_{\mathbb R^3}\chi_R(y)|\Omega(P,y)|^2\,dy
=
\int_{\mathbb R^3}\chi_R(z)|\Omega(0,z)|^2\,dz.
\]

The local Hilbert-triple chain rule gives
\(\Omega\in C([0,P];L^2(K))\) on each bounded set \(K\) containing the
cutoff support, so \(B_R(s)=\int\chi_R|\Omega(s)|^2\) is continuous.
The twisted relation therefore identifies the actual endpoint traces used
in the integrated enstrophy identity, not merely a formal pointwise
periodicity assertion. The determinant factor is harmless after taking the
squared norm, including when \(R\) reverses orientation.


## 14. Quantitative upper bound on the required mean stretching

The same weak norms also give an upper bound on the stretching term. Let
\(G_0=\|G\|_{L^\infty_sL^2_y({\rm op})}\) and
\(H_0=\|H\|_{L^2_{s,y}({\rm op})}\). In the following interpolation,
\(G\) is measured with its matrix Frobenius norm and \(\Omega\) with its
Euclidean vector norm. Operator-to-Frobenius conversion and Sobolev yield

\[
\|G\|_{L^4_sL^3_y}
\leq 3^{3/4}C_S^{1/2}G_0^{1/2}H_0^{1/2},
\]

\[
\|\Omega\|_{L^4_sL^3_y}
\leq \sqrt2\,3^{3/4}C_S^{1/2}G_0^{1/2}H_0^{1/2}.
\]

Hölder in time and space therefore gives

\[
\frac1P\int_0^P\!\!\int |G||\Omega|^2
\leq
2\cdot3^{9/4}C_S^{3/2}P^{-3/4}G_0^{3/2}H_0^{3/2}.
\]

Since \(\Omega\cdot S\Omega\leq |G||\Omega|^2\), the exact weak-profile
identity implies the necessary condition

\[
\boxed{
A+\frac14B
\leq
2\cdot3^{9/4}C_S^{3/2}P^{-3/4}G_0^{3/2}H_0^{3/2}.
}
\]

For a common certificate constant \(C_0\) with
\(G_0^2\leq C_0\) and \(H_0^2\leq C_0\), this simplifies to

\[
A+\frac14B
\leq
2\cdot3^{9/4}C_S^{3/2}P^{-3/4}C_0^{3/2}.
\]

Writing the right-hand side as \(U\), we also have
\(M_1(c)\leq U+(-c)_+B\), since
\((\lambda-c)_+\leq\lambda_++(-c)_+\). The interval helper uses this
upper envelope when comparing it with the lower bound for \(M_1(c)\),
including negative thresholds.

This is a necessary certificate consistency bound, not a sufficient
existence criterion. Once interval enclosures for \(A,B,P,C_0\) are available,
a certified lower bound for \(A+B/4\) exceeding the right-hand upper bound
would rule out the proposed weak profile.
