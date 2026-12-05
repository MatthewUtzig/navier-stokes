# Exact normalized weight-bundle and finite-quotient symmetry verification

**Depends on:** #484, #488, #499; formal definitions in
lean/CellLayerChallenge.lean, upstream ad53419de079eb8f95f60313473374624a348546.
**Scope:** a constructive real-rational finite-quotient subset of
IsWeightValues and IsFlipClosedValues; not upstream serialization.

## 1. Complete normalized bundle

The chart parameters satisfy L0>0, rc>0, 0<eps<1/8 and m>0; c and c_mu
lie in (0,1). The finite class array is nonempty. Each class contains both
strain and vorticity weights, checked by the individual exact scalar
verifier (Bernstein or exact box SOS). Every core uses the same positive
central radius. Epsilon and mu entries have precisely the auxiliary
weights and all eight/two positive step fields named in the Lean
EpsGiven/MuGiven definitions; mu eta is strictly positive.

A step datum has one valid tensor mesh, complete upper and lower arrays,
a signed integer decay and strictly positive rational values in every
cell. No supplied Boolean can substitute for IsPositiveStep.
Epsilon/mu arrays define the normalized Fin nE/nM types by their lengths.
Zero-length arrays are allowed as the formal types may be empty; actual
certificate counts are not known and are not claimed by this schema.

## 2. Finite quotient for the infinite class conditions

Choose integers p,q>0 and an arbitrary complete table
T : Z/p x Z/q -> {0,...,nC-1}. Define for ALL integer labels

    classOf(a,b) = T[a mod p,b mod q].

This is a restricted but explicitly total class map. Let F_c be the pair
of normalized strain and vorticity ChartScalar values in class c.
The exact Lean conditions class_neg and strain_flip/vorticity_flip are
equivalent for this class map to the following finite checks:

    F_{T[-i mod p,-j mod q]} = F_{T[i,j]},
    F_{T[i,-j mod q]} = mirror(F_{T[i,j]})

for every residue (i,j). Proof: reduction modulo positive p,q commutes
with negation; flipLabel(a,b)=(a,-b). Necessity follows by choosing
representatives i,j; sufficiency follows by reducing arbitrary integers.
Importantly compare chart VALUES, not class IDs, since distinct classes
can contain equal weights. Chart mirror swaps upper/lower while preserving
decay. The verifier compares exact canonical coefficient maps with zero
terms removed, all mesh breaks, and every in-range cell; for the normalized
construction define all out-of-range Spline.piece indices to be the zero
polynomial, so equality of the finite representation implies equality of
the total indexed piece functions by extensionality.

This construction does NOT assert the real certificate uses a periodic
class map or finite mode sets. A nonperiodic class map needs a separate
proof covering all integer labels.

## 3. Auxiliary flip closure

Every finite EpsGiven/MuGiven mode set is a complete duplicate-free list
of integer pairs, interpreted as a mathematical finite set. Its mirror
maps (a,b) to (a,-b). A checked permutation of the finite epsilon or mu
index set must carry each entire entry to its mirror:
- exact flipped mode set;
- swapped upper/lower ChartScalar;
- each required step datum with halves swapped, same mesh and decay;
- unchanged mu eta.

The step functions also have canonical zero extension outside valid cell
indices. The verifier does not require the supplied permutations to be
involutions: Lean requires bijections, and a mirror twice returns the same
data, which need not imply the same index for duplicate entries.

## 4. Run and scope

    python3 -B research/weight_bundle_symmetry_audit.py bundle.json
    python3 -B -m unittest discover -s research -p test_weight_bundle_symmetry_audit.py -v

Input: schema=navier_stokes.weight_bundle_finite_quotient.v1, chart
{L0,rc,eps,m}, central_radius, c, c_mu, classes [{strain,vorticity}],
class_table, eps, mu, eps_mirror, mu_mirror. Scalar fields are normalized
#488 or #499 inputs. Each epsilon entry contains modes, weight and
share1/share2/len/t0/t1/t2/t3/scale; mu contains modes, weight, share,
t4, eta. Step fields use {t_breaks,x_breaks,upper,lower,decay}.
All real numbers are canonical rational strings and indices/decays are
JSON integers. See tests for full concrete normalized fixtures.

The schema has finite input/cell/period/count budgets (1 MiB JSON,
32 entries per collection, periods <=64, 256 cells per step, 1024 modes
per entry and bounded mode integers), plus all underlying scalar-verifier
budgets. Exceeding a budget is not a mathematical counterexample.
The normalized checks supply a constructive finite specialization of
the named structural predicates. They do not prove the full
IsWeightInstance (pieces_eq, frame/speed flips, parameter relations),
external data provenance, interval coercivity or an actual blow-up.
No theorem in Lean has been instantiated by this checker; the exact
coefficient reasoning is an analytic/reference bridge.
