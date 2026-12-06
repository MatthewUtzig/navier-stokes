# Strict Hardy gap for weighted strain in strong DSS profiles

**Date:** 2026-12-06  
**Status:** rigorous strict necessary condition, conditional on the strong-profile hypotheses below; not a profile-existence or blow-up theorem.

Let a nonzero smooth divergence-free backward discretely self-similar profile W(s,y) be periodic up to an orthogonal isometry on s in [0,P], with viscosity nu=1. Assume the decay and regularity needed for the vorticity enstrophy identity, Hardy's inequality, and all integrations by parts. Set omega=curl W,
A^2 = integral_0^P integral_R3 |omega|^2,
B^2 = integral_0^P integral_R3 |grad omega|^2,
and Lambda = ess sup_(s,y) (1+|y|)^2 |S(s,y)|_F, where S is the symmetric velocity gradient.

The period-averaged enstrophy identity is
T := integral_0^P integral_R3 omega^T S omega = A^2/4 + B^2 > 0.
Pointwise omega^T S omega <= |S|_F |omega|^2, hence
T <= Lambda I, where I = integral_0^P integral_R3 (1+|y|)^(-2)|omega|^2.

Two inequalities used in the non-strict Hardy threshold are actually strict for every nonzero admissible profile:
I < A^2,
I < 4 B^2.
The first follows because (1+|y|)^(-2) < 1 for almost every y != 0 and omega is not identically zero. For the second,
I < integral_0^P integral_R3 |omega|^2/|y|^2 <= 4 B^2.
The first inequality is strict since (1+r)^(-2) < r^(-2) for every r>0. The final inequality is the three-dimensional Hardy inequality, applied componentwise:
integral_R3 |f|^2/|y|^2 <= 4 integral_R3 |grad f|^2, for f in H^1(R3).
The assumed profile decay puts each vorticity component in H^1.

Since T>0, division gives
Lambda > 1/4 + B^2/A^2,
Lambda > 1/4 + A^2/(16 B^2).
Writing x=B^2/A^2>0 and taking the maximum,
Lambda > 1/4 + max{x, 1/(16x)} >= 1/2.
Therefore every nonzero strong profile in this class satisfies the strict universal threshold Lambda > 1/2.

The strictness is qualitative: it does not provide a universal positive gap above 1/2. A sequence of profiles could in principle approach the threshold while failing to attain it. A certificate with Lambda <= 1/2 excludes a nonzero profile under these hypotheses; a certificate with Lambda > 1/2 is not thereby validated as a profile.

## Proof boundary and certificate use

1. The enstrophy identity and decay hypotheses must be verified for the actual profile class; the lemma does not upgrade a weak profile to a strong one.
2. A, B > 0 follow for a nonzero profile under the stated identity and regularity.
3. The strict Hardy gap is not a blow-up theorem and does not establish existence of a DSS profile.
4. A validated computation should enclose A^2, B^2, Lambda, the enstrophy residual, and analytic spatial tails. A grid maximum is not an enclosure of the essential supremum.
5. The result is an inexpensive exclusion filter for certificate intake and a consistency check for any proposed profile.

## Exact scalar regression

For x>0, g(x)=1/4+max{x,1/(16x)} has minimum 1/2, attained only at x=1/4. The strict Hardy inequalities imply Lambda>g(x), hence Lambda>1/2. The accompanying exact-rational checker verifies the scalar minimization and interval exclusion logic; it does not prove the PDE identity or Hardy's inequality.
