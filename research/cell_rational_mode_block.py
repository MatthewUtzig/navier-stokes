#!/usr/bin/env python3
"""Factorized exact modeBlockForm on declared scaled strain/face coordinates."""
from fractions import Fraction as F
import json
import sys
from bernstein_cell_bound import require,rat,load
from cell_rational_component_energy import verify as verify_component,reconstruct
from cell_rational_low_slot import verify as verify_slot,slots,sparse_claim

SCHEMA="navier_stokes.cell_rational_mode_block.v1"
ZERO=(F(0),F(0))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def conj(a):
    return a[0],-a[1]


def scale(a,b):
    return a[0]*b,a[1]*b


def csum(xs):
    a=ZERO
    for x in xs:
        a=add(a,x)
    return a


def turn(c,b):
    return int((c,b)==(1,0))-int((c,b)==(0,1))


def angular(k,s):
    """Contract angularComb with a component; rows indexed by a,b."""
    return tuple(tuple(csum(
        [mul((F(0),F(k)),s[3*a+b][j])]
        +[scale(s[3*a+c][j],-turn(c,b)) for c in range(3)]
        +[scale(s[3*c+b][j],-turn(c,a)) for c in range(3)])
        for j in range(len(s[0]))) for a in range(3) for b in range(3))


def sign(i,j,l):
    if len({i,j,l})<3:
        return 0
    return 1 if (i,j,l) in ((0,1,2),(1,2,0),(2,0,1)) else -1


def curls(s):
    return tuple(tuple(csum(scale(s[3*a+b][j],sign(i,b,a))
        for a in range(3) for b in range(3)) for j in range(len(s[0])))
        for i in range(3))


def qreal(a,x):
    return sum((a[i][j]*(x[i][0]*x[j][0]+x[i][1]*x[j][1])
        for i in range(len(x)) for j in range(len(x))),F(0))


def qsparse(a,x):
    result=F(0)
    for (i,j),v in a.items():
        result+=mul(mul(conj(x[i]),v),x[j])[0]*(1 if i==j else 2)
    return result


def vector(raw,n):
    require(type(raw) is list and len(raw)==n,"incorrect vector length")
    out=[]
    for v in raw:
        require(type(v) is list and len(v)==2,"invalid complex entry")
        out.append(tuple(map(rat,v)))
    return tuple(out)


def verify(data):
    require(type(data) is dict and set(data)=={
        "schema","component","low_slot","azimuth_order","mode","hess_floor",
        "curl_hess_floor","strain","velocity","claimed_value"},"invalid fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    base={"full_certificate_verified":False,"upstream_mapping_verified":False,
          "face_row_mapping_verified":False,"leaf_floor_source_verified":False}
    def fail(gate,**kw):
        return dict(base,status="FAILED",failed_gate=gate,**kw)
    comp,low=data["component"],data["low_slot"]
    r=verify_component(comp)
    if r["status"]!="CERTIFIED":
        return fail("component",component_result=r)
    r=verify_slot(low)
    if r["status"]!="CERTIFIED":
        return fail("low_slot",low_slot_result=r)
    require(comp["cell"]==low["cell"] and comp["degree"]==low["degree"],
            "inconsistent cell or degree")
    q=comp["degree"]
    d,a,h=reconstruct(tuple(map(rat,comp["cell"])),q,comp["side_degree"])
    az,n=data["azimuth_order"],data["mode"]
    require(type(az) is int and 0<az<=10**6 and type(n) is int and abs(n)<=10**6,
            "invalid angular mode")
    hf,cf=rat(data["hess_floor"]),rat(data["curl_hess_floor"])
    require(hf>0 and cf>=0,"invalid leaf floors")
    raw=data["strain"]
    require(type(raw) is list and len(raw)==9,"expected nine strain components")
    s=tuple(vector(row,len(h)) for row in raw)
    raw=data["velocity"]
    require(type(raw) is list and len(raw)==3,"expected three velocity components")
    v=tuple(vector(row,q*q) for row in raw)
    ts=angular(az*n,s)
    strain=sum((qreal(d,x)+qreal(a,y) for x,y in zip(s,ts)),F(0))
    curl=sum((qreal(d,x)+qreal(a,y) for x,y in zip(curls(s),curls(ts))),F(0))
    x=tuple(s[c][j*(q+1)+l] if c<9 else v[c-9][j*q+l]
            for c,j,l in slots(q))
    lowvalue=qsparse(sparse_claim(low["scaled_form"],len(x)),x)
    value=hf*strain+cf*curl+lowvalue
    record={"strain_energy":str(strain),"curl_energy":str(curl),
            "low_slot_value":str(lowvalue),"computed_value":str(value)}
    if value!=rat(data["claimed_value"]):
        return fail("mode_block_value",**record)
    return dict(base,status="CERTIFIED",**record)


def main():
    try:
        require(len(sys.argv)==2,"usage: checker certificate.json")
        r=verify(load(sys.argv[1]))
        print(json.dumps(r,sort_keys=True))
        return 0 if r["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError,KeyError,TypeError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),"full_certificate_verified":False}))
        return 2

if __name__=="__main__":
    sys.exit(main())
