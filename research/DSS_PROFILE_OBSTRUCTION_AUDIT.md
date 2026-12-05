# DSS profile obstruction audit tool

**Status:** implemented with exact-rational self-tests; no real certificate has been evaluated.  
**Program:** `research/dss_profile_obstruction_audit.py`

## Purpose

The tool consumes certified rational intervals for a candidate discretely
self-similar profile and checks necessary conditions derived in:

- `EXPLICIT_SOBOLEV_STRAIN_PROFILE_THRESHOLD.md`
- `PEAK_STRAIN_CAP_AMPLITUDE_TRADEOFF.md`

It is a rejection/consistency tool. It cannot prove that a profile exists or
that a Navier–Stokes solution blows up.

## Input format

Provide a JSON object with these fields:

```json
{
  "provenance": "certificate identifier, hash, and source location",
  "all_bounds_certified": false,
  "cap_scope": "global",
  "nu": {"lo": "1", "hi": "1"},
  "X_peak": {"lo": "100", "hi": "101"},
  "Y_peak": {"lo": "1", "hi": "2"},
  "lambda_max_global_cap": {"lo": "10", "hi": "11"}
}
```

The numbers above are synthetic examples only, not data from a Navier–Stokes
profile. Replace them with rational enclosures from the actual certificate.
Use strings for endpoints so decimal values are parsed as exact rationals.
The global cap must bound \(\lambda_{\max}(S)\) over all profile times and
space. A time-local or sampled maximum is not a global cap.

Set `all_bounds_certified` to true only when every supplied endpoint is
rigorously justified. If false, the tool returns
`INCONCLUSIVE_UNCERTIFIED_INPUT` and does not reject the candidate.

## Checks

1. **Amplitude floor:** \(X_*\geq3\sqrt6\pi\nu^{3/4}\).
2. **Peak strain floor:** \(M_{cap}\geq3/8+(3/2)\nu(Y_*/X_*)^2\).
3. **Cap-amplitude tradeoff:** the piecewise lower bound in
   `PEAK_STRAIN_CAP_AMPLITUDE_TRADEOFF.md`.
4. **Concentration diagnostics:** lower bounds on the strain-energy fraction
   above \(\lambda_{\max}=3/8\) and in the region \(\det S<0\).

All irrational constants are enclosed by dyadic rational intervals. The
program uses \(333/106<\pi<355/113\) and integer nth-root calculations;
it does not use floating-point arithmetic for the decisions.

## Run

```bash
python3 -B research/dss_profile_obstruction_audit.py --self-test
python3 -B research/dss_profile_obstruction_audit.py candidate.json
```

## Interpretation

- `REJECT`: certified input intervals contradict at least one necessary
  condition.
- `PASS` for an individual test: the interval enclosure satisfies that
  necessary inequality.
- `INCONCLUSIVE`: intervals overlap the threshold or the cap scope is not
  global.
- `NOT_REJECTED_BY_NECESSARY_TESTS`: no implemented obstruction rejects the
  supplied intervals. This is not a profile-existence or blow-up proof.

The tool intentionally refuses to treat an uncertified numerical sample as
a rigorous rejection or verification.
