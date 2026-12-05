"""Exact finite aggregation of independently certified BKM witness receipts.

This checker validates only scalar arithmetic, not PDE provenance,
interval enclosures, or membership in one physical trajectory.
"""
import json
import sys
from fractions import Fraction


def rational(value):
    if type(value) not in (str, int):
        raise ValueError("rational input must be a string or integer")
    return Fraction(value)


def parse_receipt(record):
    if not isinstance(record, dict) or set(record) != {
        "start", "end", "low", "high", "norm_upper"
    }:
        raise ValueError("invalid receipt fields")
    a, b, lo, hi, norm = (rational(record[key]) for key in
                         ("start", "end", "low", "high", "norm_upper"))
    if not (0 <= a < b and lo <= hi and norm > 0):
        raise ValueError("invalid interval, enclosure, or norm")
    return a, b, max(Fraction(0), lo, -hi) / norm


def aggregate(records):
    """Return an exact optimal disjoint subfamily and feasible cell masses."""
    if not isinstance(records, list):
        raise ValueError("expected an array of receipts")
    windows = [parse_receipt(r) for r in records]
    if not windows:
        return {"budget": Fraction(0), "selected": [], "cells": []}
    points = sorted({v for a, b, _ in windows for v in (a, b)})
    position = {p: i for i, p in enumerate(points)}
    by_end = [[] for _ in points]
    for i, (a, b, w) in enumerate(windows):
        by_end[position[b]].append((position[a], i, w))
    prefix = [Fraction(0)] * len(points)
    predecessor = [None] * len(points)
    for j in range(1, len(points)):
        prefix[j] = prefix[j - 1]
        predecessor[j] = (j - 1, None)
        for k, i, w in by_end[j]:
            candidate = prefix[k] + w
            if candidate > prefix[j]:
                prefix[j] = candidate
                predecessor[j] = (k, i)
    selected = []
    j = len(points) - 1
    while j:
        j, i = predecessor[j]
        if i is not None:
            selected.append(i)
    selected.reverse()
    cells = [(points[j-1], points[j], prefix[j]-prefix[j-1])
             for j in range(1, len(points))]
    result = {"budget": prefix[-1], "selected": selected, "cells": cells}
    verify(records, result)
    return result


def verify(records, result):
    """Check both certificates; lower and upper bounds must coincide."""
    if not isinstance(records, list):
        raise ValueError("expected an array of receipts")
    if not isinstance(result, dict) or set(result) != {"budget", "selected", "cells"}:
        raise ValueError("invalid certificate fields")
    def exact(value):
        return value if type(value) is Fraction else rational(value)
    windows = [parse_receipt(r) for r in records]
    budget = exact(result["budget"])
    selected, raw_cells = result["selected"], result["cells"]
    if not isinstance(selected, list) or not isinstance(raw_cells, list):
        raise ValueError("invalid certificate arrays")
    cells = []
    for cell in raw_cells:
        if not isinstance(cell, (list, tuple)) or len(cell) != 3:
            raise ValueError("invalid certificate cell")
        cells.append(tuple(exact(value) for value in cell))
    if budget < 0 or any(type(i) is not int or not 0 <= i < len(windows)
                         for i in selected):
        raise ValueError("invalid disjoint-family certificate")
    last_end = None
    lower = Fraction(0)
    for i in selected:
        a, b, w = windows[i]
        if last_end is not None and a < last_end:
            raise ValueError("overlapping selected windows")
        last_end = b
        lower += w
    if lower != budget:
        raise ValueError("lower certificate mismatch")
    points = sorted({v for a, b, _ in windows for v in (a, b)})
    if [(a, b) for a, b, _ in cells] != list(zip(points, points[1:])):
        raise ValueError("invalid cell partition")
    cumulative = {}
    mass = Fraction(0)
    if points:
        cumulative[points[0]] = mass
    for a, b, w in cells:
        if w < 0:
            raise ValueError("negative cell mass")
        mass += w
        cumulative[b] = mass
    if mass != budget:
        raise ValueError("upper certificate mismatch")
    for a, b, w in windows:
        if cumulative[b] - cumulative[a] < w:
            raise ValueError("unsatisfied witness receipt")
    return True


def main():
    try:
        result = aggregate(json.load(sys.stdin))
        print(json.dumps(result, default=str, indent=2))
    except (ValueError, TypeError, ZeroDivisionError, KeyError) as exc:
        print("REJECT: " + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
