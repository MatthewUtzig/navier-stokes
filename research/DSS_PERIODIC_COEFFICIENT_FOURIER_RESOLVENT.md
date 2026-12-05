# Fourier resolvent for periodic DSS coefficient equations

Date: 2026-12-05  
Parent: \`DSS_PERIODIC_COEFFICIENT_FORCING_AUDIT.md\`  
Base commit: \`1229358dad089d0fca3cd3a481e49711a4d58473\`  
Status: exact Fourier multiplier lemma; conditional coefficient-level result only.

## Fourier resolvent lemma

Let \(\omega=2\pi/S\), and suppose \(F\) and \(c\) are periodic distributions with Fourier coefficients \(F_n,c_n\), using \(F(s)=\sum_n F_n e^{in\omega s}\). For
\[
\partial_s c+\lambda c=F(s),\qquad c(s+S)=c(s),
\]
coefficientwise,
\[
(\lambda+in\omega)c_n=F_n. \tag{1}
\]

* If \(\lambda\in\mathbb R\setminus\{0\}\), there is exactly one periodic distributional solution and \(c_n=F_n/(\lambda+in\omega)\). For every Sobolev index \(r\),
\[
\|c\|_{H^r(\mathbb T_S)}\le |\lambda|^{-1}\|F\|_{H^r(\mathbb T_S)}.
\]
The solution is stationary iff \(F_n=0\) for every \(n\ne0\). Nonresonance gives a unique periodic response, not stationarity.

* If \(\lambda=0\), periodic solvability is equivalent to \(F_0=0\). The nonzero modes satisfy \(c_n=F_n/(in\omega)\), while \(c_0\) is free. On the mean-zero subspace,
\[
\|c-\bar c\|_{H^{r+1}}\le \omega^{-1}\|F\|_{H^r}.
\]
The free constant is a genuine resonant kernel and needs an additional normalization or matching condition.

These statements hold componentwise for vector/tensor coefficients. For constant finite-dimensional operators, apply spectral decomposition and check their eigenvalues against temporal frequencies.

## Implication for DSS asymptotics

For homogeneous degree \(m\), the similarity-drift eigenvalue is \(\lambda_m=(m+1)/2\). Degree \(-1\) is resonant. Every other degree has nonzero real drift eigenvalue, so its periodic coefficient is uniquely determined by the *full* periodic forcing, but may oscillate whenever that forcing oscillates.

Thus a stationarity induction requires proving that the entire \(F_m(s,\omega)\), including the globally reconstructed pressure coefficient, is independent of similarity time. Periodicity and nonresonance alone are insufficient. At degree \(-1\), the mean-zero compatibility and free constant require separate pressure/divergence/matching information.

## Certificate audit recipe

1. Extract Fourier coefficients of \(F_m(s,\cdot)\) and \(c_m(s,\cdot)\) over a full DSS period.
2. Check \((\lambda_m+in\omega)c_{m,n}-F_{m,n}\) with interval enclosures.
3. For \(m\ne-1\), check the resolvent and \(H^r\) multiplier bound.
4. For \(m=-1\), check mean-zero forcing and independently fix the zero mode.
5. Infer stationarity only after every nonzero temporal Fourier mode of \(F_m\) is shown to vanish.

This upgrades the single-harmonic warning to a mode-by-mode, falsifiable audit.

## Scope

An exact coefficient ODE result only. It does not prove a pure-power expansion exists, establish pressure stationarity, construct a DSS profile, validate a numerical certificate, or prove blow-up/global regularity.

Reproduce with:
\`python3 -B -W error research/check_dss_periodic_coefficient_fourier_resolvent.py\`
