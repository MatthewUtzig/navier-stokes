# NS-10-S8 validation receipt

Date: 2026-12-06 UTC
Repository: MatthewUtzig/navier-stokes
Branch: research/NS-10-S8-vertical-mean-generation-20261206
Base: 26957c95017ba0d79a70aa4225ef50af275f5c95

## Exact-rational checker

Command: python3 -B research/check_ns10_s8_vertical_mean_generation.py

Result: PASS
- exact radial derivative and flux polynomial identities;
- exact mean derivative polynomial and nonzero axis value;
- exact Young/Gronwall coefficient conversion.

Command: python3 -O -B research/check_ns10_s8_vertical_mean_generation.py

Result: PASS with the same three checks.

Command: python3 -OO -B research/check_ns10_s8_vertical_mean_generation.py

Result: PASS with the same three checks.

The checker uses only Python's standard-library fractions.Fraction and explicit failure checks; it does not depend on assert statements, so optimized modes retain the checks.

## Repository hygiene

Command: git diff --check

Result: PASS.

## Evidence boundary

The radial coefficient algebra and receiver constants are exact-rational checked. The vertical-mean transport identity, compact-support integrations by parts, streamfunction divergence-free property, axis smoothness, and finite-energy claims are established analytically in NS10_S8_VERTICAL_MEAN_GENERATION_20261206.md.

No numerical PDE evolution, global regularity statement, or finite-time blow-up theorem is claimed. The missing trajectory-level estimate is the time-integrability of the radial flux norm C_*.
