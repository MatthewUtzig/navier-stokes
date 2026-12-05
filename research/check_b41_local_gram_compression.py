"""Gram-preserving node-local point-column compression for literal B.41 count."""
from fractions import Fraction as F
from check_b39_b40_b41_interval_tree import (verify_tree,realify,need,seq,
    MAX_N,MAX_REAL_COLS,keys)
from check_b41_selected_column_signed_ldl import bounded
from check_b41_exterior_moment import rat
from check_b39_source_leaf_inventory import assemble_source_leaves


def compress_point_gram(columns,n):
    """Return exact algebraic factors (v,d), meaning sqrt(d)*v.

    PSD Schur elimination of the rational Gram; no approximate rank.
    Verify the complete rational Gram residual after factorization.
    """
    need(type(n) is int and 1<=n<=MAX_N,"invalid Gram dimension")
    C=[]
    for v in seq(columns,MAX_REAL_COLS):
        need(len(seq(v,n))==n,"invalid point column")
        C.append([rat(x) for x in v])
    G=[[bounded(sum(v[i]*v[j] for v in C)) for j in range(n)] for i in range(n)]
    R=[r[:] for r in G]
    factors=[]
    while True:
        need(all(R[i][i]>=0 for i in range(n)),"negative Schur diagonal")
        p=next((i for i in range(n) if R[i][i]>0),None)
        if p is None:
            need(all(x==0 for row in R for x in row),"nonzero zero-diagonal residual")
            break
        d=R[p][p]
        v=[bounded(R[i][p]/d) for i in range(n)]
        factors.append({"rational_vector":v,"radicand":d})
        need(len(factors)<=min(n,len(C)),"Gram rank bound exceeded")
        R=[[bounded(R[i][j]-d*v[i]*v[j]) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            need(G[i][j]==sum(f["radicand"]*f["rational_vector"][i]*f["rational_vector"][j]
                             for f in factors),"nonzero compression Gram residual")
    return factors


def verify_local_count_compression(tree,*,expected_leaf_ids,expected_negative_ids):
    """Check local inequalities and define a Gram-preserving candidate tree.

    The actual new columns are exact algebraic vectors, not freely
    varying boxes around those vectors. This receipt is not a generic
    interval replay of the candidate or an actual Lean proof.
    """
    r=verify_tree(tree,expected_leaf_ids=expected_leaf_ids,
         expected_negative_ids=expected_negative_ids,local_only=True)
    n,b=tree["n"],tree["bad_dimension"]
    by_node={v["id"]:[] for v in tree["nodes"]}
    entry_ids={v["id"]:[] for v in tree["nodes"]}
    for c in tree["negative_columns"]:
        by_node[c["node"]].extend(realify({"kind":c["kind"],"parts":c["parts"]},n))
        entry_ids[c["node"]].append(c["id"])
    receipts={}
    count=0
    for v in tree["nodes"]:
        name=v["id"]; cols=by_node[name]
        if "complex_witness" in v:
            # The complex source inequality needs its injected projections,
            # not the additional explicit global negative columns.
            k=len(v["projected_column_ids"])
            receipts[name]={"kind":"complex_projections_unchanged",
                            "preserved_projected_ids":v["projected_column_ids"][:],
                            "removed_extra_entry_ids":entry_ids[name][:],
                            "original_count":k+len(cols),"candidate_count":k}
        elif all(l==h for col in cols for l,h in col):
            factors=compress_point_gram([[l for l,h in col] for col in cols],n)
            k=len(factors)
            receipts[name]={"kind":"exact_local_gram_factors",
                            "replaced_entry_ids":entry_ids[name][:],
                            "original_count":len(cols),"candidate_count":k,
                            "factors":factors}
        else:
            k=len(cols)
            receipts[name]={"kind":"uncertain_columns_unchanged",
                            "preserved_entry_ids":entry_ids[name][:],
                            "original_count":k,"candidate_count":k}
        count+=k
    need(sum(x["original_count"] for x in receipts.values())==r["real_negative_columns"],
         "compression inventory mismatch")
    ok=count<=b
    return {"status":"normalized_algebraic_reparameterization_only",
            "local_bounds_verified":True,
            "source_mapping_verified":False,
            "formal_replay_verified":False,
            "original_real_negative_count":r["real_negative_columns"],
            "original_literal_count_condition":r["literal_column_count_condition"],
            "candidate_real_negative_count":count,
            "candidate_literal_count_condition":ok,
            "candidate_positive_index_certified":ok,
            "candidate_positive_dimension_lower":n-count if ok else None,
            "candidate_D_metric_margin":F(1) if ok else None,
            "D":r["D"],"node_receipts":receipts}


def verify_source_shaped_count_compression(tree,source,*,expected_cells,
         expected_null_pairs,expected_credits,expected_negative_ids):
    keys(tree,"n bad_dimension nodes negative_columns")
    p=assemble_source_leaves(source,n=tree["n"],expected_cells=expected_cells,
         expected_null_pairs=expected_null_pairs,expected_credits=expected_credits)
    r=verify_local_count_compression({**tree,"leaves":p["leaves"]},
         expected_leaf_ids=p["expected_leaf_ids"],expected_negative_ids=expected_negative_ids)
    r.update({"reference_leaf_recipe_verified":True,
              "upstream_leaf_form_equality_verified":False,
              "derived_leaf_ids":p["expected_leaf_ids"]})
    return r
