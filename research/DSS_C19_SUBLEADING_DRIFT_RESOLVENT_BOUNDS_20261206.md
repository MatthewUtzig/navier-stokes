# C19 parity-resolved resolvent bounds for subleading similarity coefficients

**Status:** exact estimate for the diagonal drift/rotation block. The profile-dependent operator is not included in this estimate; its coupling must be handled separately.

## 1. Similarity drift by homogeneous degree

The similarity equation contains the rotationally invariant drift

    (1/2) W + (1/2)(y . grad)W.

On a homogeneous coefficient of degree d, this contributes (1+d)/2. For the subleading degrees d=-1-2r, r>=1, the scalar drift is -r.

With D=partial_s+Omega*A and the C19 half-period mode indices (q,j), the diagonal block is

    D_r = -r*I + D,
    D e_(q,j) = i*(2*pi/S)*(2*q+j)*e_(q,j).

Writing m=2*q+j,

    | -r + i*(2*pi/S)*m |^2
      = r^2 + (2*pi/S)^2*m^2.

## 2. Three exact diagonal sectors

Let P0 project onto m=0 (j even and q=-j/2), Po onto odd j, and Pe onto even j with m!=0.

For r>=1:

**Resonant sector**

    ||D_r^(-1) P0|| = 1/r.

The similarity drift removes the zero-frequency singularity at every strictly subleading homogeneous level.

**Odd-angular sector**

Since j odd implies m odd and |m|>=1,

    ||D_r^(-1) Po||
      <= 1/sqrt(r^2 + (2*pi/S)^2).

**Even-angular nonresonant sector**

Since j even and m!=0 implies |m|>=2,

    ||D_r^(-1) Pe||
      <= 1/sqrt(r^2 + (4*pi/S)^2).

The last two constants are sharp for the diagonal block. For r=0, P0 remains a genuine infinite-dimensional kernel; on its orthogonal complement the inverse bounds are S/(2*pi) on odd j and S/(4*pi) on even nonresonant j.

## 3. How to use the estimate in a validated coefficient recursion

For a subleading coefficient equation of the form

    (D_r + K) a = g,

where K is the profile-dependent linearized part, use D_r as a Fourier-diagonal preconditioner. The exact diagonal inverse multipliers above give modewise interval bounds.

If K is bounded and the whole-space Neumann condition

    ||D_r^(-1) K|| < 1

is established, then

    (D_r+K)^(-1) = (I+D_r^(-1)K)^(-1) D_r^(-1),

with

    ||(D_r+K)^(-1)||
      <= ||D_r^(-1)|| / (1-||D_r^(-1)K||).

Because P0 has diagonal inverse norm 1/r, the full-space bound is at best 1/r without further structure. The sharper odd/even constants are useful for a block preconditioner, but they cannot be applied to the full operator if K couples those sectors.

A more precise treatment isolates P0 and Q=I-P0:

    A_QQ = Q(D_r+K)Q.

If QD_rQ is inverted on Q and

    ||(QD_rQ)^(-1) QKQ|| < 1,

then A_QQ is invertible. The remaining resonant block is controlled by the Schur complement

    S0 = P0(D_r+K)P0
         - P0 K Q (A_QQ)^(-1) Q K P0.

This is an exact block factorization. It identifies the estimates still needed: the profile-dependent off-diagonal couplings and invertibility of S0. No such bounds are claimed here.

## 4. Symmetry caveat

The co-moving reflection involution from the companion note commutes with the full linearized operator under the stated hypotheses. It splits the full problem into reflection-even and reflection-odd sectors. It does not, by itself, imply that the full profile-dependent operator preserves odd/even angular j separately. Do not assume that it does.

The parity-resolved diagonal bounds are therefore preconditioner information, not a full spectral theorem.

## 5. Reproducibility and proof obligations

- Verify the exact homogeneous degrees and drift coefficient in the paper's expansion.
- Verify the sign convention for the co-moving rotation generator.
- Isolate the m=0 resonant block explicitly.
- Bound the profile-dependent K blocks, including P0-Q couplings.
- If using a Neumann argument, prove its operator-norm condition with validated constants.
- If using a Schur complement, rigorously enclose S0 and its inverse.
- Do not infer full-operator invertibility from the diagonal gap alone.

This estimate sharpens the preconditioner available for subleading DSS profile coefficients; it does not prove the exact profile or the blow-up theorem.
