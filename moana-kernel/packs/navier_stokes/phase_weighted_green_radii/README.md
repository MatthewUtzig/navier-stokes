# Phase-weighted Green radii reference pack

Exact Fraction verifier for the scalar consequences of supplied cellwise outward bounds in research/DSS_PHASE_WEIGHTED_GREEN_RADII_GATE_20261205.md (PR #562).
Each cell must cover a contiguous partition of one full period. With d=delta_lower>0 and W=J_upper/d^2, sum cell length times residual_norm_sq_upper, B_norm_sq_upper*W, and Q_norm_sq_upper*W^2. Check the squared rational E, beta, gamma ceilings against these sums and then the two radii inequalities. Equality is allowed only for the invariance inequality.
The input is untrusted. The pack does not recompute the monodromy, J, profile residual, pressure, actual nonlinear coefficient system, or evidence hashes. A satisfied gate is conditional arithmetic only. It never establishes PDE profile existence, blow-up, signed trust, or dispatch authorization. Synthetic examples are marked separately. All live worker policy and runtime execution flags remain disabled.
Run from this directory: python3 -B verify.py example.json and python3 -B -m unittest -v test_verify. Python is the reference; Zig and ARM64 backends remain disabled pending profiling, admission and equivalence proof.
