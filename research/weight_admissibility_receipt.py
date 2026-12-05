#!/usr/bin/env python3
"""Exact normalized scalar admissibility and finite-mode frame/ratio receipts."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import sys
from spline_polynomial_join_audit import MAX_BYTES,keys,rational,require,unique
from chart_physical_regularity_audit import SCHEMA as PHYSICAL,verify_physical
from weight_bundle_symmetry_audit import modes,verify_bundle

SCHEMA="navier_stokes.weight_admissibility_receipt.v1"
SQRT_DEN=2**16


def sqrt_upper(x):
    require(x>=0,"negative squared bound")
    n=x.numerator*SQRT_DEN**2
    d=x.denominator
    k=isqrt(n//d)
    if k*k*d<n:
        k+=1
    return F(k,SQRT_DEN)


def physical(w,L):
    r=verify_physical({"schema":PHYSICAL,"L0":str(L),"weight":w})
    M=F(r["chart_derivative_caps"]["P"])
    K=sqrt_upper(F(r["gradient_bound_squared_coefficient"]))
    H=F(r["hessian_bound_coefficient"]) if r["hessian_bound_coefficient"] is not None else None
    return M,K,H


def frames(raw,entries,mirror,label,P):
    require(type(raw) is list and len(raw)==len(entries),f"{label} frame count mismatch")
    f=[rational(v) for v in raw]
    for i,j in enumerate(mirror):
        require(f[j]==-f[i],f"{label} frame reflection mismatch")
    receipts=[]
    for i,e in enumerate(entries):
        S=modes(e["modes"])
        lower=[F(6,P)*(F(a)+f[i]*b) for a,b in S]
        require(all(v>0 for v in lower),f"{label} frame frequency not strictly positive at index {i}")
        receipts.append(min(lower,default=F(1)))
    return f,receipts


def mu_overlap(entries,fs,weights,P):
    debts={}
    for e,f,M in zip(entries,fs,weights):
        S=modes(e["modes"])
        support=S|frozenset((-a,-b) for a,b in S)
        for label in support:
            a,b=label
            omega=F(6,P)*abs(F(a)+f*b)
            require(omega>0,"zero supported mu frequency")
            debts[label]=debts.get(label,F(0))+M/omega
    return max(debts.values(),default=F(0)),len(debts)


def verify_receipt(data):
    keys(data,"schema bundle period eps_frames mu_frames","receipt")
    require(data["schema"]==SCHEMA,"unsupported receipt schema")
    b=data["bundle"]
    verify_bundle(b)
    P=rational(data["period"])
    require(P>0,"period must be positive")
    L=rational(b["chart"]["L0"])
    _,e_freq=frames(data["eps_frames"],b["eps"],b["eps_mirror"],"eps",P)
    m_frame,m_freq=frames(data["mu_frames"],b["mu"],b["mu_mirror"],"mu",P)
    E=[physical(e["weight"],L) for e in b["eps"]]
    U=[physical(e["weight"],L) for e in b["mu"]]
    D=[physical(c["strain"],L) for c in b["classes"]]
    Z=[physical(c["vorticity"],L) for c in b["classes"]]
    eps_sup=sum((M for M,K,H in E),F(0))
    eps_grad=sum((K for M,K,H in E),F(0))
    eps_decay=max((L*M for M,K,H in E),default=F(0))
    mu_decay=max((max(M,L**2*M,F(4,27)*L*K) for M,K,H in U),default=F(0))
    B_D=max(max(M,L*K,L**2*H) for M,K,H in D)
    A=max(F(1),L)
    B_Z=max(max(M,A*K,A**2*H) for M,K,H in Z)
    ratio,count=mu_overlap(b["mu"],m_frame,[M for M,K,H in U],P)
    return {
        "status":"reference-only-verified",
        "eps_sup":str(eps_sup),"eps_grad_sup":str(eps_grad),
        "eps_decay_bound":str(eps_decay),"mu_decay_bound":str(mu_decay),
        "convD_decay_bound":str(B_D),"convZ_decay_bound":str(B_Z),
        "eps_one_sided_frequency_lower":[str(x) for x in e_freq],
        "mu_one_sided_frequency_lower":[str(x) for x in m_freq],
        "mu_ratio":str(ratio),"mu_supported_labels":count,
        "normalized_frame_scale":"2*pi/period",
        "scalar_admissibility_subset_verified":True,
        "upstream_mapping_verified":False,"full_certificate_verified":False,
        "full_IsAdmissibleWeak_verified":False,
    }


def main(argv):
    try:
        require(len(argv)==1,"provide exactly one normalized receipt JSON")
        with Path(argv[0]).open("rb") as f:
            raw=f.read(MAX_BYTES+1)
        require(len(raw)<=MAX_BYTES,"input byte budget exceeded")
        r=verify_receipt(json.loads(raw,object_pairs_hook=unique))
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as exc:
        print(json.dumps({"status":"rejected-or-unresolved","error":str(exc)}))
        return 2
    print(json.dumps(r,sort_keys=True))
    return 0


if __name__=="__main__":
    raise SystemExit(main(sys.argv[1:]))
