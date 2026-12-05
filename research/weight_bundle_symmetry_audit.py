#!/usr/bin/env python3
"""Normalized finite-quotient reference for IsWeightValues/IsFlipClosedValues."""
from pathlib import Path
import json
import sys
from spline_polynomial_join_audit import (
    MAX_BYTES, MAX_CELLS, half, keys, mesh, rational, require, unique,
)
from spline_weight_predicates_audit import verify_weight
from spline_box_sos_audit import SCHEMA as SOS_SCHEMA, verify_sos_weight

SCHEMA="navier_stokes.weight_bundle_finite_quotient.v1"
EPS_STEPS=("share1","share2","len","t0","t1","t2","t3","scale")
MU_STEPS=("share","t4")
MAX_ENTRIES=32
MAX_PERIOD=64
MAX_MODES=1024


def positive(s,label):
    x=rational(s)
    require(x>0,f"{label} must be positive")
    return x


def chart_params(raw):
    keys(raw,"L0 rc eps m","chart parameters")
    positive(raw["L0"],"L0")
    positive(raw["rc"],"rc")
    require(positive(raw["eps"],"eps")<rational("1/8"),"eps must be <1/8")
    require(type(raw["m"]) is int and raw["m"]>0,"m must be positive integer")


def canonical_half(raw):
    t,x,p=half(raw)
    cells=tuple(tuple(tuple(sorted((ij,c) for ij,c in q.items() if c))
                      for q in row) for row in p)
    return tuple(t),tuple(x),cells


def checked_weight(raw,kind,radius):
    if type(raw) is dict and raw.get("schema")==SOS_SCHEMA:
        report=verify_sos_weight(raw)
        w=raw["weight"]
    else:
        report=verify_weight(raw)
        w=raw
    require(report["kind"]==kind,f"expected {kind} weight")
    if kind in ("strain","vorticity"):
        require(rational(w["central_radius"])==radius,"inconsistent central radius")
    chart=w["chart"]
    return (w["decay"],canonical_half(chart["upper"]),canonical_half(chart["lower"]))


def mirror_chart(w):
    d,u,l=w
    return d,l,u


def step(raw):
    keys(raw,"t_breaks x_breaks upper lower decay","step datum")
    t,x=mesh(raw["t_breaks"]),mesh(raw["x_breaks"])
    nt,nx=len(t)-1,len(x)-1
    require(nt*nx<=MAX_CELLS,"step cell budget exceeded")
    d=raw["decay"]
    require(type(d) is int,"step decay must be integer")

    def side(arr):
        require(type(arr) is list and len(arr)==nt,"incomplete step time rows")
        out=[]
        for row in arr:
            require(type(row) is list and len(row)==nx,"incomplete step height cells")
            out.append(tuple(positive(v,"step cell") for v in row))
        return tuple(out)

    return d,tuple(t),tuple(x),side(raw["upper"]),side(raw["lower"])


def mirror_step(s):
    d,t,x,u,l=s
    return d,t,x,l,u


def modes(raw):
    require(type(raw) is list and len(raw)<=MAX_MODES,"mode set budget exceeded")
    out=set()
    for pair in raw:
        require(type(pair) is list and len(pair)==2
                and all(type(v) is int and abs(v)<=2**31 for v in pair),
                "invalid finite mode label")
        pair=tuple(pair)
        require(pair not in out,"duplicate mode label")
        out.add(pair)
    return frozenset(out)


def flipped_modes(S):
    return frozenset((a,-b) for a,b in S)


def entry(raw,kind,radius):
    names=EPS_STEPS if kind=="eps" else MU_STEPS
    keys(raw," ".join(("modes","weight",*names)+(() if kind=="eps" else ("eta",))),
         f"{kind} entry")
    return (modes(raw["modes"]),checked_weight(raw["weight"],kind,radius),
            tuple(step(raw[k]) for k in names),
            None if kind=="eps" else positive(raw["eta"],"mu eta"))


def mirror_entry(e):
    S,w,steps,eta=e
    return flipped_modes(S),mirror_chart(w),tuple(mirror_step(s) for s in steps),eta


def perm(raw,n,label):
    require(type(raw) is list and len(raw)==n and all(type(v) is int for v in raw)
            and sorted(raw)==list(range(n)),f"{label} must be a permutation")
    return raw


def collection(raw,label):
    require(type(raw) is list and len(raw)<=MAX_ENTRIES,f"{label} count budget")
    return raw


def verify_bundle(data):
    keys(data,"schema chart central_radius c c_mu classes class_table eps mu eps_mirror mu_mirror","bundle")
    require(data["schema"]==SCHEMA,"unsupported bundle schema")
    chart_params(data["chart"])
    radius=positive(data["central_radius"],"central radius")
    for label in ("c","c_mu"):
        require(positive(data[label],label)<1,f"{label} must be <1")
    rows=collection(data["classes"],"class")
    require(bool(rows),"class set must be nonempty")
    classes=[]
    for row in rows:
        keys(row,"strain vorticity","class fields")
        classes.append((checked_weight(row["strain"],"strain",radius),
                        checked_weight(row["vorticity"],"vorticity",radius)))
    table=data["class_table"]
    require(type(table) is list and 1<=len(table)<=MAX_PERIOD,"invalid first class period")
    require(type(table[0]) is list and 1<=len(table[0])<=MAX_PERIOD,
            "invalid second class period")
    p,q=len(table),len(table[0])
    for row in table:
        require(type(row) is list and len(row)==q,"incomplete residue table")
        require(all(type(v) is int and 0<=v<len(classes) for v in row),
                "invalid class index")
    for i in range(p):
        for j in range(q):
            a=classes[table[i][j]]
            require(classes[table[(-i)%p][(-j)%q]]==a,
                    f"class_neg mismatch at residue ({i},{j})")
            require(classes[table[i][(-j)%q]]==tuple(mirror_chart(w) for w in a),
                    f"class_flip mismatch at residue ({i},{j})")
    eps=[entry(e,"eps",radius) for e in collection(data["eps"],"eps")]
    mu=[entry(e,"mu",radius) for e in collection(data["mu"],"mu")]
    for name,arr in (("eps",eps),("mu",mu)):
        permutation=perm(data[name+"_mirror"],len(arr),name+"_mirror")
        for i,e in enumerate(arr):
            require(arr[permutation[i]]==mirror_entry(e),f"{name}_flip mismatch at index {i}")
    return {"status":"reference-only-verified","class_count":len(classes),
            "periods":[p,q],"residue_checks":p*q,"eps_count":len(eps),"mu_count":len(mu),
            "positive_step_count":len(eps)*len(EPS_STEPS)+len(mu)*len(MU_STEPS),
            "normalized_weight_values_verified":True,
            "normalized_flip_closed_values_verified":True,
            "finite_quotient_assumed":True,"upstream_mapping_verified":False,
            "full_certificate_verified":False}


def main(argv):
    try:
        require(len(argv)==1,"provide exactly one normalized bundle JSON")
        with Path(argv[0]).open("rb") as f:
            raw=f.read(MAX_BYTES+1)
        require(len(raw)<=MAX_BYTES,"input byte budget exceeded")
        result=verify_bundle(json.loads(raw,object_pairs_hook=unique))
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as exc:
        print(json.dumps({"status":"rejected-or-unresolved","error":str(exc)}))
        return 2
    print(json.dumps(result,sort_keys=True))
    return 0


if __name__=="__main__":
    raise SystemExit(main(sys.argv[1:]))
