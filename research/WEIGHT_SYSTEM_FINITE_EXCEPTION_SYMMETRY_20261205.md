# Exact finite-exception weight system and global flip closure

Classification: reference certificate for a normalized rational subset
of IsWeightValues and IsFlipClosedValues, not the upstream data.
Source predicates: lean/CellLayerChallenge.lean, upstream revision
ad53419de079eb8f95f60313473374624a348546, lines 1179-1215,
2380-2419, 2420-2533; flipLabel at line 1717.

## Finite reduction of a universal Fourier-label condition

Let C be a nonempty finite list of normalized strain/vorticity pairs.
Encode classOf: Z^2 -> C by a default class d and a finite table of
exceptions S, with no duplicate labels. Define n(i,j)=(-i,-j) and
f(i,j)=(i,-j), both involutions. Let V(c) denote the exact pair of
ChartScalar structures, and M swap their upper/lower halves.

The following finite tests are equivalent to the two universal relations
V(classOf(n(l)))=V(classOf(l)) and
V(classOf(f(l)))=M(V(classOf(l))) in this normalized embedding:

1. V(d)=M(V(d));
2. check negation on S union n(S);
3. check flip on S union f(S).

For any l outside S union g(S), where g=n or f, both l and g(l)
are outside S (use g^2=id), so both classes are d. The negation
relation holds trivially; the flip relation holds by test 1.
Conversely, the universal flip relation implies test 1 by choosing
any l outside the finite union. The other tests are instances of the
universal relations. Thus no arbitrary finite Fourier truncation is
substituted for the actual universal quantifier. Compare scalar values
rather than class indices, since distinct classes may carry equal weights.

For a mode set, encode membership as a default Boolean XOR membership
in a finite exception set E. This includes finite and cofinite sets.
The flip image has the same default and exception set f(E), by
bijectivity. Therefore exact equality of defaults and transformed
exception sets is equivalent to equality of the mode sets on all Z^2.

## Remaining structural checks

The existing exact scalar verifiers (including mixed box SOS / Bernstein)
are applied to every strain, vorticity, eps and mu field. All class
core fields must use the same positive central radius. Chart parameters
satisfy L0>0, rc>0, 0<eps<1/8 and m>0; the two global constants lie
strictly between zero and one. Every required step table is present,
has a strict rational [0,1]^2 tensor mesh, complete upper/lower cell
arrays, strictly positive rational values, and integer decay. Mu eta
must be positive. Every eps/mu mirror list is a permutation of its
index set; comparison checks all step fields, scalar halves, modes,
and eta. The permutation need not be involutive when values coincide,
as the Lean condition only asks for a permutation and mirror equality.

Normalized structural equality uses exact mesh and polynomial
coefficient maps, dropping zero coefficients, and exact rational
step values and decay. Since Lean Spline.piece and StepDatum tables
are total functions on Nat^2, our embedding explicitly extends
all omitted out-of-mesh entries by zero. Without that convention,
equality on valid cells alone would not prove structural equality.
The reference accepts only real-rational coefficients, finite-exception
class maps, and finite/cofinite mode sets. These are restrictions of
this representation, not claims about the actual unpublished data.

## Input and execution

Schema navier_stokes.weight_system.v1; fields:
- chart_params: L0, rc, eps (canonical rational strings), m (positive int).
- central_radius, c, c_mu: canonical rational strings.
- classes: list of {strain, vorticity}; each scalar is the existing
  normalized weight JSON or the box-SOS wrapper.
- class_of: {default: class index, exceptions: [[[i,j],class index],...]}.
- eps: list of objects with modes, weight, share1, share2, len,
  t0, t1, t2, t3, scale.
- mu: list of objects with modes, weight, share, t4, eta.
- modes: {default: bool, exceptions: [[i,j],...]}.
- each step: {t_breaks,x_breaks,upper,lower,decay}; mesh breakpoints and
  matrix entries are rational strings, matrices indexed by t then x,
  decay integer. The same mesh applies to both halves.
- eps_mirror, mu_mirror: zero-based permutation arrays.

    python3 -B research/weight_system_symmetry_audit.py system.json
    python3 -B -m unittest discover -s research -p test_weight_system_symmetry_audit.py -v

The bounded implementation inherits the prior 1 MiB and per-scalar
limits, at most eight classes/eps/mu pieces each, 1024 exceptions per map,
4096 step values, bounded integer labels and aggregate positivity budgets.

A pass is a certificate for the normalized structures under the explicit
embedding only. It does not check actual certificate serialization,
arbitrary mode-set descriptions, IsWeightInstance (parameter-dependent
pieces, speeds, frames and coercivity correspondence), subsequent
Appendix B inequalities, or a nonzero Navier-Stokes profile. Reports keep
upstream_mapping_verified, weight_instance_verified and
full_certificate_verified false. No blow-up conclusion follows.
