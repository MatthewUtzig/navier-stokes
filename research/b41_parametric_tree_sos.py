"""Exact local square subtraction for parametric signed-tree receipts."""

from fractions import Fraction as F
from bernstein_cell_bound import load, rat, require
from bernstein_characteristic_bound import add_scaled
from bernstein_principal_minor_bound import multiply
from b41_parametric_signed_tree import prepare, _verify_prepared, pairs, parse_vector

SCHEMA = "navier_stokes.parametric_signed_tree_sos.v1"


def verify(data):
    require(type(data) is dict and set(data)=={"schema","tree","local_squares"},
            "invalid square witness fields")
    require(data["schema"]==SCHEMA,"invalid square witness schema")
    prepared=prepare(data["tree"])
    a,b,gauge,threshold,depth,cells,residuals,root=prepared
    n=a+b
    witnesses=data["local_squares"]
    require(type(witnesses) is list and len(witnesses)==len(residuals),
            "square witnesses must follow local node order")
    count=0
    for residual,factors in zip(residuals,witnesses):
        require(type(factors) is list and len(factors)<=4,
                "local square factor cap exceeded")
        count+=len(factors)
        require(count<=16,"total square factor cap exceeded")
        for factor in factors:
            require(type(factor) is dict and set(factor)=={"weight","vector_terms"},
                    "invalid square factor fields")
            weight=rat(factor["weight"])
            require(weight>0,"square factor weight must be positive")
            v=parse_vector(n,factor["vector_terms"],1)
            require(any(v),"zero square factor")
            for i,j in pairs(n):
                add_scaled(residual[i,j],multiply(v[i],v[j]),-weight)
    result=_verify_prepared(prepared)
    return dict(result,local_sos_factor_count=count,
                local_sos_verified=result["local_nodes_checked"]==len(residuals))


if __name__=="__main__":
    import json
    import sys
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
