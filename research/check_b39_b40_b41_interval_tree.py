"""Joint normalized interval B.39/B.40/B.41 reference receipt.

No upstream bytes, PDE leaf correspondence, formal replay or blow-up
theorem are verified. All arithmetic is exact and bounded.
"""
from fractions import Fraction as F
import re

from check_b41_exterior_moment import rat, add, mul
from check_b41_selected_column_gram import square_bounds
from check_b41_selected_column_signed_ldl import bounded
from check_b41_automatic_terminal_slack import automatic_slack
from check_b41_full_metric import full_metric_slack

MAX_N=24
MAX_NODES=32
MAX_LEAVES=64
MAX_REAL_COLS=24
ZERO=(F(0),F(0))


def need(ok,message):
    if not ok:
        raise ValueError(message)


def keys(x,expected):
    need(type(x) is dict and set(x)==set(expected.split()),"unexpected fields")


def seq(x,maximum):
    need(type(x) in (list,tuple) and len(x)<=maximum,"invalid sequence")
    return x


def ident(x):
    need(type(x) is str and 0<len(x)<=128 and x.strip()==x,"invalid identity")
    return x


def rational(x):
    if type(x) is str:
        need(0<len(x)<=128,"oversized rational token")
        need(re.fullmatch(r"[+-]?(?:[0-9]+/[0-9]+|[0-9]+(?:\.[0-9]*)?|\.[0-9]+)",x) is not None,
             "invalid rational token")
        try:
            x=F(x)
        except (ValueError,ZeroDivisionError):
            raise ValueError("invalid rational") from None
    return rat(x)


def iv(x):
    if type(x) in (list,tuple):
        need(len(x)==2,"invalid interval")
        l,h=map(rational,x)
    else:
        l=h=rational(x)
    need(l<=h,"reversed interval")
    return l,h


def plus(a,b):
    return tuple(bounded(x) for x in add(a,b))


def minus(a,b):
    return plus(a,(-b[1],-b[0]))


def times(a,b):
    return tuple(bounded(x) for x in mul(a,b))


def abs_upper(a):
    return max(abs(a[0]),abs(a[1]))


def vector(x,n):
    need(len(seq(x,n))==n,"invalid vector dimension")
    return [iv(v) for v in x]


def matrix(x,n):
    need(len(seq(x,n))==n,"invalid matrix dimension")
    a=[vector(r,n) for r in x]
    need(all(a[i][j]==a[j][i] for i in range(n) for j in range(n)),
         "asymmetric interval matrix")
    return a


def zero(n):
    return [[ZERO for _ in range(n)] for _ in range(n)]


def matrix_add(a,b):
    return [[plus(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]


def gram(cols,n):
    a=zero(n)
    for v in cols:
        for i in range(n):
            for j in range(i,n):
                q=square_bounds(v[i]) if i==j else times(v[i],v[j])
                a[i][j]=plus(a[i][j],q)
                a[j][i]=a[i][j]
    return a


def realify(raw,n):
    keys(raw,"kind parts")
    kind=raw["kind"]
    need(kind in ("real","complex"),"invalid column kind")
    count=1 if kind=="real" else 2
    parts=seq(raw["parts"],2)
    need(len(parts)==count,"invalid realification multiplicity")
    return [vector(v,n) for v in parts]


def b39_comparison(a,error,w):
    n=len(a)
    need(all(v[0]>=0 for row in error for v in row),"negative error entry")
    margins=[]
    for i in range(n):
        d=a[i][i][0]+error[i][i][0]
        debt=sum(max(F(0),abs_upper(a[i][j])-error[i][j][0])*
                 w[j][1]/w[i][0] for j in range(n) if j!=i)
        margins.append(bounded(d-debt))
    return margins


def psd(a):
    """Bounded exact symmetric PSD test, including singular zero rows."""
    a=[row[:] for row in a]
    while a:
        n=len(a)
        if any(a[i][i]<0 for i in range(n)):
            return False
        if any(a[i][i]==0 and any(a[i]) for i in range(n)):
            return False
        p=next((i for i in range(n) if a[i][i]>0),None)
        if p is None:
            return True
        keep=[i for i in range(n) if i!=p]
        a=[[bounded(a[i][j]-a[i][p]*a[p][j]/a[p][p]) for j in keep]
           for i in keep]
    return True


def interval_lower_form(a,w):
    n=len(a)
    c=[[(l+h)/2 for l,h in row] for row in a]
    r=[[(h-l)/2 for l,h in row] for row in a]
    # A fixed positive rational weight is sufficient for this bound.
    weights=[x[0] for x in w]
    for i in range(n):
        c[i][i]=bounded(c[i][i]-sum(r[i][j]*weights[j]/weights[i]
                                   for j in range(n)))
    return c


def root_psd(a,w):
    return psd(interval_lower_form(a,w))


def verify_tree(data,*,expected_leaf_ids,expected_negative_ids,selected=(),steps=12,
                retain_gains=False,local_only=False):
    """Verify local B.39/B.40, aggregate D/Y, then a B.41 dimension test.

    Expected IDs must be supplied by a separate complete source mapping;
    equality here checks only the normalized reference inventory.
    Complex witnesses generate two real projected columns per source
    negative column under individually distinct supplied IDs. When any
    node is complex, explicit global columns must each have a real ID.
    The projected column table is defined from source data here, not an
    equality proof against an independently released upstream table.
    retain_gains=True additionally retains certified PSD root/positive Gram
    lower forms in a full SPD metric. The reported margin then uses G.
    H, K, front and leaf forms are assumed actual symmetric real forms
    in their interval boxes. Complex columns mean Re/Im parts of zz*.
    """
    keys(data,"n bad_dimension nodes leaves negative_columns")
    n,b=data["n"],data["bad_dimension"]
    need(type(retain_gains) is bool,"invalid gain mode")
    need(type(local_only) is bool,"invalid local-only mode")
    need(type(n) is int and 1<=n<=MAX_N and type(b) is int and 0<=b<n,
         "invalid dimensions")
    nodes={}
    positive_count=0
    projected_ids={}
    for raw in seq(data["nodes"],MAX_NODES):
        need(type(raw) is dict,"invalid node")
        complex_node="complex_witness" in raw
        if complex_node:
            keys(raw,"id parent pivots front slack weight complex_witness projected_column_ids")
        else:
            keys(raw,"id parent pivots front approx_input base input_error front_error pivot_value radius slack weight positive_columns")
        name=ident(raw["id"])
        need(name not in nodes,"duplicate node")
        parent=raw["parent"]
        if parent is not None:
            ident(parent)
        piv=seq(raw["pivots"],n)
        need(all(type(i) is int and 0<=i<n for i in piv) and
             len(set(piv))==len(piv),"invalid pivots")
        node={"parent":parent,"pivots":set(piv),"negative":[],"reconstructed":zero(n)}
        if complex_node:
            node["front"]=matrix(raw["front"],n)
            node["slack"]=vector(raw["slack"],n)
            node["weight"]=vector(raw["weight"],n)
            need(all(x[0]>0 for x in node["weight"]),"nonpositive comparison weight")
            w=raw["complex_witness"]
            need(type(w) is dict and "negative_columns" in w and "positive_columns" in w,
                 "invalid complex witness")
            neg=seq(w["negative_columns"],MAX_REAL_COLS//2)
            pos=seq(w["positive_columns"],MAX_REAL_COLS//2)
            ids=[ident(x) for x in seq(raw["projected_column_ids"],MAX_REAL_COLS)]
            need(len(ids)==2*len(neg),"projected column multiplicity mismatch")
            for x in ids:
                need(x not in projected_ids,"duplicate projected column ID")
                projected_ids[x]=name
            need(len(projected_ids)<=MAX_REAL_COLS,"too many projected columns")
            positive_count+=2*len(pos)
            need(positive_count<=MAX_REAL_COLS,"too many positive real columns")
            node["complex_witness"],node["projected_ids"]=w,ids
            nodes[name]=node
            continue
        for k in ("front","approx_input","base","input_error","front_error"):
            node[k]=matrix(raw[k],n)
        for k in ("pivot_value","radius","slack","weight"):
            node[k]=vector(raw[k],n)
        need(all(w[0]>0 for w in node["weight"]),"nonpositive weight")
        need(all(m[0]>=0 for m in node["radius"]),"negative radius")
        for i in piv:
            l,h=node["slack"][i]
            need(0<l<=h<=node["pivot_value"][i][0]-node["radius"][i][1],
                 name+": invalid pivot slack")
        node["positive"]=[]
        for col in seq(raw["positive_columns"],MAX_REAL_COLS):
            parts=realify(col,n)
            positive_count+=len(parts)
            need(positive_count<=MAX_REAL_COLS,"too many positive real columns")
            node["positive"].extend(parts)
        nodes[name]=node
    roots=[name for name,v in nodes.items() if v["parent"] is None]
    need(len(roots)==1,"expected exactly one root")
    root=roots[0]
    for name,node in nodes.items():
        cur=name
        seen=set()
        while cur!=root:
            need(cur not in seen,"parent cycle")
            seen.add(cur)
            cur=nodes[cur]["parent"]
            need(cur in nodes,"unknown parent")
        if name!=root:
            p=nodes[node["parent"]]
            p["reconstructed"]=matrix_add(p["reconstructed"],node["front"])

    def expected_ids(raw,limit):
        ids=[ident(x) for x in seq(raw,limit)]
        need(len(set(ids))==len(ids),"duplicate expected ID")
        return set(ids)

    leaves=set()
    for raw in seq(data["leaves"],MAX_LEAVES):
        keys(raw,"id node form")
        name,owner=ident(raw["id"]),ident(raw["node"])
        need(name not in leaves and owner in nodes,"duplicate leaf or unknown owner")
        leaves.add(name)
        v=nodes[owner]
        v["reconstructed"]=matrix_add(v["reconstructed"],matrix(raw["form"],n))
    need(leaves==expected_ids(expected_leaf_ids,MAX_LEAVES),"leaf inventory mismatch")

    negatives=set(projected_ids)
    all_cols=[]
    column_order=[]
    hybrid=any("complex_witness" in v for v in nodes.values())
    for raw in seq(data["negative_columns"],MAX_REAL_COLS):
        keys(raw,"id node kind parts")
        name,owner=ident(raw["id"]),ident(raw["node"])
        need(name not in negatives and owner in nodes,"duplicate column or unknown owner")
        negatives.add(name)
        if hybrid:
            need(raw["kind"]=="real","hybrid global columns must have individual real IDs")
        parts=realify({"kind":raw["kind"],"parts":raw["parts"]},n)
        need(len(all_cols)+len(parts)+len(projected_ids)<=MAX_REAL_COLS,
             "too many negative real columns")
        all_cols.extend(parts)
        column_order.extend({"id":name,"node":owner,"part":part}
                            for part in (("real",) if len(parts)==1 else ("real","imag")))
        nodes[owner]["negative"].extend(parts)
    need(negatives==expected_ids(expected_negative_ids,MAX_REAL_COLS),
         "negative-column inventory mismatch")

    root_lower=interval_lower_form(nodes[root]["front"],nodes[root]["weight"])
    need(psd(root_lower),"root PSD not certified")
    gain=[row[:] for row in root_lower] if retain_gains else [[F(0)]*n for _ in range(n)]
    retained_gram_nodes=[]
    d=[F(0)]*n
    local={}
    for name,v in nodes.items():
        if "complex_witness" in v:
            from check_b39_b40_complex_node import verify_complex_node
            rec=verify_complex_node(v["complex_witness"],global_n=n,
                  reconstructed=v["reconstructed"],front=v["front"],
                  pivots=sorted(v["pivots"]),slack=v["slack"],
                  comparison_weights=v["weight"])
            z=rec["negative_columns"]
            ids=v["projected_ids"]
            need(len(ids)==len(z),"complex projection inventory mismatch")
            all_cols.extend(z)
            column_order.extend({"id":x,"node":name,"part":"projected"} for x in ids)
            for i,di in enumerate(rec["slack_lower"]):
                d[i]=bounded(d[i]+di)
            if retain_gains and rec["positive_columns"]:
                gp=gram(rec["positive_columns"],n)
                g=interval_lower_form(gp,v["weight"])
                if psd(g):
                    gain=[[bounded(gain[i][j]+g[i][j]) for j in range(n)] for i in range(n)]
                    retained_gram_nodes.append(name)
            local[name]={"kind":"complex",
                         "b39_input_margins":rec["b39_input_margins"],
                         "b39_front_margins":rec["b39_front_margins"],
                         "b40_costs":rec["b40_costs"],
                         "projected_column_ids":ids,
                         "extra_real_negative_columns":len(v["negative"])}
            # Extra explicitly listed global negative columns are valid
            # additional subtractions; they are not source residual columns.
            continue
        p,w,m=v["pivots"],v["weight"],v["radius"]
        h,k,f=v["approx_input"],v["base"],v["front"]
        ep,ef=v["input_error"],v["front_error"]
        a1=[[minus(v["reconstructed"][i][j],h[i][j]) for j in range(n)]
            for i in range(n)]
        a2=[[minus(minus(k[i][j],f[i][j]),m[i] if i==j and i not in p else ZERO)
             for j in range(n)] for i in range(n)]
        c1=b39_comparison(a1,ep,w)
        c2=b39_comparison(a2,ef,w)
        need(min(c1)>=0 and min(c2)>=0,name+": B.39 comparison not certified")
        gp,gn=gram(v["positive"],n),gram(v["negative"],n)
        rows=[]
        for i in range(n):
            cost=F(0)
            for j in range(n):
                delta=v["pivot_value"][i] if i==j and i in p else ZERO
                rem=minus(plus(minus(minus(h[i][j],delta),gp[i][j]),gn[i][j]),k[i][j])
                cost=bounded(cost+(abs_upper(rem)+ep[i][j][1]+ef[i][j][1])*
                             w[i][1]/w[j][0])
            need(cost<=m[i][0],name+": B.40 row budget not certified")
            rows.append(cost)
            if i in p:
                d[i]=bounded(d[i]+v["slack"][i][0])
        if retain_gains and v["positive"]:
            g=interval_lower_form(gp,w)
            if psd(g):
                gain=[[bounded(gain[i][j]+g[i][j]) for j in range(n)] for i in range(n)]
                retained_gram_nodes.append(name)
        local[name]={"b39_input_margins":c1,"b39_front_margins":c2,"b40_costs":rows}
    need(len(all_cols)<=MAX_REAL_COLS and len(column_order)==len(all_cols),
         "real column inventory mismatch")
    need(min(d)>0,"missing pivot coverage")
    G=[[bounded(gain[i][j]+(d[i] if i==j else F(0)))
        for j in range(n)] for i in range(n)]
    lo=[[col[i][0] for col in all_cols] for i in range(n)]
    hi=[[col[i][1] for col in all_cols] for i in range(n)]
    # Input endpoints of the composed bounded checker must meet its limits.
    count=len(all_cols)
    if local_only:
        ok,mu,upper,dim=False,None,None,None
        method="local_only"
    elif count<=b:
        ok,mu,upper,dim=True,F(1),F(1),n-count
        method="column_count"
    else:
        j=tuple(selected)
        need(len(j)==b,"selected-column budget mismatch")
        if retain_gains:
            ok,mu,upper=full_metric_slack(G,lo,hi,j,steps=steps)
            method="selected_column_full_metric_slack"
        else:
            ok,mu,upper=automatic_slack(d,lo,hi,j,steps=steps)
            method="selected_column_signed_slack"
        dim=n-b if ok else None
    return {"status":"normalized_reference_only",
            "upstream_mapping_verified":False,"pde_leaf_correspondence_verified":False,
            "local_bounds_verified":True,"positive_index_certified":ok,
            "positive_dimension_lower":dim,"metric_margin_lower":mu,
            "fixed_majorant_margin_upper":upper,"method":method,
            "D":d,"G":G,"retained_gram_nodes":retained_gram_nodes,
            "metric_kind":"full_spd" if retain_gains else "diagonal",
            "hybrid_complex_nodes":hybrid,
            "reference_projection_injection_verified":hybrid,
            "upstream_column_equality_verified":False,
            "literal_column_count_condition":count<=b,
            "real_column_order":column_order,
            "Y_lo":lo,"Y_hi":hi,"real_negative_columns":count,
            "root_id":root,"local":local}
