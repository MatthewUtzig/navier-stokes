# Projection-independent Hilbert-scale bridge for uniform DSS tails
Date: 2026-12-06
Status: rigorous conditional functional-analytic lemma; no Navier–Stokes blow-up claim.

## Theorem
Let H be a Hilbert space in a Hilbert triple H^1 subset H subset H^{-1}. Let
G:[0,P]->H^1 be bounded with sup_t ||G(t)||_{H^1} <= K, and suppose its
distributional time derivative belongs to L-infinity(0,P;H^{-1}) with norm
at most M. Let Q_R be any family of contractions on H (orthogonal
projections are a special case). If
E_R = integral_0^P ||Q_R G(t)||_H^2 dt -> 0,
then
sup_{t in [0,P]} ||Q_R G(t)||_H^2 -> 0.

No boundedness or commutation of Q_R on H^1 or H^{-1} is needed.

## Proof
For s,t, put z=G(t)-G(s). The derivative bound gives
||z||_{H^{-1}} <= M |t-s|, while ||z||_{H^1} <= 2K. Hilbert-scale
interpolation therefore yields
||G(t)-G(s)||_H <= (2 K M)^(1/2) |t-s|^(1/2).
Since Q_R is only used on H and ||Q_R||_{H->H}<=1,
the functions f_R(t)=||Q_R G(t)||_H^2 have the common modulus
|f_R(t)-f_R(s)| <= 2 K (2 K M)^(1/2) |t-s|^(1/2).
If sup_t f_R(t) failed to tend to zero, some epsilon>0, R_n->infinity,
and t_n would satisfy f_{R_n}(t_n)>=epsilon. Choose delta>0 so the
common modulus at delta is <=epsilon/2. The intersection of
[t_n-delta,t_n+delta] with [0,P] has measure at least delta (take
delta<=P/2), hence E_{R_n}>=epsilon*delta/2, contradicting E_R->0.

## Why this is a useful strengthening
The earlier projected interpolation formulation required Q_R to be
uniformly bounded on H^1 and H^{-1}. That requirement is unnecessary:
interpolate the unprojected time increment first, then apply Q_R as an
H-contraction. In particular, sharp physical-space tail multiplication
Q_R=1_{|x|>R} is allowed; it need not preserve H^1 and need not commute
with derivatives. Fourier high-frequency projections are also allowed.

## Navier–Stokes specialization and limits
For vorticity omega=curl u on R^3, the vorticity equation gives, for
sufficiently regular divergence-free solutions,
||partial_t omega||_{H^{-1}} <= C ||omega||_2 ||omega||_{H^1}
+ nu ||omega||_{H^1}.
Thus a uniform H^1 bound on omega and a uniform L2 bound on omega
supply the time derivative hypothesis. Combined with
integrated physical-space tail decay of omega, the theorem gives
uniform-in-phase spatial vorticity-tail tightness. The H^1(omega)
bound is an H^2(u) bound and is not supplied by Leray energy control;
it must never be assumed as a consequence of finite energy or as an
unproved property of a candidate singular profile.

For strain or grad u, the same theorem applies only after deriving the
corresponding H^1 bound and H^{-1} time derivative estimate for that
exact field. L2 continuity of velocity does not automatically transfer
to vorticity or strain.

## Classification
RIGOROUS_LEMMA: projection-independent conditional compactness result.
CONDITIONAL_NS_BRIDGE: applies when the stated field bounds are proved.
NOT_A_BLOWUP_RESULT: no profile existence, singularity, or regularity
claim for arbitrary finite-energy data is established.


## DSS-profile application: account for the similarity drift

The physical-time vorticity estimate above is not, by itself, the time-derivative estimate for a backward DSS profile. In profile variables the equation contains
\[
\nabla\times(\mathcal L W)=\tfrac12(y\cdot\nabla+2)\Omega,
\qquad \Omega=\nabla\times W.
\]
This term must be included. Under the general solenoidal-tail cutoff hypotheses, \(\mathcal L W\in L^2\), so its curl is bounded in \(H^{-1}\) by \(\|\mathcal L W\|_2\). The complete profile-specific derivation and conditional uniform-vorticity-tail corollary are recorded in
\[
\texttt{DSS\_PROFILE\_VORTICITY\_HILBERT\_TAIL\_TIGHTNESS\_20261206.md}.
\]
Do not apply the physical-time estimate directly to the DSS profile while omitting the dilation term.
