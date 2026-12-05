# Finite Fourier spectrum for DSS coefficient forcing
Date: 2026-12-05
Status: exact finite-mode ODE lemma; conditional coefficient analysis only.

For `c' + lambda*c = F`, expand a smooth periodic forcing in Fourier modes with fundamental frequency `omega`:

`F(s)=F_0 + sum_k (A_k cos(k omega s)+B_k sin(k omega s))`.

For `lambda != 0`, the unique periodic response has mean `F_0/lambda` and mode coefficients

`a_k=(lambda*A_k-k*omega*B_k)/(lambda^2+(k*omega)^2)`,
`b_k=(k*omega*A_k+lambda*B_k)/(lambda^2+(k*omega)^2)`.

For `lambda=0`, periodic solvability requires `F_0=0`; the mean of `c` is then unconstrained by this scalar equation, while each nonzero mode has `a_k=-B_k/(k*omega)` and `b_k=A_k/(k*omega)`. Thus even at resonance, mean-zero nonconstant forcing admits nonstationary periodic coefficients. A nonzero mean instead causes secular drift.

This mode-by-mode resolvent is the exact statement needed to audit a formal DSS coefficient hierarchy: stationarity follows from a time-independent right-hand side at nonresonant degrees, not from periodicity alone. At the resonant degree, one must separately prove zero mean and eliminate all oscillatory forcing, or supply additional PDE/pressure constraints.

The companion checker uses `fractions.Fraction` to verify the transfer matrix for several harmonics, the constant mode, and the resonant mean obstruction. It is an algebraic regression, not a proof of profile existence, asymptotic expansion convergence, or blow-up.
