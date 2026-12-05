# Exact actuator-harmonic avoidance without Fourier-box enumeration

Classification: exact combinatorial reference certificate, conditional on
the actual piece-mode mapping; not a verification of the full actuator
instance or blow-up.

Source predicates: lean/CellLayerChallenge.lean at upstream revision
ad53419de079eb8f95f60313473374624a348546, lines 1709-1719 and
IsActuatorInstance (near 2560); lean/CoerciveChallenge.lean line 746
(PieceWeights.inPiece).

## The lattice and its exact inverse

Write m>0 for the azimuthal order, J>=0 for the cutoff. The formal
actuator labels (i,j) satisfy |j|<=J and |j-i|<=J; their harmonics are
(k,ell)=(2j-i,mi). Set p=j, q=j-i. Then the allowed labels are in
bijection with the integer square [-J,J]^2 and the harmonic map is

    (p,q) -> (p+q, m(p-q)).

Its exact inverse exists iff m divides ell, k+ell/m is even, and
p=(k+ell/m)/2, q=(k-ell/m)/2 both lie in [-J,J].
Equivalently parity, divisibility and |k|+|ell/m|<=2J hold, using
max(|k+i|,|k-i|)=|k|+|i|. Since m>0, the map is injective.
The harmonic set H has exactly N=(2J+1)^2 elements and is closed
under simultaneous negation and the azimuthal flip (p,q interchange).

The actual Lean inPiece predicate is xi in T OR -xi in T, not
just xi in T. Since H=-H,

    H intersect (T union -T) = empty  iff  H intersect T = empty.

This equivalence uses the full symmetric cutoff, not a chosen
truncated list of witnesses.

## Exact finite/cofinite decision and counterexample

Use the normalized default-plus-finite-exceptions mode representation
from PR #511. For a finite mode set T=E (default false), avoidance
holds iff no exception belongs to H. For a cofinite mode set
T=Z^2\E (default true), avoidance holds iff |E intersect H|=N.
Compute the intersection by the inverse test above, without generating H.
If a cofinite set fails, there is an unexcluded pair among the first
|E intersect H|+1 lexicographic pairs of the square: otherwise those
distinct pairs would exceed the number of exclusions. The verifier
constructs this exact forbidden harmonic by divmod, with no quadratic
search and no floating-point arithmetic. Complexity is O(|E|) integer
operations per piece, aside from input validation. This remains feasible
for enormous J and includes the origin when J=0.

## Scope of the executable reference

The input schema navier_stokes.actuator_lattice_avoidance.v1 contains:
- weight_system: the complete normalized PR #511 object.
- azimuth_order: positive integer m corresponding to D.azimuthOrder,
  distinct from the separately encoded chart parameter unless the
  external mapping proves equality.
- jmax: nonnegative integer J.
- actuator_modes: arrays of distinct original (i,j) integer labels
  for each actuator, with all exact cutoff bounds checked.

The checker replays the complete weight-system reference check and then
verifies both eps and mu mode avoidance for every supplied piece.
It uses bounded input limits (32 actuators, 4096 actuator labels,
the existing weight-system limits); the harmonic cardinality is not
used as an iteration budget. A forbidden harmonic rejects with a witness.

    python3 -B research/actuator_lattice_avoidance_audit.py normalized.json
    python3 -B -m unittest discover -s research -p test_actuator_lattice_avoidance_audit.py -v

The result establishes the mode-bound and avoidance predicates for this
normalized representation. Transfer to IsActuatorInstance requires
the actual D.azimuthOrder and actuator-index correspondence and
IsWeightInstance.pieces_eq for every q in the certificate parameter
domain. We have not checked those external identities, actuator
measurability/gradient/support, actual certificate data or the
nonzero solution. No claim of global certificate or blow-up follows.
