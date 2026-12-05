#!/usr/bin/env python3
"""Exact O(3) character averages for finite groups of rational matrices.

All matrix, group, and character calculations use Fraction. No floating-point
angles or numerical eigensolvers are used.
"""
from fractions import Fraction
from itertools import permutations, product


ZERO = Fraction(0)
ONE = Fraction(1)
IDENTITY = (
    (ONE, ZERO, ZERO),
    (ZERO, ONE, ZERO),
    (ZERO, ZERO, ONE),
)


def _matrix(raw):
    if not isinstance(raw, (list, tuple)) or len(raw) != 3:
        raise ValueError("matrix must have three rows")
    rows = []
    for row in raw:
        if not isinstance(row, (list, tuple)) or len(row) != 3:
            raise ValueError("matrix rows must have three entries")
        values = []
        for value in row:
            if type(value) is int:
                values.append(Fraction(value))
            elif isinstance(value, Fraction):
                values.append(value)
            else:
                raise ValueError("matrix entries must be exact integers or Fractions")
        rows.append(tuple(values))
    return tuple(rows)


def _det(q):
    return (
        q[0][0] * (q[1][1] * q[2][2] - q[1][2] * q[2][1])
        - q[0][1] * (q[1][0] * q[2][2] - q[1][2] * q[2][0])
        + q[0][2] * (q[1][0] * q[2][1] - q[1][1] * q[2][0])
    )


def _transpose(q):
    return tuple(tuple(q[j][i] for j in range(3)) for i in range(3))


def _multiply(a, b):
    return tuple(
        tuple(sum((a[i][k] * b[k][j] for k in range(3)), ZERO)
              for j in range(3))
        for i in range(3)
    )


def _scale(q, scalar):
    scalar = Fraction(scalar)
    return tuple(tuple(scalar * value for value in row) for row in q)


def validate_group(matrices, max_order=256):
    """Validate an exact finite subgroup of O(3), including closure and inverses."""
    if type(max_order) is not int or max_order < 1:
        raise ValueError("max_order must be a positive integer")
    if not isinstance(matrices, (list, tuple)) or not matrices:
        raise ValueError("group must be a nonempty list or tuple")
    if len(matrices) > max_order:
        raise ValueError("group exceeds configured order limit")
    group = tuple(_matrix(q) for q in matrices)
    members = set(group)
    if len(members) != len(group):
        raise ValueError("group contains duplicate matrices")
    if IDENTITY not in members:
        raise ValueError("group does not contain the identity")
    for q in group:
        if _multiply(_transpose(q), q) != IDENTITY:
            raise ValueError("group contains a non-orthogonal matrix")
        if _det(q) not in (ONE, -ONE):
            raise ValueError("group matrix determinant is not +/-1")
        if _transpose(q) not in members:
            raise ValueError("group is missing a matrix inverse")
    for a in group:
        for b in group:
            if _multiply(a, b) not in members:
                raise ValueError("matrix set is not closed under multiplication")
    return tuple(sorted(group))


def _permutation_sign(p):
    inversions = sum(
        1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j]
    )
    return -1 if inversions % 2 else 1


def _signed_permutation_group(determinant=None, permutation_sign=None,
                              sign_product=None):
    matrices = []
    for p in permutations(range(3)):
        p_sign = _permutation_sign(p)
        for signs in product((-1, 1), repeat=3):
            s_product = signs[0] * signs[1] * signs[2]
            det = p_sign * s_product
            if determinant is not None and det != determinant:
                continue
            if permutation_sign is not None and p_sign != permutation_sign:
                continue
            if sign_product is not None and s_product != sign_product:
                continue
            q = tuple(
                tuple(Fraction(signs[i]) if j == p[i] else ZERO
                      for j in range(3))
                for i in range(3)
            )
            matrices.append(q)
    return tuple(sorted(matrices))


def _generated_group(generators, max_order=256):
    """Enumerate a finite generated group by exact right-multiplication closure."""
    gens = tuple(_matrix(g) for g in generators)
    if not gens:
        raise ValueError("at least one generator is required")
    for g in gens:
        if _multiply(_transpose(g), g) != IDENTITY or _det(g) not in (ONE, -ONE):
            raise ValueError("generator is not orthogonal")
    members = {IDENTITY}
    frontier = [IDENTITY]
    while frontier:
        current = frontier.pop()
        for generator in gens:
            candidate = _multiply(current, generator)
            if candidate not in members:
                members.add(candidate)
                if len(members) > max_order:
                    raise ValueError("generated group exceeds configured order limit")
                frontier.append(candidate)
    return validate_group(tuple(members), max_order=max_order)


def _rotation_character(trace, ell):
    """chi_l(theta) from trace(R)=1+2*cos(theta), via exact Chebyshev recurrence."""
    cosine = (trace - ONE) / 2
    previous, current = ONE, cosine
    total = ONE
    if ell >= 1:
        total += 2 * current
    for _ in range(2, ell + 1):
        following = 2 * cosine * current - previous
        total += 2 * following
        previous, current = current, following
    return total


def _orthogonal_character(q, ell):
    determinant = _det(q)
    if determinant == ONE:
        proper = q
        parity = 1
    else:
        # In dimension three, -Q is a proper rotation when det(Q)=-1.
        # A degree-ell homogeneous harmonic changes by (-1)^ell under inversion.
        proper = _scale(q, -1)
        parity = -1 if ell % 2 else 1
    trace = proper[0][0] + proper[1][1] + proper[2][2]
    return parity * _rotation_character(trace, ell)


def _invariant_dimension_validated(group, ell):
    if type(ell) is not int or ell < 0:
        raise ValueError("ell must be a nonnegative integer")
    total = sum((_orthogonal_character(q, ell) for q in group), ZERO)
    average = total / len(group)
    if average.denominator != 1 or average < 0:
        raise AssertionError("Reynolds character average is not a nonnegative integer")
    return average.numerator


def invariant_dimensions(matrices, max_degree=32, max_order=256):
    """Return dim(H_l^G), l=0..max_degree, after exact group validation."""
    if type(max_degree) is not int or max_degree < 0:
        raise ValueError("max_degree must be a nonnegative integer")
    group = validate_group(matrices, max_order=max_order)
    return tuple(
        _invariant_dimension_validated(group, ell)
        for ell in range(max_degree + 1)
    )


def first_invariant_degree(matrices, max_degree=32, max_order=256):
    dimensions = invariant_dimensions(
        matrices, max_degree=max_degree, max_order=max_order
    )
    for ell in range(1, len(dimensions)):
        if dimensions[ell] > 0:
            return ell
    raise AssertionError(f"no invariant harmonic found by degree {max_degree}")


def _negative_group(group):
    return tuple(sorted(set(group) | {_scale(q, -1) for q in group}))


def _c2_group():
    half_turn = (
        (Fraction(-1), ZERO, ZERO),
        (ZERO, Fraction(-1), ZERO),
        (ZERO, ZERO, ONE),
    )
    return (IDENTITY, half_turn)


def _d4_group():
    quarter_turn = (
        (ZERO, Fraction(-1), ZERO),
        (ONE, ZERO, ZERO),
        (ZERO, ZERO, ONE),
    )
    horizontal_half_turn = (
        (ONE, ZERO, ZERO),
        (ZERO, Fraction(-1), ZERO),
        (ZERO, ZERO, Fraction(-1)),
    )
    return _generated_group((quarter_turn, horizontal_half_turn))


def _rejects(matrices):
    try:
        validate_group(matrices)
    except ValueError:
        return True
    return False


def run():
    c2 = validate_group(_c2_group())
    c2h = validate_group(_negative_group(c2))
    d4 = _d4_group()
    tetrahedral = validate_group(
        _signed_permutation_group(permutation_sign=1, sign_product=1)
    )
    octahedral = validate_group(_signed_permutation_group(determinant=1))
    tetrahedral_with_inversion = validate_group(_negative_group(tetrahedral))
    octahedral_full = validate_group(_signed_permutation_group())

    cases = (
        ("C2", c2, 2, 1),
        ("C2h", c2h, 4, 2),
        ("D4", d4, 8, 2),
        ("T", tetrahedral, 12, 3),
        ("O", octahedral, 24, 4),
        ("Th", tetrahedral_with_inversion, 24, 4),
        ("Oh", octahedral_full, 48, 4),
    )
    for name, group, expected_order, expected_first in cases:
        assert len(group) == expected_order
        dimensions = tuple(
            _invariant_dimension_validated(group, ell) for ell in range(33)
        )
        assert dimensions[0] == 1
        assert all(type(value) is int and value >= 0 for value in dimensions)
        assert all(dimensions[ell] == 0 for ell in range(1, expected_first))
        assert dimensions[expected_first] > 0
        assert first_invariant_degree(group, max_degree=32) == expected_first

    # Independent cross-check: matrix averages agree with the class formulas.
    from check_finite_rotation_group_spectral_gaps import (
        polyhedral_invariant_dimension,
    )
    for ell in range(33):
        assert _invariant_dimension_validated(tetrahedral, ell) == (
            polyhedral_invariant_dimension("tetrahedral", ell)
        )
        assert _invariant_dimension_validated(octahedral, ell) == (
            polyhedral_invariant_dimension("octahedral", ell)
        )

    nonorthogonal = (
        (ONE, ONE, ZERO),
        (ZERO, ONE, ZERO),
        (ZERO, ZERO, ONE),
    )
    quarter_turn = (
        (ZERO, Fraction(-1), ZERO),
        (ONE, ZERO, ZERO),
        (ZERO, ZERO, ONE),
    )
    assert _rejects((nonorthogonal,))
    assert _rejects((quarter_turn,))
    assert _rejects((IDENTITY, IDENTITY))
    assert _rejects(((ONE, ZERO, ZERO),))
    float_identity = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
    assert _rejects((float_identity,))
    try:
        invariant_dimensions(c2, max_order=1)
    except ValueError:
        pass
    else:
        raise AssertionError("group-order resource cap was not enforced")
    assert invariant_dimensions(c2, max_order=2)[1] == 1

    print("PASS: exact finite O(3) group validation and harmonic Reynolds averages")
    for name, group, order, first in cases:
        print(f"{name}: |G|={order}, L={first}, d_L={_invariant_dimension_validated(group, first)}")


if __name__ == "__main__":
    run()
