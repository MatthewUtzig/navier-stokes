# Factorized exact mode-block evaluation

The formal Assembly.modeBlockForm is energyForm with hessFloor and
curlHessFloor and tailShift=0, plus lowSlotForm. The preceding monic
component and low-slot reconstructions provide a common scale for the
low strain coefficients. For each of the nine strain components let
x_ab contain scaled low coefficients and the four abstract scaled face
row values. Write D and A for the reconstructed derivative and angular
scalar forms. Let T_k act on these nine vectors by angularComb:
(T_k x)_ab = i*k*x_ab - sum_c frameTurn(c,b)*x_ac
                       - sum_c frameTurn(c,a)*x_cb.
Let C_i be contraction by permSign(i,b,a) as in curlArray.

The exact factorized quadratic value is

    hessFloor * sum_ab (x_ab* D x_ab + (T_k x)_ab* A (T_k x)_ab)
  + curlHessFloor * sum_i ((C_i x)* D (C_i x)
                           + (C_i T_k x)* A (C_i T_k x))
  + y* S_scaled y,

where y comprises the nine low strain inventories and three low
velocity inventories, and S_scaled is the rational congruence of the
full local low-slot matrix. The expression follows from linearity of
lowRow, strainFaceRow contractions, angularArray and formOfRows.
The common scales commute with the component contractions. The
formula is an exact identity for every abstract vector, so polarization
would recover all matrix entries without evaluating irrational
orthonormal polynomials.

The checker verifies both prior complete declared matrix blocks and
recomputes the above value for a supplied rational complex vector. This
is not a PSD test for the whole modeBlockForm or a proof of the actual
datum-to-face-row transformation. The latter and all cross-form
coordinate transformations remain required for certificate linkage.

Schema navier_stokes.cell_rational_mode_block.v1:
component, low_slot (prior certificates of identical cell/degree),
azimuth_order, mode (k=order*mode), hess_floor>0, curl_hess_floor>=0,
strain (nine complex rational vectors in the component coordinate order),
velocity (three vectors of degree^2 low coefficients), claimed_value.
Each complex entry is [re,im] in canonical rational strings.
Run python3 research/cell_rational_mode_block.py certificate.json.
