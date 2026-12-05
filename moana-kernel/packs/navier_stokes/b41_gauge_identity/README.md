# B.41 exact gauge identity — experimental Moana reference pack

For the signed-tree root form H(t)=G(t)-Y(t)Y(t)^T, G is the
root-front plus aggregate pivot gains, Y contains all realified columns.
Assume an exact shared-parameter model

    Y(t)=sum_{s=-1}^{p-1} t_s Y_s,  t_{-1}=1,
    G(t)=sum_{-1<=s<=t<p} t_s t_t G_st.

For a gauge index i and every j, the coefficient of the monomial
t_s t_t in H_ij is G_st[i,j] minus
(Y_s Y_t^T + Y_t Y_s^T)[i,j] for s!=t, or
(Y_s Y_s^T)[i,j] for s=t. Checking that each coefficient is zero
proves exact gauge-row/column independence for all real parameters.
Symmetric upper-triangular storage is used for G.
If the parameter domain has nonempty interior, polynomial identity
is also necessary for independence uniformly on that domain.

Unlike midpoint checks or intervals containing zero, this supports
exact cancellation of correlated uncertain terms. A nonzero coefficient
refutes the polynomial identity, not necessarily independence at a
particular parameter value. Parameterization provenance is external.

Schema uses sparse exact rational terms:
front_gain_terms=[i,j,s,t,coefficient], i<=j, s<=t;
column_terms=[i,column,s,coefficient]; omitted terms are exactly zero,
not unknown. -1 denotes the constant parameter 1. Gauge indices must
be slaved coordinates. All coefficient strings must be canonical.
Bounds: n<=12, m<=16, p<=4, finite byte and term caps.

Run python3 -B verify.py certificate.json, or the focused regression
python3 -B moana-kernel/tests/test_b41_gauge_identity.py from repo root.

This pack checks the identity only. It does not verify root-front
PSD, pivot positivity, local inequalities, the exact state map,
or the actual upstream certificate. It is unsigned, preflight-only,
with no network/native build/remote dispatch; Zig backend disabled
pending profiling and exact-equivalence validation.
