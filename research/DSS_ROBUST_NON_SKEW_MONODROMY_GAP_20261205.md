# Robust periodic monodromy gap with a non-skew perturbation

Date: 2026-12-05

Status: finite-dimensional periodic ODE lemma. Conditional application to a Navier–Stokes similarity-profile coefficient equation only; not a profile-existence or blow-up theorem.

## Motivation

A periodic coefficient reduction may contain a skew-adjoint co-moving generator plus a symmetric strain, damping defect, or other non-skew contribution. The purely unitary monodromy estimate is not stable under simply dropping that contribution. This lemma retains it through an integrated bound on the Hermitian part.

## Lemma

Let S>0, lambda>0, and let A:[0,S]->C^{n x n} be continuous. Write

    A(s) = K(s) + H(s),
    K(s)^* = -K(s),   H(s)^* = H(s),

and set

    eta = integral_0^S ||H(s)||_op ds.

Let U solve

    U'(s) = -A(s) U(s),   U(0)=I,

and let M=U(S). If eta < lambda*S, then every continuous S-periodic F admits a unique S-periodic solution c of

    c'(s) + (lambda*I + A(s)) c(s) = F(s).

Define

    G = integral_0^S exp(lambda*t) U(t)^{-1} F(t) dt,
    q = exp(-lambda*S + eta).

Then q<1 and

    c(0) = (I-exp(-lambda*S) M)^{-1} exp(-lambda*S) M G,

with the explicit bound

    ||c(0)|| <= q/(1-q) ||G||.

Moreover,

    ||U(t)||_op <= exp(eta_t),
    ||U(t)^{-1}||_op <= exp(eta_t),
    eta_t = integral_0^t ||H(s)||_op ds,

and hence

    ||G|| <= integral_0^S exp(lambda*t + eta_t) ||F(t)|| dt.

The same conclusion holds for any measurable H with integrable operator norm and any A for which the fundamental matrix is absolutely continuous and the evolution equation holds almost everywhere.

## Proof

For any solution y'=-(K+H)y,

    d/ds ||y||^2 = -2 Re <y,(K+H)y> = -2 <y,H y>.

Thus the upper and lower differential inequalities give

    exp(-eta_t)||y(0)|| <= ||U(t)y(0)|| <= exp(eta_t)||y(0)||.

The upper estimate gives ||U(t)||<=exp(eta_t). Applying the lower estimate to U(t)^{-1} gives ||U(t)^{-1}||<=exp(eta_t).

Set c(s)=exp(-lambda*s) U(s) z(s). Differentiation gives z'(s)=exp(lambda*s)U(s)^{-1}F(s), so z(S)=c(0)+G and

    c(S)=exp(-lambda*S) M(c(0)+G).

Periodicity is equivalent to

    (I-exp(-lambda*S)M)c(0)=exp(-lambda*S)M G.

Since ||exp(-lambda*S)M||<=exp(-lambda*S+eta)=q<1, the inverse exists by the Neumann series and has norm at most 1/(1-q). This proves the formula and bound. The same contraction gives uniqueness. The estimate for G follows from the bound on U^{-1}.

## Why the condition is useful

For a strictly positive coefficient damping lambda, the unitary case H=0 has q=exp(-lambda*S). The lemma permits a nonzero symmetric component provided its accumulated operator norm is smaller than the damping budget lambda*S. It therefore gives a quantitative robustness margin for a periodic coefficient equation without diagonalizing a time-dependent generator or assuming that A(s1) and A(s2) commute.

For a DSS expansion with lambda_m=(m+1)/2, the condition becomes eta < (m+1)S/2. The estimate is only as useful as the derivation of A, H, F and their norms from the actual profile. In particular, it does not supply those bounds, close the pressure equation, establish a DSS profile, or construct a Navier–Stokes solution.

## Evidence boundary

The companion script checks the constant scalar specialization and the contraction bound numerically. It is a regression/sanity check, not a proof of the matrix evolution estimates or any PDE hypothesis.
