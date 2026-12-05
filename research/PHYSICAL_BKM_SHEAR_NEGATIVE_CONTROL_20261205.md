# Actual unforced periodic shear: end-to-end BKM negative control

Date: 2026-12-05. Classification: exact regular solution, rigorous
arithmetic enclosures and integration regression. This is deliberately
not a singular solution. It tests the receipt path added in PRs
#546, #550, #556 and #566 on a mathematically explicit trajectory.

## 1. Exact global classical solution

On the 2*pi-periodic three-dimensional torus, take viscosity nu>0
and finitely many distinct positive integer modes k with coefficients
a_k>0. Define

    u(t,x,y,z) = (sum_k a_k exp(-nu*k^2*t) sin(k*y), 0, 0).

The field is smooth, divergence-free and has finite kinetic energy.
Because u depends only on y and has only an x component,
(u dot grad)u=0. With spatially constant pressure it satisfies
the exact unforced Navier-Stokes equations for all t>=0.

Its vorticity has only a z component, up to sign:

    omega_z = -sum_k k*a_k exp(-nu*k^2*t) cos(k*y).

All coefficients are positive. The triangle inequality gives an upper
bound for |omega_z| attained at y=0. Therefore

    g(t)=||omega(t)||_infty=sum_k k*a_k exp(-nu*k^2*t),

    integral_a^b g dt =
      sum_k a_k/(nu*k) * [exp(-nu*k^2*a)-exp(-nu*k^2*b)],

    integral_0^infinity g dt = sum_k a_k/(nu*k) < infinity.

For a nonnegative piecewise constant time weight, sum the corresponding
weighted cell integrals. Thus both upper and lower BKM receipts can be
generated for a real, regular trajectory without a numerical PDE solver.

## 2. Exact rational exponential enclosure

For rational x>=0, write x=2^m y with 0<=y<=1. The alternating series
for exp(-y) has decreasing term magnitudes, so the degree-31 partial
sum is a lower bound and degree-32 partial sum is an upper bound.
Outward round them on a dyadic 2^-80 grid. Square both nonnegative
bounds m times, outward rounding each step. Monotonicity of squaring
on [0,1] proves the enclosure for exp(-x). Clamp to [0,1] only where
appropriate. For x=0 return [1,1] exactly.

Apply interval subtraction and nonnegative coefficients to the exact
mass formula; clip a negative lower difference to zero by exponential
monotonicity. Final receipt values are outward rounded on a dyadic
2^-40 grid. No floating-point exponential or approximate PDE
trajectory enters the certificate.

## 3. Physical frequency negative control

By Fourier orthogonality, the relative kinetic energies of the modes
are proportional to e_k(t)=a_k^2 exp(-2*nu*k^2*t). Thus the mean
frequency q=Z/E is the probability-weighted average of k^2.

Vorticity stretching vanishes for this solution, so the exact identity
from PR #556 becomes

    (log q)'=-2*nu*(P/Z-q).

The spectral debt cancels the logarithmic endpoint term exactly.
Any sound conservative endpoint and spectral-debt enclosures must
therefore yield zero from that particular nonnegative BKM lower
receipt. A strictly positive output there would indicate an invalid
enclosure or implementation error. This does not mean that the actual
BKM mass is zero; its explicit positive finite value is given above.

The helper bounds endpoint frequencies by outward energy and
enstrophy ratios and intersects with the exact mode-frequency range.
Also q is nonincreasing, because q'=-2*nu*Var(k^2). On [a,b], a lower
bound for the probability mass at k^2 is e_k(b)_lo/sum_j e_j(a)_hi
since each mode energy decreases. This gives sound time-uniform band
lower bounds for the multiband helper from PR #566.

## 4. End-to-end weighted receipt regression

Use nu=1/10 and modes (k,a_k)=(1,1),(2,1/2). The exact total physical
BKM mass over the entire infinite future is 25/2.

Generate two lower receipts on grids (0,2,3) and (0,1,3) with weights
(1,1/4) and (1/4,1), and one upper receipt on (1,2) with weight 1.
These are analytic bounds on the *same actual* regular trajectory.
After common refinement, the lower multipliers (4/5,4/5) and upper
multiplier 3/5 produce unit load on every cell. The resulting bound
must agree with the direct [0,3] mass within the outward-rounding
budget and must be strictly below the total 25/2.

Tests bind the real calculated receipts to a deterministic analytic
trajectory manifest and proof hashes. The local allowlist is a
test-local authority, not a deployed signature, admission or trust
service. The scope terminal is a finite bookkeeping horizon, not
a singular time of this solution. Tampering with the computed mass
must invalidate the approved receipt digest.

## 5. Validation boundary

Run from research/:

    python3 -B -m unittest -v test_shear_bkm_negative_control

The explicit shear and its analytic bounds provide a regular negative
control for the receipt chain. They neither verify a candidate singular
profile nor establish divergent BKM mass for any initial data.
No Moana worker is enrolled or dispatched by this package, and no
runtime or network policy is modified.
