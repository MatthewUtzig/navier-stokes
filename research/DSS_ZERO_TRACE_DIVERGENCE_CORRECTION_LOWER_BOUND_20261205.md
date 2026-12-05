# Lower bound for every zero-trace critical Bogovskii correction

**Date:** 2026-12-05 18:35 UTC
**Parent:** `DSS_RADIAL_LEADING_TAIL_BOGOVSKII_OBSTRUCTION_20261205.md`
**Status:** conditional functional-analytic lemma; not a profile construction or blow-up theorem.

## Question

The preceding cutoff audit shows that a nonzero radial coefficient in a homogeneous degree -1 tail produces a divergence defect whose annular L^(3/2) norm has a positive scale-invariant limit. Does this merely prevent the standard *upper-bound argument* from proving that a Bogovskii correction is small, or does it force every zero-trace correction to remain non-small in L^3?

The latter is true in the standard W_0^(1,3/2) correction class.

## Lemma (universal lower bound)

Let A={a<|y|<b} be a fixed bounded Lipschitz annulus in R^3. Let f in L^(3/2)(A), and let z in W_0^(1,3/2)(A;R^3) satisfy div z=f in distributions. Let C_A be any constant for the Sobolev inequality

||z||_(L^3(A)) <= C_A ||grad z||_(L^(3/2)(A)).

Then

||z||_(L^3(A)) >= (sqrt(3) C_A)^(-1) ||f||_(L^(3/2)(A)).

### Proof

Pointwise, |div z|=|tr(grad z)| <= sqrt(3)|grad z|_F. Taking L^(3/2) norms gives

||f||_(3/2) <= sqrt(3)||grad z||_(3/2).

The Sobolev inequality gives ||grad z||_(3/2) >= C_A^(-1)||z||_3. Combining the inequalities proves the claim.

No property of the particular Bogovskii construction is used. The lower bound applies to every zero-trace solution of the divergence equation in this Sobolev class.

## Scale-invariant annular form

For A_R=R A, let f_R be a source and z_R in W_0^(1,3/2)(A_R) solve div z_R=f_R. The scale-invariant Sobolev inequality in dimension three has the same constant C_A after rescaling, so

||z_R||_(L^3(A_R)) >= (sqrt(3) C_A)^(-1)||f_R||_(L^(3/2)(A_R)).

Suppose a radial cutoff of a divergence-free tail

W(r,omega)=r^(-1)A(omega)+O(r^(-1-delta))

produces f_R=grad chi(r/R) dot W. If the leading radial coefficient A_r=A dot omega is nonzero on a set sampled by chi', the leading source norm converges to a strictly positive constant F_0. The remainder is O(R^(-delta)); hence

liminf_(R->infinity)||f_R||_(3/2) >= F_0 > 0,

and therefore

liminf_(R->infinity)||z_R||_3 >= F_0/(sqrt(3) C_A) > 0.

Thus no choice of zero-trace correction in W_0^(1,3/2) can make the critical L^3 correction vanish for this fixed radial-cutoff source.

## Scope and caveats

1. The conclusion is conditional on the actual leading radial coefficient being nonzero on the transition region and on the stated tail remainder.
2. The correction must have zero trace on the annulus and solve the same divergence equation. A correction with nonzero boundary trace, a different localization source, or a coupled cancellation that changes f_R is outside this lemma.
3. This does not show that the Alpöge–Buckmaster profile has A_r nonzero. Its actual coefficient and cutoff must be extracted from the primary construction/certificate.
4. This does not show that their stability theorem requires a vanishing L^3 correction. The exact perturbation topology and allowed size must be read from the theorem.
5. Energy-topology smallness can coexist with this critical lower bound: the same scale-invariant construction may have ||grad z_R||_2 and ||z_R||_6 tending to zero while ||z_R||_3 stays bounded below. There is no contradiction because these are different norms.
6. This is an obstruction to one particular radial-cutoff/zero-trace correction route, not a disproof of the claimed blow-up construction and not a Navier–Stokes blow-up theorem.

## Immediate proof-audit consequence

When auditing a proposed cutoff argument, compute the leading radial coefficient first. If it is nonzero, do not spend effort trying to improve the Bogovskii operator's upper bound: the elementary divergence inequality already supplies a universal positive lower bound in L^3 for every admissible zero-trace correction. Instead, investigate a different cutoff/source, a non-zero-trace gluing scheme with its boundary terms controlled, or the exact energy-space stability theorem.

## Reproducibility

Run:

```sh
python3 -B -W error research/check_zero_trace_divergence_lower_bound.py
```

The companion checker verifies the exact scaling exponents and the dimension-three trace constant algebra. It does not compute C_A or certify a profile tail.
