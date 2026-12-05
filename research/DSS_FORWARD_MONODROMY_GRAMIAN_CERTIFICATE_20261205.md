# Forward-only monodromy and Gramian certificate for a periodic Gaussian width

Date: 2026-12-05. Conditional finite-dimensional certificate, not a PDE proof. Extends merged PR #594 and the Gaussian sequence #557, #569. Targeted overlap check inspected the existing monodromy-gap and Hermitian PSD notes; the relevant real sign-corner technique is already used by Moana PR #510. This work applies that technique to forward covariance bounds, not a claim of inventing interval PSD.

## Derivation

In the notation of PR #594, at a fixed phase s, let M=Phi(s+L,s), and let Q=4nu int_s^(s+L) Phi(s+L,t) Phi(s+L,t)^T dt. Both may be obtained by forward ODE integration: X'=B X, X(s)=I; Y'=B Y+Y B^T+4nu I, Y(s)=0, with M=X(s+L), Q=Y(s+L). These are identities, not numerical provenance.

Suppose a rational SPD metric P and rational scalars 0<q<1, r>1, 0<m<=c satisfy
P <= q M P M^T, M P M^T <= r P, m P <= Q <= c P,
in Loewner order. The first inequality implies M is invertible. Congruence by N=M^(-1) gives (1/r) P <= N P N^T <= q P, so N is stable. The periodic covariance C solves M C M^T-C=Q and is uniquely
C=sum_(k>=1) N^k Q (N^T)^k.
Iterate the metric inequalities and sum geometric series to get
(m/(r-1)) P <= C <= (c q/(1-q)) P.
The width A=C^(-1) therefore obeys
((1-q)/(c q)) P^(-1) <= A <= ((r-1)/m) P^(-1).
The covariance tail after n terms is positive semidefinite and bounded above by [c q/(1-q)] q^n P. These bounds require no numerical matrix inversion at all. They are phase-specific; a whole-period certificate must enclose all required phases and any derived derivatives.

## Exact rational verifier

Input is a dictionary with schema navier_stokes.forward_monodromy_gramian.v1, monodromy (3x3 real interval matrix), forward_gramian (3x3 symmetric interval matrix), metric (exact rational symmetric 3x3 matrix), and q,r,m,c. Intervals are two-element lists of integer or exact rational-string endpoints; floats and malformed or reversed intervals are rejected. The caller must supply genuine ODE enclosures, not just sample values.

The code computes an interval box for M P M^T, grouping its diagonal terms to use exact interval squares. It verifies the four Loewner inequalities on the resulting symmetric independent boxes. For any real vector x, the least possible quadratic form over a symmetric interval box is obtained by choosing diagonal lower endpoints and the off-diagonal lower endpoint when x_i x_j>=0, upper otherwise. Thus all box matrices are PSD iff every sign-product corner is PSD. In 3D, fixing the first sign positive leaves only four corners. Each corner is checked by all principal minors with Fraction arithmetic. Dependency loss in the product enclosure can cause INCONCLUSIVE, never a false positive if the supplied ODE boxes are valid. A failed box check is not a counterexample to the actual ODE.

On CERTIFIED, scales are rational strings relative to P and P^(-1); tail_factor times tail_ratio^n bounds the n-term covariance tail relative to P. The verifier always leaves source_enclosures_verified=false, full_pde_certificate_verified=false, dispatch_authorized=false. It is a small reference implementation for the research tree, not a deployed Moana scheduler or a full interval ODE solver.

Run offline: python3 -B research/test_dss_forward_monodromy_gramian.py

## Validation and limitations

11 unittest methods passed locally, including exact diagonal width, a nonnormal forward monodromy, interval widths, malformed inputs, failed inequalities, sign-corner versus all independent endpoint checks, and 512 endpoint combinations of a test matrix box. The checker does not establish the enclosures M,Q for a real profile, the nonlinear remainder sign/debt, a nonzero exact velocity, or finite-energy reconstruction. No worker dispatch, remote build, or live role changes.
