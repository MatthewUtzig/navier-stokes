"""Normalized real/complex outward interval signed-tree reference.

Uses direct robust PSD comparisons or sufficient rational pullbacks of
complex comparison errors. Actual PDE IsState is unverified.
"""
from fractions import Fraction as F
from b41_descartes_index import ZERO, ONE, add, neg, mul, scale, isum, rat
from b41_weighted_terminal_metric import (
    weighted_terminal_certificate, sparse_weighted_terminal_certificate,
)
from check_real_signed_tree import require
from check_real_interval_signed_tree import (
    MAX_N, MAX_NODES, MAX_LEAVES, MAX_COLUMNS, array, keys, vector,
    matrix, zeros, plus, gram, abs_upper, robust_psd,
)
from complex_node_weighted_realification import certify_complex_node
from complex_node_error_absorption import certify_complex_enclosure

MAX_TREE_COLUMNS=MAX_NODES*MAX_COLUMNS


def raw_box(M):
    return [[list(x) for x in row] for row in M]


def difference(A,B):
    return [[add(a,neg(b)) for a,b in zip(x,y)] for x,y in zip(A,B)]


def real_node(data,n):
    keys(data,"input base pivots pivot_value weight radius positive_columns negative_columns")
    M,S=(matrix(data[k],n) for k in ("input","base"))
    piv=array(data["pivots"],0,n)
    require(all(type(i) is int and 0<=i<n for i in piv) and len(set(piv))==len(piv),
            "invalid real pivots")
    p=set(piv)
    delta,w,r=(vector(data[k],n) for k in ("pivot_value","weight","radius"))
    require(all(a[0]>0 for a in w),"nonpositive real weight")
    require(all(a[0]>=0 for a in r),"negative real radius")
    pos=[vector(c,n) for c in array(data["positive_columns"],0,MAX_COLUMNS)]
    minus=[vector(c,n) for c in array(data["negative_columns"],0,MAX_COLUMNS)]
    gp,gn=gram(pos,n),gram(minus,n)
    costs=[]
    for i in range(n):
        cost=F(0)
        for j in range(n):
            d=delta[i] if i==j and i in p else ZERO
            rem=isum([M[i][j],neg(S[i][j]),neg(d),neg(gp[i][j]),gn[i][j]])
            cost+=(F(1) if i==j else w[i][1]/w[j][0])*abs_upper(rem)
        require(cost<=r[i][0],f"real row {i} radius exceeded")
        costs.append(cost)
    front=[[add(S[i][j],neg(r[i])) if i==j and i not in p else S[i][j]
            for j in range(n)] for i in range(n)]
    return {"n_real":n,"real_input":M,"real_front":front,
            "slack_lower":[delta[i][0]-r[i][1] if i in p else F(0) for i in range(n)],
            "negative_columns":minus,"column_weights":[ONE for _ in minus],
            "row_cost_upper":costs}


def verify_mixed_tree(data,tau,L,gauge=(),omit_rows=()):
    keys(data,"n bad_dimension nodes leaves")
    n,b=data["n"],data["bad_dimension"]
    require(type(n) is int and 1<=n<=MAX_N and type(b) is int and 0<=b<n,
            "invalid dimensions")
    require(len(L)==n-b,"state slaved dimension disagrees with tree")
    require(all(type(i) is int and 0<=i<n-b for i in gauge) and len(set(gauge))==len(gauge),
            "invalid gauge indices")
    nodes={}
    for raw in array(data["nodes"],1,MAX_NODES):
        keys(raw,"id parent kind front local")
        ident=raw["id"]
        require(type(ident) is str and 0<len(ident)<=64 and ident not in nodes,
                "duplicate or invalid node")
        parent=raw["parent"]
        require(parent is None or type(parent) is str,"invalid parent")
        kind=raw["kind"]
        require(kind in ("real","complex","complex_enclosed"),"unknown node kind")
        raw_local=raw["local"]
        if kind=="complex_enclosed":
            keys(raw_local,"node input_error front_error allocation")
            local=certify_complex_node(raw_local["node"])
        elif kind=="complex":
            local=certify_complex_node(raw_local)
        else:
            local=real_node(raw_local,n)
        require(local["n_real"]==n,"realified dimension disagrees with tree")
        nodes[ident]={"parent":parent,"kind":kind,"front":matrix(raw["front"],n),
                      "local":local,"raw_local":raw_local,"reconstructed":zeros(n)}
    roots=[k for k,v in nodes.items() if v["parent"] is None]
    require(len(roots)==1,"need exactly one root")
    root=roots[0]
    for ident,v in nodes.items():
        cur=ident
        seen=set()
        while cur!=root:
            require(cur not in seen,"parent cycle")
            seen.add(cur)
            cur=nodes[cur]["parent"]
            require(cur in nodes,"unknown parent")
        if ident!=root:
            p=nodes[v["parent"]]
            p["reconstructed"]=plus(p["reconstructed"],v["front"])
    total=zeros(n)
    leaf_ids=set()
    for leaf in array(data["leaves"],0,MAX_LEAVES):
        keys(leaf,"id node form")
        lid,ident=leaf["id"],leaf["node"]
        require(type(lid) is str and 0<len(lid)<=64 and lid not in leaf_ids,
                "duplicate or invalid leaf")
        leaf_ids.add(lid)
        require(type(ident) is str and ident in nodes,"unknown leaf owner")
        M=matrix(leaf["form"],n)
        nodes[ident]["reconstructed"]=plus(nodes[ident]["reconstructed"],M)
        total=plus(total,M)
    root_front=nodes[root]["front"]
    require(robust_psd(root_front)[0],"root front PSD not certified")
    D=[F(0)]*n
    Z,W=[],[]
    receipts={}
    for ident,v in nodes.items():
        r=v["local"]
        # Actual node input >= local realified input; local realified
        # front >= actual front. No correlation inferred from equal boxes.
        if v["kind"]=="complex_enclosed":
            q=v["raw_local"]
            r=certify_complex_enclosure(q["node"],raw_box(v["reconstructed"]),
                                        raw_box(v["front"]),q["input_error"],
                                        q["front_error"],q["allocation"])
        else:
            require(robust_psd(difference(v["reconstructed"],r["real_input"]))[0],
                    f"{ident}: local input comparison not certified")
            require(robust_psd(difference(r["real_front"],v["front"]))[0],
                    f"{ident}: local front comparison not certified")
        D=[a+c for a,c in zip(D,r["slack_lower"])]
        Z.extend(r["negative_columns"])
        W.extend(r["column_weights"])
        require(len(Z)<=MAX_TREE_COLUMNS,"global real column cap")
        receipts[ident]={"kind":v["kind"],"row_cost_upper":r["row_cost_upper"],
                         "input_comparison":True,"front_comparison":True,
                         "input_comparison_method":r.get("input_comparison","direct-psd"),
                         "front_comparison_method":r.get("front_comparison","direct-psd")}
    require(all(d>0 for d in D),"nonpositive aggregate pivot slack")
    # Freeze weights at their upper endpoints. Define Hbar as root front
    # plus fixed D minus the enlarged penalty, not the actual root form.
    weighted_penalty=zeros(n)
    for c,w in zip(Z,W):
        G=gram([c],n)
        weighted_penalty=plus(weighted_penalty,
                              [[scale(a,w[1]) for a in row] for row in G])
    H=[[isum([root_front[i][j],(D[i],D[i]) if i==j else ZERO,
              neg(weighted_penalty[i][j])])
        for j in range(n)] for i in range(n)]
    require(all(H[i][j]==ZERO for i in gauge for j in range(n)),
            "exact lower-form gauge independence not certified")
    columns=[{"weight":w,"entries":[(i,*a) for i,a in enumerate(c) if a!=ZERO]}
             for c,w in zip(Z,W)]
    result=sparse_weighted_terminal_certificate(D,columns,tau,L,gauge,omit_rows)
    method="sparse"
    # Retain the previous sufficient test when dimensions permit.
    if len(Z)<=MAX_COLUMNS:
        Y=[[c[i] for c in Z] for i in range(n)]
        old=weighted_terminal_certificate(D,Y,W,tau,L,gauge)
        if old["pass_certificate"] and not result["pass_certificate"]:
            result=old
            method="small-column"
        elif old["bad_index_upper"] is not None and result["bad_index_upper"] is not None:
            if old["bad_index_upper"]<result["bad_index_upper"]:
                result=old
                method="small-column"
    metric=result["Q_lower_metric"]
    return {**({"adaptive_index_cover":result["adaptive_index_cover"]} if "adaptive_index_cover" in result else {}),
            "status":"reference-only-verified" if result["pass_certificate"] else "inconclusive",
            "node_receipts":receipts,"root_front_psd_verified":True,
            "lower_form_gauge_independence_verified":True,
            "root_to_total_by_telescope_verified":True,
            "actual_IsState_verified":False,"upstream_mapping_verified":False,
            "dispatch_authorized":False,"negative_column_count":len(Z),
            "index_method":method,
            "legacy_column_count_pass":len(Z)<=b,"slack_lower":D,
            "total_form":total,"lower_form":H,
            "bad_index_upper":result["bad_index_upper"],
            "Q_lower_metric":metric,
            "retained_slaved_indices":result["retained_slaved_indices"],
            "strict_if_nonzero_retained_state":result["strict_if_nonzero_retained_state"]}
