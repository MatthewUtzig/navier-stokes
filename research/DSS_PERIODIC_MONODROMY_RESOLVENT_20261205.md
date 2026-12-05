# Periodic monodromy resolvent for time-dependent skew-adjoint mode coupling

Date: 2026-12-05
Status: exact finite-dimensional periodic boundary-value lemma; conditional application to DSS return maps. Not a profile-existence or blow-up theorem.

## Setup

Let S>0, lambda be real, K:[0,S]->C^{n x n} be continuous with K(s)^*=-K(s), and extend K and F periodically. Consider

    c'(s) + (lambda I + K(s)) c(s) = F(s).

Let U solve

    U'(s) = -K(s) U(s),   U(0)=I.

Since K is skew-Hermitian, differentiation gives (U^*U)'=0, hence U(s) is unitary.

## Exact variation-of-constants and monodromy condition

Set c(s)=exp(-lambda s) U(s) z(s). Direct differentiation gives

    z'(s) = exp(lambda s) U(s)^* F(s).

Define

    G = integral_0^S exp(lambda t) U(t)^* F(t) dt,
    M = U(S).

Then

    c(S) = exp(-lambda S) M (c(0)+G).

The periodic boundary condition c(S)=c(0) is therefore equivalent to

    (I - exp(-lambda S) M)c(0) = exp(-lambda S) M G.       (P)

This is the exact finite-dimensional monodromy equation. It remains valid when K(s1) and K(s2) do not commute.

## Invertible and resonant cases

Because M is unitary:

- If lambda != 0, exp(-lambda S) has modulus different from one, so I-exp(-lambda S)M is invertible. The periodic solution is unique.
- If lambda=0, periodic solvability is equivalent to the right-hand side of (P) being orthogonal to ker(I-M)^*. Since M is unitary, this is the eigenspace of M with eigenvalue 1. Equivalently, if P_1 is the orthogonal projection onto Fix(M), the compatibility condition is P_1 G=0.
- In the resonant case, the component of c(0) in Fix(M) is free; the orthogonal complement is uniquely determined.

For lambda != 0, the initial value obeys the quantitative bound

    ||c(0)|| <= exp(-lambda S) / |1-exp(-lambda S)| * ||G||.

The bound is a monodromy estimate, not a uniform-in-s Sobolev estimate.

## Recovery of the constant-generator Floquet shift

If K(s)=K is constant and K v_j=i kappa_j v_j, then M v_j=exp(-i kappa_j S)v_j. Its eigenvalue is 1 exactly when kappa_j S is an integer multiple of 2 pi. This is precisely the angular/temporal resonance condition m omega+kappa_j=0, up to the Fourier sign convention. Thus the previous shifted Fourier denominator is the constant-generator specialization of the monodromy condition.

## DSS interpretation and limits

For a relative-periodic DSS ansatz with a time-dependent co-moving angular generator, diagonalizing K(s) pointwise is not sufficient: the generators need not commute, and the relevant spectral object is the one-period evolution M, not the instantaneous spectrum. The monodromy equation supplies the correct periodic solvability test without assuming commutation.

Before applying this to a PDE profile, one must derive K(s) from the actual co-moving frame, prove the coefficient equation and periodicity, and control the pressure reconstruction and remainder terms. This lemma does not establish a DSS profile, convergence of an asymptotic expansion, a Navier-Stokes solution, or blow-up.

## Proof check

The proof uses only variation of constants and unitarity of U. The identity (U^*U)'=U^*K U-U^*K U=0 follows from U'=-KU and K^*=-K. The resonance condition is the finite-dimensional Fredholm alternative for the normal matrix I-M.
