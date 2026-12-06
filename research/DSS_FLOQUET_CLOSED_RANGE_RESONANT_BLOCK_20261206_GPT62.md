# Exact closed-range theorem for the C19 half-period Floquet transport operator

**Date:** 2026-12-06
**Parent revision:** beae72d1527ce327def1b467f80e695db44ac5cb
**Scope:** linear transport/rotation block only. This is a spectral audit lemma, not a Navier–Stokes profile existence or blow-up theorem.

## 1. Fourier model

Let the similarity-time circle have period S. Assume the C19 angular restriction and the half-period relative return described in `DSS_C19_MODE_RESOLVED_FLOQUET_GAP_20261206.md`. In the co-moving frame write
[
Z(s)=sum_{q,jinmathbb Z} z_{qj}e^{4pi iqs/S}Phi_{19j}.
]
The co-moving transport/rotation operator is (D=partial_s+Omega A), with (Omega=2pi/(19S)) and (APhi_n=inPhi_n), using the convention that the co-moving angular action contributes (2pi j/S). Thus
[
D Z=sum_{q,j} irac{2pi}{S}(2q+j)z_{qj}e^{4pi iqs/S}Phi_{19j}.
]
Set (m(q,j)=2q+j).

Let (mathcal H=ell^2(mathbb Z^2)) in this orthonormal Fourier basis, and define the closed diagonal operator
[
mathcal D(D)={z:sum_{q,j}(1+m(q,j)^2)|z_{qj}|^2<infty}.
]
Then (D:mathcal D(D)	omathcal H) is skew-adjoint up to the conventional factor (i), with multiplier (i(2pi/S)m).

## 2. Kernel, range, and closed range

The kernel is exactly
[
ker D=overline{operatorname{span}}{e_{qj}:2q+j=0}
=overline{operatorname{span}}{e_{-j/2,j}:jin2mathbb Z}.
]
It is infinite-dimensional. Since the multiplier is real times (i), the orthogonal complement of the range is also (ker D^*=ker D). Moreover, the nonzero multiplier is bounded away from zero by (2pi/S). Therefore
[
operatorname{Ran}D=(ker D)^perp
]
and the range is closed. In particular, (D) is **not Fredholm**: both its kernel and cokernel are infinite-dimensional.

This is an important correction to a common misuse of a “spectral gap”: the nonresonant inverse exists only after removing the entire infinite-dimensional resonant sector. A global gap does not make the full operator invertible or Fredholm.

## 3. Sharp parity-resolved inverse estimates

For fixed angular index (j), (m=2q+j) has the parity of (j).

- If (j) is odd, (m) is odd and (|m|ge1), so (|D|^{-1}) has sharp multiplier bound (S/(2pi)).
- If (j) is even and the resonance (m=0) is removed, then (m) is a nonzero even integer and (|m|ge2), so the sharp bound is (S/(4pi)).

Writing (P_{m odd}) and (P_{m even}) for angular parity projections and (P_{m res}) for (m=0),
[
|D^{-1}P_{m odd}|_{mathcal H	omathcal H}=rac S{2pi},qquad
|D^{-1}P_{m even}(I-P_{m res})|_{mathcal H	omathcal H}=rac S{4pi}.
]
The equalities are attained at (|m|=1) and (|m|=2), respectively.

## 4. Perturbation implication

Suppose the full profile linearization is (L=D+K). The diagonal estimate alone does not establish invertibility of (L). At minimum, an argument must:
1. split (mathcal H=ker Doplus(ker D)^perp);
2. solve or constrain the resonant equation on (ker D);
3. establish domain preservation and bounds for the mode-coupling operator (K);
4. prove an appropriate Schur-complement/Fredholm alternative or a relative-bound perturbation theorem on the complement;
5. control coupling from the resonant block into the nonresonant block and back.

A Neumann-series argument on the nonresonant complement is legitimate only after the resonant block is handled and the relevant operator norm is shown to be less than one. The estimate (S/(2pi)) is a bound for the diagonal inverse, not for the inverse of the full Navier–Stokes linearization.

## 5. Consequence for the blow-up programme

This lemma makes the linear spectral bookkeeping more precise, but it does not construct a DSS profile. The infinite-dimensional resonant subspace is the main unresolved obstruction in this transport block. The next mathematically meaningful target is to derive the exact spatial/angular operator induced on that resonant subspace and test whether its pressure and nonlinear couplings admit a coercive estimate, a finite-dimensional reduction, or a Liouville obstruction.

## 6. Reproducibility

Run:
`python3 -B research/check_dss_floquet_closed_range_20261206.py`

The checker validates finite-window parity, resonance, reflection pairing, and sharp lower bounds. The infinite-dimensional kernel/cokernel and closed-range statements follow from the explicit Fourier multiplier argument above, not from finite enumeration.
