# Far-field Riesz-pressure trace: dilation-direction correction

**Date:** 2026-12-05
**Status:** proof-chain correction; exact geometric-series regression.
**Scope:** repairs the direction of the discrete-scale Cauchy sequence in `RESONANT_R3_RIESZ_PRESSURE_TRACE_EXISTENCE.md`. It does not establish the underlying Riesz-kernel increment estimate or construct a DSS profile.

## 1. Input estimate

Assume that for all sufficiently large (r), uniformly in \\(\\theta\\in\\mathbb S^2\\),
[
|F(\\lambda r,\\theta)-F(r,\\theta)|\\le C/r,
qquad 0<\\lambda<1.
	ag{1}
]
Here (F(r,\\theta)=r^2Q_0(r\\theta)). The direction of the scale sequence matters: the far-field trace is a limit as (r\\to\\infty), not as (r\\to0).

## 2. Correct sequence

Fix a sufficiently large \\(\\rho>0\\) and set
[
r_n=\\lambda^{-n}\\rho, \\qquad n\\ge0.
]
Then (r_n\\to\\infty), and applying (1) at (r=r_n) gives
[
|F(r_{n-1},\\theta)-F(r_n,\\theta)|
\\le \\frac{C}{r_n}
=\\frac{C\\lambda^n}{\\rho}.
]
Consequently, for (N>M\\ge0),
[
|F(r_N,\\theta)-F(r_M,\\theta)|
\\le \\frac{C}{\\rho}
\\sum_{n=M+1}^{N}\\lambda^n
\\le \\frac{C\\lambda^{M+1}}{\\rho(1-\\lambda)}.
	ag{2}
]
Thus (F(\\lambda^{-n}\\rho,\\theta)) is uniformly Cauchy in \\(\\theta\\), and has a limit
[
\\Pi(\\log\\rho-s/2,\\theta)
=\\lim_{n\\to\\infty}F(\\lambda^{-n}\\rho,\\theta).
	ag{3}
]
Taking (M=0) in (2) and passing (N\\to\\infty) yields
[
|F(\\rho,\\theta)-\\Pi(\\log\\rho-s/2,\\theta)|
\\le \\frac{C\\lambda}{\\rho(1-\\lambda)}.
	ag{4}
]
This gives the desired (O(r^{-1})) error for (F), hence an (O(r^{-3})) error for (Q_0=r^{-2}F).

## 3. Phase periodicity

Since
[
\\lambda^{-n}(\\lambda\\rho)
=\\lambda^{-(n-1)}\\rho,
]
the limit obtained from \\(\\lambda\\rho\\) is the same as the limit from \\(\\rho\\), after dropping the first term. As \\(\\log(\\lambda\\rho)=\\log\\rho+\\log\\lambda\\), the trace is periodic in log-radius with period \\(L=-\\log\\lambda\\), subject to the stated DSS/rotational covariance convention. If the velocity profile has a shorter twisted period, the corresponding angular action must still be checked separately; scalar radial periodicity alone does not prove the twisted angular identity.

## 4. Why the shrinking sequence is invalid

The sequence \\(\\lambda^n\\rho\\) tends to zero. The bound (1) then gives increments bounded by
[
\\frac{C}{\\lambda^n\\rho},
]
whose partial sums grow geometrically rather than converge:
[
\\sum_{n=0}^{N}\\frac{1}{\\lambda^n\\rho}
=\\frac{1-\\lambda^{-(N+1)}}{\\rho(1-\\lambda^{-1})}
\\longrightarrow\\infty.
]
The expression \\(1/[\\rho(1-\\lambda^{-1})]\\) is not the value of this infinite series; its denominator is negative and the geometric ratio is \\(\\lambda^{-1}>1\\).

## 5. Exact regression

Run:
```sh
python3 research/check_riesz_trace_dilation_direction.py
```

The regression uses rational arithmetic to check the convergent far-field tail, the finite-(N) error bound, and divergence of the incorrectly oriented geometric partial sums. It validates only the discrete-scale summation, not estimate (1), the Riesz kernel estimates, or profile existence.

## 6. Required follow-up

1. Replace the sequence and series in the original pressure-trace proof with (2)–(4), after verifying the precise definition of \\(\\lambda\\) and the period convention.
2. Check that the increment estimate is uniform in angle and valid for every sufficiently large radius.
3. Check the rotational covariance separately to derive the twisted (P/2) identity.
4. Re-run the existing pressure-trace regression and review its assertions; an exponent-only test must not silently encode the wrong scale direction.

**Classification:** a corrected conditional convergence argument, not a new Navier–Stokes solution or a blow-up theorem.


## Resolution (2026-12-05)

The dilation convention in the primary trace construction is \(\lambda=e^L>1\). The correct sequence is therefore \(r_n=\lambda^n\rho\), not \(\lambda^{-n}\rho\). The outward geometric tail is exactly \(\lambda/((\lambda-1)r_n)\). The corrected proof and exact-rational regression are in **RESONANT_R3_RIESZ_PRESSURE_TRACE_OUTWARD_LIMIT_CORRECTION.md**, **check_resonant_r3_riesz_pressure_trace_outward_limit.py**, and **test_resonant_r3_riesz_pressure_trace_outward_limit.py**. The earlier audit's follow-up is resolved subject to the original uniform Riesz increment estimate.
