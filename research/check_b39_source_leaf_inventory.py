"""Source-shaped TreeEntry.Leaf recipe for bounded normalized intervals."""
from fractions import Fraction as F
import re
from check_b39_b40_b41_interval_tree import (need,keys,seq,ident,iv,plus,times,
    zero,MAX_N,MAX_LEAVES,ZERO,verify_tree)
from check_b39_b40_complex_node import civ,cmul,conj,CZERO

MAX_TERMS=200_000
HALF=(F(1,2),F(1,2))


def source_id(s):
    need(type(s) is str and re.fullmatch(r"[A-Za-z0-9_-]{1,30}",s) is not None,
         "invalid source identity")
    return s


def unique_ids(raw,limit=MAX_LEAVES):
    ids=[source_id(s) for s in seq(raw,limit)]
    need(len(set(ids))==len(ids),"duplicate source identity")
    return ids


def rectangle(raw,r,c,parse):
    need(len(seq(raw,r))==r,"invalid source matrix rows")
    out=[]
    for row in raw:
        need(len(seq(row,c))==c,"invalid source matrix columns")
        out.append([parse(x) for x in row])
    return out


def sym(A):
    """Symmetrize even nonsymmetric real source forms without changing q."""
    n=len(A); R=zero(n)
    for i in range(n):
        R[i][i]=A[i][i]
        for j in range(i+1,n):
            R[i][j]=R[j][i]=times(plus(A[i][j],A[j][i]),HALF)
    return R


def scale(A,q):
    return [[times(x,(F(q),F(q))) for x in row] for row in A]


def sparse_rows(P):
    return [[(i,x) for i,x in enumerate(row) if x!=CZERO] for row in P]


def allocate(cost,a,b):
    cost[0]+=len(a)*len(b)
    need(cost[0]<=MAX_TERMS,"source congruence work cap")


def add_term(R,a,b,v,cost):
    if v==CZERO or not a or not b:
        return
    allocate(cost,a,b)
    for i,x in a:
        vx=cmul(conj(x),v)
        for j,y in b:
            R[i][j]=plus(R[i][j],cmul(vx,y)[0])


def partitioned_congruence(M,P,part_of,parts,n,cost):
    """Enclose Re(P^H M_(ordered part pair) P) separately for every pair."""
    R={(a,b):zero(n) for a in parts for b in parts}
    E=sparse_rows(P)
    for i,row in enumerate(M):
        for j,v in enumerate(row):
            add_term(R[part_of[i],part_of[j]],E[i],E[j],v,cost)
    return {k:sym(A) for k,A in R.items()}


def congruence(M,P,n,cost):
    R=zero(n); E=sparse_rows(P)
    for i,row in enumerate(M):
        for j,v in enumerate(row):
            add_term(R,E[i],E[j],v,cost)
    return sym(R)


def assemble_source_leaves(raw,*,n,expected_cells,expected_null_pairs,expected_credits):
    """Derive global, ordered pieces, signed null pairs, double-weighted credits.

    Expected identities must be supplied independently from the source
    inventory. Numerical interval provenance and actual upstream index
    mappings are not verified by this normalized recipe.
    """
    need(type(n) is int and 1<=n<=MAX_N,"invalid global dimension")
    keys(raw,"global cells null_pairs credits")
    need(type(expected_cells) is dict and len(expected_cells)<=MAX_LEAVES,
         "invalid expected cell inventory")
    expected={source_id(k):unique_ids(v,MAX_N) for k,v in expected_cells.items()}
    nulls=set(unique_ids(expected_null_pairs))
    credits=set(unique_ids(expected_credits))
    leaf_count=1+sum(len(p)**2 for p in expected.values())+2*len(nulls)+len(credits)
    need(leaf_count<=MAX_LEAVES,"source leaf count exceeds cap")
    g=raw["global"]; keys(g,"node form")
    leaves=[{"id":"global","node":ident(g["node"]),
             "form":sym(rectangle(g["form"],n,n,iv))}]
    embeds={}; cost=[0]
    for c in seq(raw["cells"],MAX_LEAVES):
        keys(c,"id parts part_of piece_nodes embed form")
        name=source_id(c["id"])
        need(name in expected and name not in embeds,"cell inventory mismatch")
        parts=unique_ids(c["parts"],MAX_N)
        need(set(parts)==set(expected[name]),"part inventory mismatch")
        owner=seq(c["part_of"],MAX_N)
        k=len(owner)
        need(k>0 and all(type(a) is str and a in parts for a in owner),
             "invalid cell part assignment")
        nodes=rectangle(c["piece_nodes"],len(parts),len(parts),ident)
        need(all(nodes[i][j]==nodes[j][i] for i in range(len(parts)) for j in range(len(parts))),
             "asymmetric piece-node ownership")
        P=rectangle(c["embed"],k,n,civ)
        M=rectangle(c["form"],k,k,civ)
        R=partitioned_congruence(M,P,owner,parts,n,cost)
        embeds[name]=P
        for i,a in enumerate(parts):
            for j,b in enumerate(parts):
                leaves.append({"id":f"cell:{name}:{a}:{b}","node":nodes[i][j],"form":R[a,b]})
    need(set(embeds)==set(expected),"cell inventory incomplete")

    seen=set()
    for p in seq(raw["null_pairs"],MAX_LEAVES):
        keys(p,"id positive_node negative_node form")
        name=source_id(p["id"])
        need(name in nulls and name not in seen,"null-pair inventory mismatch")
        seen.add(name)
        M=sym(rectangle(p["form"],n,n,iv))
        leaves.append({"id":f"null:{name}:positive","node":ident(p["positive_node"]),"form":M})
        leaves.append({"id":f"null:{name}:negative","node":ident(p["negative_node"]),"form":scale(M,-1)})
    need(seen==nulls,"null-pair inventory incomplete")

    seen=set()
    for c in seq(raw["credits"],MAX_LEAVES):
        keys(c,"id node owners form")
        name=source_id(c["id"])
        need(name in credits and name not in seen,"credit inventory mismatch")
        seen.add(name)
        P=[]
        for owner in seq(c["owners"],MAX_N):
            keys(owner,"cell row")
            cell=source_id(owner["cell"]); i=owner["row"]
            need(cell in embeds and type(i) is int and 0<=i<len(embeds[cell]),
                 "invalid credit owner row")
            P.append(embeds[cell][i])
        k=len(P)
        M=rectangle(c["form"],k,k,civ)
        leaves.append({"id":f"credit:{name}","node":ident(c["node"]),
                       "form":scale(congruence(M,P,n,cost),2)})
    need(seen==credits,"credit inventory incomplete")
    ids=[l["id"] for l in leaves]
    need(len(ids)==leaf_count and len(set(ids))==leaf_count,
         "derived leaf inventory mismatch")
    return {"leaves":leaves,"expected_leaf_ids":ids,"congruence_terms":cost[0],
            "reference_leaf_recipe_verified":True,"upstream_leaf_form_equality_verified":False}


def verify_source_shaped_tree(tree,source,*,expected_cells,expected_null_pairs,
                              expected_credits,expected_negative_ids,
                              selected=(),steps=12,retain_gains=False):
    """No caller-supplied arbitrary leaves in this source-shaped wrapper."""
    keys(tree,"n bad_dimension nodes negative_columns")
    p=assemble_source_leaves(source,n=tree["n"],expected_cells=expected_cells,
         expected_null_pairs=expected_null_pairs,expected_credits=expected_credits)
    r=verify_tree({**tree,"leaves":p["leaves"]},expected_leaf_ids=p["expected_leaf_ids"],
        expected_negative_ids=expected_negative_ids,selected=selected,steps=steps,
        retain_gains=retain_gains)
    r.update({"reference_leaf_recipe_verified":True,
              "upstream_leaf_form_equality_verified":False,
              "derived_leaf_ids":p["expected_leaf_ids"],
              "congruence_terms":p["congruence_terms"]})
    return r
