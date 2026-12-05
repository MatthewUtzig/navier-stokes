#!/usr/bin/env python3
"""Exact normalized pressure-head, top-block and cell-form linkage checks."""
from fractions import Fraction as F
import json
import sys
from bernstein_cell_bound import require, rat, load
from row_gram_rank import label
from cell_gram_integrals import ZERO, plus, scale, fields
from cell_elimination_residual import (hermitian, matrix, mm, adj, sub, csum, mul)
from cell_row_range import build, verify as range_verify

SCHEMA="navier_stokes.cell_head_top_link.v1"


def face_moment(face):
    require(type(face) is dict and set(face)=={
        "radial","level","other","lo","hi","test"},"invalid pressure segment")
    radial=face["radial"]
    require(type(radial) is bool,"invalid orientation")
    level,other,lo,hi=(rat(face[k]) for k in ("level","other","lo","hi"))
    require(level!=other and lo<hi,"degenerate pressure segment")
    t=face["test"]
    require(type(t) is list and 1<=len(t)<=7,"invalid test polynomial")
    t=tuple(map(rat,t))
    require(t[-1]!=0,"zero leading test coefficient")
    shift=0 if radial else 1
    return sum((c*(hi**(i+shift+1)-lo**(i+shift+1))/(i+shift+1)
                for i,c in enumerate(t)),F(0))


def vector_zero(a,v):
    return all(csum(mul(x,y) for x,y in zip(row,v))==ZERO for row in a)


def restrict_zero(mat,basis):
    if not basis[0]:
        return True
    return all(z[0]==0 for row in mm(mm(adj(basis),mat),basis) for z in row)


def verify(data):
    require(type(data) is dict and set(data)=={
        "schema","row_range","datum_metadata","full_gauge_dirs",
        "credit_coords","cell_form","energy_blocks","top_blocks","port_form"},
        "invalid fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    rr=data["row_range"]
    el,basis,names,piv=build(rr)
    n=el["dimension"]
    coords=rr["coordinates"]
    local=el["local_gram"]
    c=tuple(map(rat,local["row_gram"]["cell"]))
    require(0<=c[0]<c[1] and 0<=c[2]<c[3],"invalid cell")
    az=local["azimuth_order"]
    require(type(az) is int and az>0,"invalid azimuth order")
    labs={label(v["label"]) for v in local["resolved"]}
    metadata=data["datum_metadata"]
    require(type(metadata) is list and len(metadata)==n,"incomplete datum metadata")
    idx={lab:[] for lab in labs}
    pressure=[]
    heads={lab:[ZERO]*n for lab in labs}
    for i,x in enumerate(metadata):
        if coords[i] not in ("accounted","unused"):
            require(x is None,"non-data metadata must be null")
            continue
        require(type(x) is dict and "label" in x and "kind" in x,"missing datum metadata")
        lab=label(x["label"])
        require(lab in labs,"unresolved datum label")
        idx[lab].append(i)
        k=x["kind"]
        if k=="pressure":
            require(set(x)=={"label","kind","mode","segment"} and type(x["mode"]) is int,
                    "invalid pressure datum")
            pressure.append(i)
            v=face_moment(x["segment"])
            if x["mode"]*az==0:
                heads[lab][i]=(v,F(0))
        elif k=="low_strain":
            require(set(x)=={"label","kind","direction","j","l"} and all(
                type(x[t]) is int for t in ("direction","j","l")) and
                x["direction"] in (0,1,2),"invalid strain datum")
        else:
            require(k=="other" and set(x)=={"label","kind"},"unknown datum kind")
    base={"full_certificate_verified":False,"upstream_mapping_verified":False,
          "global_pressure_source_coverage_verified":False}
    def fail(gate,**kw):
        return dict(base,status="FAILED",failed_gate=gate,**kw)
    ac=[i for i,t in enumerate(coords) if t=="accounted"]
    for h in rr["head_dirs"]:
        lab=label(h["label"])
        v=matrix([h["entries"]],1,len(ac))[0]
        if v!=tuple(heads[lab][i] for i in ac):
            return fail("head_range_link",label=list(lab))
    gauge=matrix(data["full_gauge_dirs"],len(rr["gauge_dirs"]),n)
    for j,v in enumerate(gauge):
        require(all(v[i]==ZERO for i,t in enumerate(coords)
                    if t not in ("accounted","unused")),"gauge outside cell data")
        if tuple(v[i] for i in ac)!=matrix([rr["gauge_dirs"][j]],1,len(ac))[0]:
            return fail("gauge_range_link",gauge=j)
    rowmap=matrix(el["row_map"],len(local["row_gram"]["rows"]),n)
    for j,v in enumerate(gauge):
        if not vector_zero(rowmap,v):
            return fail("rows_gauge_blind",gauge=j)
    cf=hermitian(data["cell_form"],n)
    for lab,v in heads.items():
        if not vector_zero(rowmap,v):
            return fail("rows_head_blind",label=list(lab))
        if not vector_zero(cf,v) or not vector_zero(adj(cf),v):
            return fail("head_kernel",label=list(lab))
    credit=data["credit_coords"]
    require(type(credit) is list and len(credit)<=n and all(
        type(i) is int and 0<=i<n and coords[i] in ("accounted","unused")
        for i in credit) and len(set(credit))==len(credit),"invalid credit coordinates")
    if any(v[i]!=ZERO for i in credit for v in heads.values()):
        return fail("head_credit")
    raw=data["energy_blocks"]
    require(type(raw) is list and len(raw)==len(labs),"incomplete energy blocks")
    energy=[[ZERO]*n for _ in range(n)]
    deg={}
    for e in raw:
        require(type(e) is dict and set(e)=={"label","degree","matrix"},"invalid energy block")
        lab=label(e["label"])
        d=e["degree"]
        require(lab in labs and lab not in deg and type(d) is int and 1<=d<=64,
                "invalid block degree or label")
        deg[lab]=d
        ii=idx[lab]
        mat=hermitian(e["matrix"],len(ii))
        for j,i in enumerate(ii):
            for l,k in enumerate(ii):
                energy[i][k]=mat[j][l]
    res=tuple(tuple(sub(cf[i][j],energy[i][j]) for j in range(n)) for i in range(n))
    if res!=hermitian(el["left_residual"],n):
        return fail("left_residual_link")
    raw=data["top_blocks"]
    require(type(raw) is list and len(raw)==len(labs),"incomplete top blocks")
    tops={}
    net=[[ZERO]*n for _ in range(n)]
    for e in raw:
        require(type(e) is dict and set(e)=={"label","vel_charge","matrix"},"invalid top block")
        lab=label(e["label"])
        require(lab in labs and lab not in tops,"unknown or duplicate top label")
        q=rat(e["vel_charge"])
        require(q>=0,"negative velocity charge")
        mat=hermitian(e["matrix"],n)
        tops[lab]=mat
        d=deg[lab]
        radial=F(d*(d+2 if c[0]==0 else d+1))*F(2,c[1]-c[0])**2
        height=F(d*(d+1))*F(2,c[3]-c[2])**2
        diagonal=[ZERO]*n
        for i in idx[lab]:
            x=metadata[i]
            if x["kind"]=="low_strain":
                j,l,b=x["j"],x["l"],x["direction"]
                require(0<=j<=d and 0<=l<=d,"strain coefficient outside degree")
                if b==0 and d<=j+1:
                    diagonal[i]=(1/radial,F(0))
                elif b==2 and j+1<=d and d<=l+1:
                    diagonal[i]=(1/height,F(0))
        diff=tuple(tuple(sub(mat[i][j],diagonal[i] if i==j else ZERO)
                         for j in range(n)) for i in range(n))
        if not restrict_zero(diff,basis):
            return fail("top_block",label=list(lab))
        for i in range(n):
            for j in range(n):
                net[i][j]=plus(net[i][j],scale(mat[i][j],q))
    if tuple(map(tuple,net))!=hermitian(el["top"],n):
        return fail("top_eq")
    mats={key:hermitian(el[key],n) for key in ("potential_kept","pairing_kept","top")}
    mats["port_form"]=hermitian(data["port_form"],n)
    mats.update({"top_block:"+str(k):v for k,v in tops.items()})
    for key,mat in mats.items():
        for i in pressure:
            if any(z!=ZERO for z in mat[i]):
                return fail("pressure_blind_matrix",matrix=key,coordinate=i)
    for band in el["band_fields"]:
        for key in ("potential_source","pairing_source","band_map"):
            f=fields(band[key],n,12)
            for i in pressure:
                if any(v!=ZERO for p in f[i] for v in p.values()):
                    return fail("pressure_blind_band_field",field=key,coordinate=i,
                                label=band["label"])
    r=range_verify(rr)
    if r["status"]!="CERTIFIED":
        return fail("row_range_residual",row_range_result=r)
    return dict(base,status="CERTIFIED",row_range_result=r,
        heads=[{"label":list(lab),"vector":[list(map(str,z)) for z in v]}
               for lab,v in sorted(heads.items())],
        normalized_gates=["head_range_link","gauge_range_link","rows_gauge_blind",
            "rows_head_blind","head_kernel","head_credit","left_residual_link",
            "top_block","top_eq","pressure_blind_matrix","pressure_blind_band_field"])


def main():
    try:
        require(len(sys.argv)==2,"usage: checker certificate.json")
        result=verify(load(sys.argv[1]))
        print(json.dumps(result,sort_keys=True))
        return 0 if result["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError,KeyError,TypeError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),
                          "full_certificate_verified":False}))
        return 2


if __name__=="__main__":
    sys.exit(main())
