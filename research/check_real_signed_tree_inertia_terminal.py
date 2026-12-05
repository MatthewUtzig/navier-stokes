"""Normalized real-point signed-tree to conditional terminal receipt.

The original count-only checker is unchanged as an acceptance path.
This explicit alternative derives its own slack and column input,
rather than accepting a claimed normalized Gram matrix.
"""
from check_real_signed_tree import assemble_real_point_tree, psd, require
from b41_descartes_index import MAX_ROWS, MAX_COLS
from b41_basis_free_terminal_metric import terminal_certificate


def strings(A):
    return None if A is None else [[str(x) for x in row] for row in A]


def verify_tree_terminal(data, tau, L, gauge=()):
    # This alternative is intentionally bounded more tightly than the
    # legacy dense point checker.
    require(type(data) is dict, "tree object required")
    n,b=data.get("n"),data.get("bad_dimension")
    require(type(n) is int and 1<=n<=MAX_ROWS, "inertia row cap")
    require(type(b) is int and 0<=b<n, "nonempty slaved space required")
    require(type(data.get("negative_columns")) is list and
            len(data["negative_columns"])<=MAX_COLS, "inertia column cap")
    require(len(L)==n-b, "state slaved dimension disagrees with tree")
    require(all(type(i) is int and 0<=i<n-b for i in gauge) and
            len(set(gauge))==len(gauge), "invalid gauge indices")
    a=assemble_real_point_tree(data)
    H,T=a["root_form"],a["total_form"]
    # Independent exact global cross-check of the telescoping bound.
    require(psd([[T[i][j]-H[i][j] for j in range(n)] for i in range(n)]),
            "assembled root-to-total comparison failed")
    require(all(H[i][j]==0 for i in gauge for j in range(n)),
            "root gauge independence failed")
    # No separate global column table; retain order and multiplicity
    # of the columns already used in local signed row checks.
    Y=[[(c[i],c[i]) for c in a["global_columns"]] for i in range(n)]
    r=terminal_certificate(a["slack_sum"],Y,tau,L,gauge)
    return {
        "status":"reference-only-verified" if r["pass_certificate"] else "inconclusive",
        "local_real_point_conditions_verified":True,
        "root_to_total_psd_verified":True,
        "root_gauge_independence_verified":True,
        "actual_IsState_verified":False,
        "upstream_mapping_verified":False,
        "dispatch_authorized":False,
        "negative_column_count":len(a["global_columns"]),
        "legacy_column_count_pass":len(a["global_columns"])<=b,
        "slack_sum":[str(x) for x in a["slack_sum"]],
        "root_form":strings(H),"total_form":strings(T),
        "row_costs":a["row_costs"],
        "bad_index_upper":r["bad_index_upper"],
        "retained_slaved_indices":r["retained_slaved_indices"],
        "Q_lower_metric":strings(r["Q_lower_metric"]),
        "strict_if_nonzero_retained_state":r["strict_if_nonzero_retained_state"],
    }
