# Exact normalized high-frequency tail budget linkage

For the declared resolved labels, this checker implements TailBand.tailGain,
TailBudget.Holds and the scalar budget/cost gates of Assembly.TailConditions
in lean/CellLayerChallenge.lean. It composes with cell_head_top_link.py.

For degree Q >= 1, absolute angular frequency k, write V=velTailGain,
H=hessTailGain, G=curlTailGain. These are positive exact rationals on a
nondegenerate rational cell. The radial eigenvalue at j is j(j+2) on an
axis cell and j(j+1) elsewhere, multiplied by (2/dr)^2. The height
eigenvalue is j(j+1)(2/dz)^2. The tail gain uses innerRadius=1 on the
axis and r1 off-axis, together with max(k-shift,0)^2/r2.

Let A=gradAbsorb+gradPotential+gradLeak+globalLeak,
C=max(curlAbsorb-curlGradFloor*G,0), U=max(velAbsorb+velPotential+velLeak,0).
The exact available Hessian margin is

    M = hessFloor*H - A - 2*C - U/V.

The budget holds exactly when M>=0; with all other quantities fixed,
V*M is the maximum additional nonnegative velocity charge consistent
with this inequality (not a claim about the other coupled gates).
The checker verifies the three separate cost ceilings and that the
top-block velocity multiplier is precisely U, not an independently
chosen value. Row costs come directly from the already checked
row Gram data. Degree and angular frequency come from the earlier
cell-link inventory. Floor equality is checked against declared
leaf floors; this does not establish the actual IsLeafValues bound.

Input: schema navier_stokes.cell_tail_budget_link.v1, cell_link (the
prior complete cell_head_top_link.v1), and labels, exactly one entry per
declared resolved label. Each entry has label, budget (ten named snake_case
rational fields), leaf_hess_floor, leaf_curl_floor and four nonnegative
potential/pairing cost fields. See BUDGET and COSTS in the checker.
All rational input strings use the existing canonical representation.
This restricts normalized potential/pairing costs to nonnegative values.

Run python3 research/cell_tail_budget_link.py certificate.json.
CERTIFIED means the declared local scalar gates and preceding normalized
matrix/linkage gates passed. It does not establish actual leaf floors,
global source-field correspondence, complete cell coverage, or blow-up.
