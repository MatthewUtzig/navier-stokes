"""Exact scalar dual certificates for weighted BKM witness envelopes.

The caller must independently verify the common trajectory, clock, signed
pairings and pointwise-in-time envelope bounds. This module cannot do so.
"""
import re
from fractions import Fraction

_RAT = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", re.ASCII)
_MAX_CELLS = 64
_MAX_ROWS = 64


def _q(value):
    if type(value) is int:
        if value.bit_length() > 400:
            raise ValueError("oversized integer")
        return Fraction(value)
    if type(value) is not str or len(value) > 128 or not _RAT.fullmatch(value):
        raise ValueError("expected bounded exact rational")
    return Fraction(value)


def _vec(values, size):
    if type(values) is not list or len(values) != size:
        raise ValueError("wrong vector size")
    out = tuple(_q(v) for v in values)
    if any(v < 0 for v in out):
        raise ValueError("negative weight, mass, or multiplier")
    return out


def _rows(rows, size):
    if type(rows) is not list or len(rows) > _MAX_ROWS:
        raise ValueError("invalid receipt array")
    out = []
    for row in rows:
        if type(row) is not dict or set(row) != {"weights", "mass"}:
            raise ValueError("invalid receipt fields")
        out.append((_vec(row["weights"], size), _vec([row["mass"]], 1)[0]))
    return out


def signed_witness(weights, pairing_lo, pairing_hi):
    """Make a lower row from a certified signed pairing enclosure."""
    if type(weights) is not list or not 1 <= len(weights) <= _MAX_CELLS:
        raise ValueError("invalid envelope")
    envelope = _vec(weights, len(weights))
    lo, hi = _q(pairing_lo), _q(pairing_hi)
    if lo > hi:
        raise ValueError("reversed pairing enclosure")
    return {"weights": [str(v) for v in envelope],
            "mass": str(max(Fraction(0), lo, -hi))}


def verify(endpoints, lower, upper, lower_multipliers, upper_multipliers,
           *, kind="lower", cell_masses=None):
    """Verify an exact dual lower bound, matching optimum, or contradiction.

    Returns a dictionary of mathematical scalar results, not PDE authentication.
    All public numeric inputs are exact strings or integers, never floats.
    Endpoints and row weights specify a common finite temporal partition.
    """
    if type(endpoints) is not list or not 2 <= len(endpoints) <= _MAX_CELLS + 1:
        raise ValueError("invalid partition size")
    t = tuple(_q(v) for v in endpoints)
    if t[0] < 0 or any(a >= b for a, b in zip(t, t[1:])):
        raise ValueError("endpoints must be nonnegative and strictly increasing")
    n = len(t) - 1
    lo, hi = _rows(lower, n), _rows(upper, n)
    if len(lo) + len(hi) > _MAX_ROWS:
        raise ValueError("too many receipts")
    lam = _vec(lower_multipliers, len(lo))
    mu = _vec(upper_multipliers, len(hi))
    if kind not in ("lower", "optimal", "inconsistent"):
        raise ValueError("unknown certificate kind")
    if (cell_masses is None) == (kind == "optimal"):
        raise ValueError("cell masses required only for optimality")

    load = tuple(
        sum((v * row[0][j] for v, row in zip(lam, lo)), Fraction(0))
        - sum((v * row[0][j] for v, row in zip(mu, hi)), Fraction(0))
        for j in range(n)
    )
    objective = (
        sum((v * row[1] for v, row in zip(lam, lo)), Fraction(0))
        - sum((v * row[1] for v, row in zip(mu, hi)), Fraction(0))
    )
    cap = 0 if kind == "inconsistent" else 1
    if any(v > cap for v in load):
        raise ValueError("dual cell capacity exceeded")
    if kind == "inconsistent":
        if objective <= 0:
            raise ValueError("contradiction requires strictly positive objective")
        return {"kind": kind, "margin": str(objective)}
    if kind == "optimal":
        x = _vec(cell_masses, n)
        dot = lambda a: sum((v * z for v, z in zip(a, x)), Fraction(0))
        if any(dot(a) < b for a, b in lo) or any(dot(a) > b for a, b in hi):
            raise ValueError("infeasible primal masses")
        if sum(x) != objective:
            raise ValueError("nonzero primal-dual gap")
    return {"kind": kind, "bound": str(max(Fraction(0), objective))}
