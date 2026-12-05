#!/usr/bin/env python3
"""Exact normalized TailBudget.Holds and linkage to cell costs."""
import json
import sys
from fractions import Fraction as F
from bernstein_cell_bound import load, rat, require
from row_gram_rank import label
from cell_head_top_link import verify as verify_cell

SCHEMA = "navier_stokes.cell_tail_budget_link.v1"
BUDGET = ("hess_floor", "curl_grad_floor", "curl_absorb", "grad_absorb",
          "vel_absorb", "grad_potential", "vel_potential", "grad_leak",
          "vel_leak", "global_leak")
COSTS = ("potential_strain_cost", "pairing_strain_cost",
         "potential_vel_cost", "potential_curl_cost")


def gains(cell, q, k):
    r1, r2, z1, z2 = cell
    require(0 <= r1 < r2 and 0 <= z1 < z2, "invalid cell")
    require(type(q) is int and 1 <= q <= 64, "invalid degree")
    require(k >= 0, "negative absolute azimuth")
    def radial(j):
        return j*(j+(2 if r1==0 else 1))*(F(2)/(r2-r1))**2
    def height(j):
        return j*(j+1)*(F(2)/(z2-z1))**2
    base = (1 if r1==0 else r1)*min(radial(q+1),height(q+1))
    return (base+max(k-2,0)**2/r2, base+max(k-1,0)**2/r2,
            min(radial(q),height(q)))


def budget_margins(cell, q, k, b, row_strain, row_vel, c):
    h,g,v = gains(cell,q,k)
    vel_sum = b["vel_absorb"]+b["vel_potential"]+b["vel_leak"]
    vel_charge = max(vel_sum,0)
    grad_base = b["grad_absorb"]+b["grad_potential"]+b["grad_leak"]+b["global_leak"]
    curl_excess = max(b["curl_absorb"]-b["curl_grad_floor"]*g,0)
    debt = grad_base+2*curl_excess+vel_charge/v
    available = b["hess_floor"]*h
    return {
        "hess_gain":h, "curl_gain":g, "vel_gain":v,
        "vel_charge":vel_charge, "curl_excess":curl_excess,
        "hess_available":available, "tail_debt":debt,
        "budget_margin":available-debt,
        "strain_cost_margin":grad_base-row_strain-c["potential_strain_cost"]-c["pairing_strain_cost"],
        "curl_cost_margin":b["curl_absorb"]-c["potential_curl_cost"],
        "vel_cost_margin":vel_sum-row_vel-c["potential_vel_cost"],
        "maximum_extra_velocity_charge":v*(available-debt),
    }


def verify(data):
    require(type(data) is dict and set(data)=={"schema","cell_link","labels"},"invalid fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    d=data["cell_link"]
    base={"full_certificate_verified":False,"upstream_mapping_verified":False,
          "leaf_floor_source_verified":False}
    def fail(gate,**kw):
        return dict(base,status="FAILED",failed_gate=gate,**kw)
    linked=verify_cell(d)
    if linked["status"]!="CERTIFIED":
        return fail("cell_link",cell_link_result=linked)
    local=d["row_range"]["elimination"]["local_gram"]
    cell=tuple(map(rat,local["row_gram"]["cell"]))
    az=local["azimuth_order"]
    rows={label(x["label"]):x for x in local["resolved"]}
    tops={label(x["label"]):x for x in d["top_blocks"]}
    degrees={label(x["label"]):x["degree"] for x in d["energy_blocks"]}
    raw=data["labels"]
    require(type(raw) is list and len(raw)==len(rows),"incomplete budget labels")
    seen=set()
    out=[]
    for e in raw:
        require(type(e) is dict and set(e)=={"label","budget","leaf_hess_floor",
                "leaf_curl_floor",*COSTS},"invalid budget fields")
        lab=label(e["label"])
        require(lab in rows and lab not in seen,"unknown or duplicate budget label")
        seen.add(lab)
        require(type(e["budget"]) is dict and set(e["budget"])==set(BUDGET),"invalid budget")
        b={key:rat(e["budget"][key]) for key in BUDGET}
        costs={key:rat(e[key]) for key in COSTS}
        require(all(x>=0 for x in costs.values()),"negative normalized charge")
        if b["hess_floor"]!=rat(e["leaf_hess_floor"]) or b["curl_grad_floor"]!=rat(e["leaf_curl_floor"]):
            return fail("leaf_floor_link",label=list(lab))
        m=budget_margins(cell,degrees[lab],abs(lab[0]*az),b,
                         rat(rows[lab]["strain_cost"]),rat(rows[lab]["vel_cost"]),costs)
        record={"label":list(lab),**{key:str(v) for key,v in m.items()}}
        for gate in ("budget_margin","strain_cost_margin","curl_cost_margin","vel_cost_margin"):
            if m[gate]<0:
                return fail(gate,**record)
        if m["vel_charge"]!=rat(tops[lab]["vel_charge"]):
            return fail("velocity_charge_top_link",**record)
        out.append(record)
    return dict(base,status="CERTIFIED",labels=out,cell_link_result=linked)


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
