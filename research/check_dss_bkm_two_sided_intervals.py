"""Exact two-sided BKM interval aggregation; scalar arithmetic only."""
import json
import sys
from fractions import Fraction


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("expected an exact rational string or integer")
    return Fraction(value)


def graph(data):
    if not isinstance(data, dict) or set(data) != {"lower", "upper"}:
        raise ValueError("expected lower and upper receipt arrays")
    rows = []
    for kind in ("lower", "upper"):
        if not isinstance(data[kind], list):
            raise ValueError("expected receipt array")
        for row in data[kind]:
            if not isinstance(row, dict) or set(row) != {"start", "end", "mass"}:
                raise ValueError("invalid receipt fields")
            a, b, w = (rational(row[k]) for k in ("start", "end", "mass"))
            if not (0 <= a < b and w >= 0):
                raise ValueError("invalid interval or mass")
            rows.append((kind, a, b, w))
    points = sorted({p for _, a, b, _ in rows for p in (a, b)})
    pos = {p: i for i, p in enumerate(points)}
    edges = [(j-1, j, Fraction(0)) for j in range(1, len(points))]
    for kind, a, b, w in rows:
        edges.append((pos[a], pos[b], w) if kind == "lower"
                     else (pos[b], pos[a], -w))
    return points, edges


def unpack(route):
    path = []
    while route is not None:
        i, route = route
        path.append(i)
    return path[::-1]


def verify(data, result):
    """Verify a path + feasible mass certificate or positive closed walk."""
    points, edges = graph(data)
    if not isinstance(result, dict):
        raise ValueError("invalid result")
    def exact(x):
        return x if type(x) is Fraction else rational(x)
    def walk(ids, start):
        if not isinstance(ids, list):
            raise ValueError("invalid path")
        v, total = start, Fraction(0)
        for i in ids:
            if type(i) is not int or not 0 <= i < len(edges):
                raise ValueError("invalid edge index")
            a, b, w = edges[i]
            if a != v:
                raise ValueError("disconnected walk")
            v, total = b, total + w
        return v, total

    if result.get("status") == "inconsistent":
        if set(result) != {"status", "cycle"}:
            raise ValueError("invalid contradiction certificate")
        cycle = result["cycle"]
        if (not isinstance(cycle, list) or not cycle or
                type(cycle[0]) is not int or not 0 <= cycle[0] < len(edges)):
            raise ValueError("invalid cycle")
        start = edges[cycle[0]][0]
        end, weight = walk(cycle, start)
        if end != start or weight <= 0:
            raise ValueError("not a positive closed walk")
        return True

    if result.get("status") != "feasible" or set(result) != {
        "status", "budget", "path", "cells"
    }:
        raise ValueError("invalid optimality certificate")
    budget = exact(result["budget"])
    if budget < 0 or not isinstance(result["cells"], list):
        raise ValueError("invalid mass")
    if not points:
        if budget != 0 or result["path"] != [] or result["cells"] != []:
            raise ValueError("nonzero empty certificate")
        return True
    end, weight = walk(result["path"], 0)
    if end != len(points)-1 or weight != budget:
        raise ValueError("invalid lower path")
    cells = []
    for cell in result["cells"]:
        if not isinstance(cell, (list, tuple)) or len(cell) != 3:
            raise ValueError("invalid cell")
        cells.append(tuple(exact(x) for x in cell))
    if [(a, b) for a, b, _ in cells] != list(zip(points, points[1:])):
        raise ValueError("invalid cell partition")
    prefix = [Fraction(0)]
    for _, _, w in cells:
        if w < 0:
            raise ValueError("negative mass")
        prefix.append(prefix[-1]+w)
    if prefix[-1] != budget or any(prefix[b] < prefix[a]+w for a, b, w in edges):
        raise ValueError("invalid feasible mass certificate")
    return True


def solve(data):
    points, edges = graph(data)
    n = len(points)
    if not n:
        return {"status": "feasible", "budget": Fraction(0), "path": [], "cells": []}
    # Synchronous longest-walk relaxation. After k passes, distances are
    # exact maxima over walks of at most k edges. Persistent linked routes
    # avoid copying a complete path on each strict improvement.
    dist, routes = [Fraction(0)] + [None]*(n-1), [None]*n
    for k in range(1, n+1):
        nxt, next_routes = dist[:], routes[:]
        changed = None
        for i, (a, b, w) in enumerate(edges):
            if dist[a] is None:
                continue
            value = dist[a] + w
            if nxt[b] is None or value > nxt[b]:
                nxt[b] = value
                next_routes[b] = (i, routes[a])
                changed = b
        if changed is None:
            break
        dist, routes = nxt, next_routes
        if k == n:
            # A strictly improved n-edge walk must contain a positive
            # repeated-vertex segment; deleting any nonpositive cycle
            # would contradict the previous (n-1)-edge maximum.
            path = unpack(routes[changed])
            seen = {0: 0}
            for j, i in enumerate(path, 1):
                v = edges[i][1]
                if v in seen:
                    result = {"status": "inconsistent", "cycle": path[seen[v]:j]}
                    verify(data, result)
                    return result
                seen[v] = j
            raise ArithmeticError("strict n-edge improvement without cycle")
    if any(v is None for v in dist):
        raise ArithmeticError("unreachable endpoint")
    result = {
        "status": "feasible", "budget": dist[-1],
        "path": unpack(routes[-1]),
        "cells": [(points[j-1], points[j], dist[j]-dist[j-1])
                  for j in range(1, n)],
    }
    verify(data, result)
    return result


def main():
    try:
        print(json.dumps(solve(json.load(sys.stdin)), default=str, indent=2))
    except (ValueError, TypeError, ZeroDivisionError, KeyError, ArithmeticError) as exc:
        print("REJECT: " + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
