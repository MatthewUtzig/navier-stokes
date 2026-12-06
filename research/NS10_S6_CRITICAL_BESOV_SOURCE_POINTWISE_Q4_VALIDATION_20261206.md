# Validation

Run: `python3 -B research/check_ns10_s6_critical_besov_source.py`

The exact-rational checker verifies the five-dimensional Bernstein exponent, the frequency powers in the two heat estimates, the parabolic scaling of both Besov source norms, the target L5/3 quotient scaling, and invariance of the underlying energy-class norms.

This validates exponent bookkeeping only. The Littlewood–Paley heat estimate is proved in the accompanying note; the checker does not verify the full drift-coupled PDE, any same-trajectory Besov bound, or a blow-up result.