# Alpöge–Buckmaster unforced claim: formal dependency and certificate audit

Date: 2026-12-06 UTC

Classification: source-level correspondence audit. No independent proof
verification, numerical certificate replay, or blow-up theorem is claimed.

## 1. Exact formal conclusion

In `lean/Challenge.lean`, `BreakdownOnSpace` states that for every
`nu > 0`, there exists a smooth, compactly supported, divergence-free
initial velocity for which no global smooth solution with uniformly bounded
kinetic energy exists. The smooth solution predicate requires smooth velocity
and pressure on `[0,infinity) x R^3`, the initial condition, the momentum
equation for positive time, and incompressibility.

This is strong enough to contradict global smooth finite-energy regularity
once the profile/certificate hypotheses are instantiated: a smooth
finite-energy Navier–Stokes solution obeys the energy inequality and hence
has bounded kinetic energy. The formal statement does not itself record the
paper's detailed `(T-t)^(-1/4)` homogeneous-H1 rate or similarity-variable
convergence.

## 2. Weak-profile route

`WeakPeriodicSimilarityProfileExists` requires measurable fields
`W,G,H`, a period `P>0`, and a fixed isometry `R`, with:
- discrete periodicity up to `R`;
- `G` as weak spatial gradient of `W`;
- `H` as weak spatial derivative of `G` for almost every time;
- weak divergence-free condition;
- uniform-in-time `L^6` bound on `W`;
- uniform-in-time `L^2` bound on `G`;
- finite space-time `L^2` norm of `H` over one period;
- the weak similarity equation against compactly supported divergence-free
  space-time test fields;
- nontriviality of `W` (not zero almost everywhere).

`Solution.lean` proves `breakdown_on_space_of_weak` by calling
`Breakdown.Weak.breakdownOnSpace_of_weak`. The weak-profile-to-breakdown
argument is therefore formalized conditionally on the existence of this
profile.

## 3. Certificate dependency

`lean/CertificateChallenge.lean` defines `CertificateData k` and
`IsCertificate d`. The data include a finite parameter box, a periodic
profile and pressure family, actuator and pin fields, multiplier and target
maps, slope/inverse matrices, defect bounds, weighted coercivity constants,
decay and period bounds, and a list of analytic inequalities. The decisive
conditions include:
- profile smoothness, periodicity, divergence-free structure, and decay;
- actuator and pin integrability;
- a coercivity estimate for all admissible perturbations;
- frozen-form and defect bounds;
- three quantitative smallness inequalities;
- slope inverse and parameter-box inclusion;
- a nontriviality lower bound on the profile gradient.

The key implication is conditional:
`CertificateHypothesis -> WeakPeriodicSimilarityProfileExists`.
`Solution.lean` exposes this as `certificate_orbit`, then
`certificate_breakdown_on_space`. The public Lean package therefore
formalizes the certificate-to-profile and profile-to-breakdown logic, but a
concrete `CertificateHypothesis` witness is still required.

The `sorry` in `CertificateChallenge.lean` is the challenge/specification
placeholder; the solution module supplies the corresponding conditional
proof. It must not be misreported as an unfilled `sorry` in the solution.

## 4. Missing numerical evidence

The 20-Nov-2026 paper publishes the expected certificate SHA-256:

`3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5`.

The public repository inspected at
`https://github.com/tristanbuckmaster/navier-stokes` has no release assets
and no certificate data file matching the published digest. The 128-bit
Arb/FLINT verifier source, exact inputs, environment lock, and replay logs are
also absent from the repository snapshot inspected. The README says the
patched Lean package had not been rebuilt when assembled.

Absence from this repository snapshot is not proof that the authors have not
released the artifact elsewhere. The hash must be checked before any data are
parsed or used.

## 5. Verification gates

1. Obtain the certificate artifact and confirm its SHA-256 exactly.
2. Obtain the Arb/FLINT verifier, exact inputs, version pins, rounding mode,
   and logs; independently replay every interval inequality and enclosure.
3. Rebuild the pinned Lean 4.33.1 package from a clean checkout after the
   20-Nov patch, preserving the complete build log and comparator/axiom output.
4. Map the paper's Theorems 1.1 and 7.1, Proposition 7.11, and Appendix B to
   exact Lean declarations, including function spaces, domains, quantifiers,
   decay, symmetry, uniqueness class, and the weak-to-smooth bridge.
5. Only after these gates pass should the certificate be treated as an
   instantiated unforced blow-up construction.

The comparator file permits only `propext`, `Quot.sound`, and
`Classical.choice` for its selected theorem declarations. Passing that
comparator does not validate the external numerical certificate or establish
paper/code correspondence outside the compared declarations.

## 6. Reproducible hash gate

Run:
```bash
python3 -B research/verify_alpoge_certificate_sha256.py /path/to/certificate.bin
```
Exit status 0 means exact hash match; 1 means missing/unreadable; 2 means
mismatch. Do not decompress, parse, or run an unverified artifact before this
check.

## 7. Research priority

The next decisive task is not another speculative profile ansatz. It is to
obtain and independently replay the certificate, then audit the theorem
correspondence and pinned Lean build. The local axisymmetric swirl and
critical-Lorentz work remains complementary; it does not replace this
unforced certificate verification.
