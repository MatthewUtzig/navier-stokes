# B.41: weighted off-block coupling debt

The exact frame lower bound extends to nonzero off-block terms. Write R=P^T(C-tau I)P. Fix positive rational weights w_i. For each pair i<j lying in different declared blocks, let b_ij be the maximum absolute tensor Bernstein coefficient of R_ij on the unit square. Thus |R_ij(x,y)|<=b_ij. Define

    d_i = sum_{j outside block(i)} b_ij w_j/w_i,
    B = blockdiag(R_j) - diag(d_i).

For each pair, the weighted Young inequality gives
2 R_ij v_i v_j >= -b_ij [(w_j/w_i) v_i^2 + (w_i/w_j) v_j^2].
Summing proves R >= B in Loewner order at every point. A strictly positive subspace of B is positive for R and maps injectively under P to a positive subspace of C-tau I. Consequently independently verified block index covers of B give the same additive lower bound. No off-block cancellation or spectral computation is assumed. Weights are merely untrusted positive rational witnesses; all debts are reconstructed.

Use schema navier_stokes.polynomial_block_index_debt.v1, with the same fields as the exact block schema plus weights, a list of frame_dimension canonical positive rational strings. Existing exact schema retains its original meaning. Off-block couplings to skipped blocks are still charged. The search and replay caps remain unchanged. If the debt is too large for the block checker, the result is INCONCLUSIVE, not a failure of the mathematical target.

Example R=[[1,2],[2,10]] with singleton blocks: weights (3,1) give debts (2/3,6), leaving positive diagonal (1/3,4). Uniform weights do not certify both directions. Replacing R_12 by 2-4x gives the same rigorous bound. Six focused regressions also check impossible positive indices, exact frame compatibility, skipped block debt and malformed weights.

No actual PDE correspondence, upstream certificate, runtime dispatch or full proof claim.
