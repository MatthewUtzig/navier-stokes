"""Source-aligned conditional polynomial SignedTree node/terminal checker."""
from fractions import Fraction as F
import json
import sys

from bernstein_cell_bound import load, rat, require
from bernstein_matrix_bound import SCHEMA as MATRIX_SCHEMA, parse
from bernstein_characteristic_bound import add_scaled, verify as verify_psd
from bernstein_principal_minor_bound import multiply
from b41_bernstein_positive_index import SCHEMA as INDEX_SCHEMA, verify as verify_index
from b41_bernstein_index_replay import replay

SCHEMA = "navier_stokes.parametric_signed_tree.v1"


def pairs(n):
    return [(i,j) for i in range(n) for j in range(i,n)]


def zeros(n):
    return {ij:{} for ij in pairs(n)}


def add(out, matrix, scale=F(1)):
    for ij,p in matrix.items():
        add_scaled(out[ij],p,scale)


def matrix_terms(n, matrix):
    return [[i,j,a,b,str(v)] for (i,j) in pairs(n)
            for (a,b),v in sorted(matrix[i,j].items()) if v]


def matrix_input(n, matrix, depth, cells, threshold="0", bad=None):
    data=dict(schema=MATRIX_SCHEMA if bad is None else INDEX_SCHEMA,
              dimension=n,terms=matrix_terms(n,matrix),threshold=threshold,
              max_depth=depth,max_cells=cells)
    if bad is not None:
        data["max_nonpositive"]=bad
    return data


def parse_matrix(n, terms):
    require(type(terms) is list and len(terms)<=9*len(pairs(n)),
            "invalid matrix term count")
    data=dict(schema=MATRIX_SCHEMA,dimension=n,terms=terms,
              threshold="0",max_depth=0,max_cells=1)
    _,_,polys,_,_=parse(data)
    require(all(a<=2 and b<=2 for p in polys.values() for a,b in p),
            "matrix source degree cap")
    return {ij:{ab:v for ab,v in p.items() if v} for ij,p in polys.items()}


def parse_vector(n, terms, degree):
    require(type(terms) is list and len(terms)<=n*(degree+1)**2,
            "invalid vector term count")
    out=[{} for _ in range(n)]
    for t in terms:
        require(type(t) is list and len(t)==4, "invalid vector term")
        i,a,b,v=t
        require(type(i) is int and type(a) is int and type(b) is int
                and 0<=i<n and 0<=a<=degree and 0<=b<=degree
                and (a,b) not in out[i],"invalid or duplicate vector index")
        out[i][a,b]=rat(v)
    return [{ab:v for ab,v in p.items() if v} for p in out]


def prepare(data):
    require(type(data) is dict and set(data)=={
        "schema","a","b","gauge","threshold","max_depth","max_cells","nodes"}
        and data["schema"]==SCHEMA, "invalid signed-tree schema")
    a,b,depth,cells=(data[k] for k in ("a","b","max_depth","max_cells"))
    require(type(a) is int and type(b) is int and a>=1 and b>=0
            and a+b<=4, "invalid slaved/free dimensions")
    require(type(depth) is int and 0<=depth<=6 and type(cells) is int
            and 1<=cells<=256, "invalid global search budget")
    threshold=rat(data["threshold"])
    require(threshold>=0, "negative terminal threshold")
    n=a+b
    gauge=data["gauge"]
    require(type(gauge) is list and len(gauge)<=a
            and all(type(i) is int and 0<=i<a for i in gauge)
            and len(set(gauge))==len(gauge), "invalid slaved gauge")
    raw=data["nodes"]
    require(type(raw) is list and 1<=len(raw)<=8, "invalid node count")
    parents=[]; fronts=[]; leaves=[]; gains=[]; column_count=0
    for node in raw:
        require(type(node) is dict and set(node)=={
            "parent","front_terms","leaf_terms","slack_terms","negative_columns"},
            "invalid node fields")
        p=node["parent"]
        require(p is None or (type(p) is int and 0<=p<len(raw)),
                "invalid parent")
        parents.append(p)
        fronts.append(parse_matrix(n,node["front_terms"]))
        leaves.append(parse_matrix(n,node["leaf_terms"]))
        slack=parse_vector(n,node["slack_terms"],2)
        gain=zeros(n)
        for i in range(n):
            gain[i,i]=dict(slack[i])
        cols=node["negative_columns"]
        require(type(cols) is list and len(cols)<=4, "invalid column count")
        column_count+=len(cols)
        require(column_count<=16,"total column cap")
        for terms in cols:
            column=parse_vector(n,terms,1)
            for i,j in pairs(n):
                add_scaled(gain[i,j],multiply(column[i],column[j]),F(-1))
        gains.append(gain)
    roots=[i for i,p in enumerate(parents) if p is None]
    require(len(roots)==1, "expected one root")
    root=roots[0]
    for i in range(len(raw)):
        seen=set()
        while i!=root:
            require(i not in seen and parents[i] is not None,
                    "cyclic or disconnected tree")
            seen.add(i)
            i=parents[i]
    residuals=[]
    for i in range(len(raw)):
        residual=zeros(n)
        add(residual,leaves[i])
        for j,p in enumerate(parents):
            if p==i:
                add(residual,fronts[j])
        add(residual,fronts[i],F(-1))
        add(residual,gains[i],F(-1))
        residuals.append(residual)
    root_form=zeros(n)
    add(root_form,fronts[root])
    for gain in gains:
        add(root_form,gain)
    lhs=zeros(n); rhs=zeros(n)
    for leaf in leaves:
        add(lhs,leaf)
    add(lhs,root_form,F(-1))
    for residual in residuals:
        add(rhs,residual)
    require(lhs==rhs,"telescoping identity failure")
    return a,b,gauge,threshold,depth,cells,residuals,root_form


def verify(data):
    return _verify_prepared(prepare(data))


def _verify_prepared(prepared):
    a,b,gauge,threshold,depth,cells,residuals,root=prepared
    n=a+b
    result=dict(status="INCONCLUSIVE",local_nodes_checked=0,
                visited_cells=0,root_gauge_exact=False,required_positive_index=a-len(gauge),
                conditional_terminal_nonnegative=False,state_hypotheses_verified=False,
                upstream_mapping_verified=False,full_certificate_verified=False)
    for i,mat in enumerate(residuals):
        remaining=cells-result["visited_cells"]
        if remaining==0:
            return dict(result,reason="global-cell-cap")
        receipt=verify_psd(matrix_input(n,mat,depth,remaining))
        result["visited_cells"]+=receipt["visited"]
        if receipt["status"]!="CERTIFIED":
            return dict(result,reason="local-node-not-certified",failed_node=i,
                        local_status=receipt["status"])
        result["local_nodes_checked"]+=1
    if any(p for (i,j),p in root.items() if i in gauge or j in gauge):
        return dict(result,reason="root-gauge-not-identically-zero")
    result["root_gauge_exact"]=True
    retained=[i for i in range(n) if i not in gauge]
    if a==len(gauge):
        return dict(result,status="CERTIFIED",conditional_terminal_nonnegative=True,
                    root_index_receipt=None)
    remaining=cells-result["visited_cells"]
    if remaining==0:
        return dict(result,reason="global-cell-cap")
    reduced={(i,j):root[retained[i],retained[j]]
             for i,j in pairs(len(retained))}
    index_input=matrix_input(len(retained),reduced,depth,remaining,str(threshold),b)
    receipt=verify_index(index_input)
    result["visited_cells"]+=receipt["visited"]
    if receipt["status"]!="CERTIFIED":
        return dict(result,reason="root-index-not-certified")
    # Replay independently checks the complete leaf cover. Replay is bounded
    # by the search's remaining cap; no scheduler or external task is invoked.
    checked=replay(index_input,receipt["cover_receipt"])
    require(checked["status"]=="CERTIFIED" and
            checked["positive_index_lower_bound"]>=a-len(gauge),
            "root index replay failed")
    return dict(result,status="CERTIFIED",conditional_terminal_nonnegative=True,
                root_index_receipt=checked,root_index_input=index_input,
                root_cover_receipt=receipt["cover_receipt"])


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("usage: b41_parametric_signed_tree.py INPUT.json")
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))
