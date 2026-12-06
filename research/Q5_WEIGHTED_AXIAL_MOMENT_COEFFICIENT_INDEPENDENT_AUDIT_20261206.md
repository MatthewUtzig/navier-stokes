# Q5 weighted axial-moment coefficient: independent exact-rational correction

**Date:** 2026-12-06  
**Status:** exact arithmetic audit; source-pinned package remains invalid and no downstream endpoint result is accepted.

## Finding

The Q5 weighted axial-moment package records
```
D_ax = 1,094,108,220.
```
Re-evaluating the formula printed in its own `check.py` with the same directed rational inputs gives
```
D_ax = 1,094,108,326.
```
The difference is 106. This is not a floating-point rounding effect: all operations below use Python `Fraction`, including the cube-ceiling comparison.

The printed coefficient assertion in the existing checker is therefore false for its displayed formula and constants. The existing package must not be treated as passing.

## Reproduced expression

Use the package inputs
```
a=1/10000, nu=1/20, T=3/50,
U_axial=90.21, sqrt(2*pi)_upper=2.506629,
Z1_lower=98.9577.
```
Machin's identity with alternating arctangent partial sums gives directed rational bounds `pi_lower < pi < pi_upper`; positive Taylor sums through degree 20 give strict lower bounds `e_lower < e` and `e4_lower < e^4`. The package's displayed expression is
```
I4_upper = 1/16 + 3/(16*e4_lower)
C_U = (2*pi_upper*2.506629/a) * (1+(90.21+1/20)*3/50)^2
D_cube = 12*(2/a)^3*(2*pi_upper/a)^2
         * I4_upper^2 * C_U/(3*e_lower).
```
Exact integer cube comparisons give
```
(1,094,108,325)^3 < D_cube <= (1,094,108,326)^3.
```
Thus 1,094,108,326 is the least integer whose cube dominates this *displayed upper-bound expression*.

This does not independently prove the full PDE estimate; it audits only the scalar coefficient formula and its directed inputs.

## Source-integrity blocker

The package's `INPUTS.sha256` was already reported to fail against the checked-out source tree for three of its four listed inputs. Its third expected digest is not a 64-hex-character SHA-256 digest. The package checker performs these pin checks before its coefficient assertion, so a clean replay is blocked before reaching the regression mismatch.

Do not silently repair the manifest or overwrite the result receipt. First recover the intended source revisions, regenerate the canonical manifest, and obtain independent review of the source chain.

## Disposition

- Reject the recorded value 1,094,108,220 for the displayed formula.
- The corrected scalar ceiling 1,094,108,326 is an audit result, not an accepted endpoint improvement.
- Do not propagate either value into Q5 continuation/Picone receipts until source provenance and the complete downstream replay pass.
- No continuation time, singularity, or blow-up theorem is established.

The companion checker recomputes the rational expression and adjacent integer-cube inequalities without reading or trusting the package's own manifest or result file.
