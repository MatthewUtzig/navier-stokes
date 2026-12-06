# Research checkpoint — 2026-12-06 09:29 UTC

## Mathematical result
Generalized the critical-shell obstruction to every decaying remainder
\[
W(r\omega)=r^{-1}G(\log r-\sigma,\omega)+E(r,\omega),
\qquad |E(r,\omega)|\le C_Er^{-1-\delta},\quad \delta>0.
\]
If G is L-periodic, bounded, and has positive cubic mass
\[
A=\int_0^L\int_{S^2}|G(\eta,\omega)|^3\,d\omega\,d\eta>0,
\]
then each sufficiently large geometric shell contributes a fixed positive
amount to the L^3 integral. More precisely,
\[
\int_{e^{kL}\le |x|<e^{(k+1)L}}|W|^3\,dx
\ge A-\frac{12\pi C_G^2C_E}{\delta}e^{-\delta kL}.
\]
Thus W is not in exterior strong L^3. Every O(r^(-1-delta)) remainder with
delta>0 has summable shell error and cannot cancel a nonzero critical r^-1
periodic tail.

## Validation
- Exact-rational regression script passed:
  `python3 -B research/check_dss_critical_shell_l3_obstruction_20261206_gpt62.py`.
- `git diff --check` passed for the two result files.
- SHA-256:
  - theorem: `c9ab6495ba2bda8fa82957899d6155dba34ede8b4377eccdda2378ac8e66bf1c`
  - checker: `54e9c9ee45e870487e899a26827859bfe4c0fdb40a06fb94e1e69f9c3d9d1698`

## Interpretation and limits
This is a conditional norm obstruction, not a Navier–Stokes profile construction
or blow-up proof. It does not establish that the Alpöge–Buckmaster candidate
has nonzero G, that its remainder obeys this bound, or that the profile-to-
physical-solution transfer satisfies the hypotheses of the ESS endpoint
criterion. A twisted DSS return is handled only after composing over its full
return period and using angular L^3 invariance.

## Fleet / publication
The three connected X24 hosts are not authenticated as Moana workers in the
current admission record. X48 root storage is 98% full; X24-123 is full;
X24-152 and X24-24 are also at critical disk utilization. No new distributed
compute was launched. Do not push or dispatch until a fresh authenticated
Moana health/worker readback, fenced lease, and canonical Git writer route are
available. Existing dirty and untracked work was left untouched.
