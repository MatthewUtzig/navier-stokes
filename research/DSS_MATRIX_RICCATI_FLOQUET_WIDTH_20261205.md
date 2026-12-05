# Matrix Gaussian Riccati width from expansive Floquet monodromy

Date: 2026-12-05. Status: conditional mathematical construction of an auxiliary Gaussian weight, not a construction of a Navier-Stokes profile. Extends merged PRs #557 and #569. Branch base observed ab7b727ae85c9b42e1d214ba662d38f512bf9f62. Targeted filename and recent open-PR overlap check found no competing matrix Riccati width result; not an exhaustive audit.

## 1. Exact equivalence for a periodic matrix width

Let nu>0, period L>0, and B(s) a continuous real L-periodic 3x3 matrix. Let Phi(t,s) be the transition matrix of x'=B(t)x from s to t, including backward times, and M_s=Phi(s+L,s). Then the symmetric matrix Riccati equation
A'=4nu A^2-A B-B^T A
has a positive definite L-periodic solution A if and only if every eigenvalue of M_s has modulus greater than 1. When it exists the solution is unique among positive definite periodic matrices.

Proof: write C=A^(-1). Then C'=B C+C B^T-4nu I. Under expansive monodromy the backward transition is exponentially decaying across periods. In fact N_s=M_s^(-1), and
Phi(s,s+kL+t)=N_s^k Phi(s,s+t), 0<=t<L.
Since the spectral radius of N_s is less than 1, its powers decay geometrically up to a constant (choose any geometric rate strictly between its spectral radius and 1). Thus
C(s)=4nu int_s^infinity Phi(s,t)Phi(s,t)^T dt
is finite, positive definite, periodic, and differentiating gives C'=B C+C B^T-4nu I. Positivity follows from the invertibility of every transition matrix. Any other periodic C differs by a homogeneous solution H'=B H+H B^T, so H(s)=M_s H(s) M_s^T. Repeated multiplication by inverse powers forces H=0.

Conversely a positive periodic C yields, by variation of constants,
M_s C(s) M_s^T-C(s)=4nu int_s^(s+L) Phi(s+L,t)Phi(s+L,t)^T dt > 0
in the positive-definite order. Test on a possibly complex eigenvector of M_s^T to get (|lambda|^2-1) v* C(s) v>0. Hence all multipliers satisfy |lambda|>1. No sign of the instantaneous symmetric part of B is required. The derivative of log det C equals 2 tr B-4nu tr A, so
nu mean_s tr A = (mean_s tr B)/2.
When B=d(s)I this recovers the scalar periodic Riccati solution in PR #569.

## 2. Finite interval certificate for the future covariance

Let C0(s)=4nu int_s^(s+L) Phi(s,t)Phi(s,t)^T dt. Then C=sum_(k>=0) N_s^k C0 (N_s^T)^k. A finite interval verifier can supply P positive definite, 0<=q<1, c>=0 with
N_s P N_s^T <= q P, C0 <= c P,
in the positive-semidefinite order. These inequalities imply the exact enclosure
0 <= C - sum_(k=0)^(n-1) N_s^k C0 (N_s^T)^k <= c q^n/(1-q) P.
The result follows by induction and the geometric sum. Such a contraction metric exists when the inverse monodromy is stable, e.g. P=sum_(k>=0) N_s^k (N_s^T)^k solves P-N_s P N_s^T=I. For a numerical candidate, enclose Phi, N_s and C0 using rigorous ODE intervals and verify the matrix inequalities, including strict positivity; point samples or floating eigenvalues alone are not certificates. This construction handles nonnormal inverse monodromy even if its Euclidean operator norm exceeds 1.

## 3. DSS vorticity consequence and center-defect identity

Use the backward similarity variables and arbitrary periodic moving center c(s) of PR #569. Let V=Omega(c+r,s), W=U(c+r,s)-U(c,s), h=c/2+U(c,s)-c'. Decompose the drift
r/2+W+h = B(s)r + N(r,s) + h
where N=W+(I/2-B)r. N need not have zero divergence; the total drift has divergence 3/2. Assume the same smoothness and Gaussian integrability as in PR #557, e.g. polynomial growth of all fields/derivatives used. Let A_* be the positive periodic Riccati width from section 1, set A_theta=theta A_* for 0<theta<1, and rho=exp(-r^T A_theta r). As in PR #557, the exact weighted vorticity identity has a transport debt
delta = r^T A_theta N + r^T Q r + r^T A_theta h,
Q=A_theta'/2+sym(A_theta B)-2nu A_theta^2=2nu theta(1-theta) A_*^2 >0.
The center linear term completes the square:
r^T Q r+r^T A_theta h >= -h^T A_theta Q^(-1) A_theta h/4
= -theta |h|^2/[8nu(1-theta)].
This penalty is the same as the scalar result even for noncommuting phase-dependent matrices. It uses no commutation between B, A_* and A_*'.

Let E_theta=int rho |V|^2, F_theta=||R||_{L2(rho)}, sigma(s) bound lambda_max(S), H=mean |h|^2, and let Dneg_theta=theta int rho |V|^2 max(-r^T A_* N,0). Use the directional Gaussian Poincare bound of PR #557: in any measurable orthonormal eigenframe of A_* with eigenvalues a_i, beta_i is the squared normalized conditional-mean fraction in coordinate i, so nu D/E>=2nu theta sum_i a_i(1-beta_i). For positive periodic E_theta the logarithmic energy identity gives
mean sigma + mean(F_theta/sqrt(E_theta)) + mean(Dneg_theta/E_theta)
>= 1/4 + theta nu mean[tr A_*+2 sum_i a_i(1-beta_i)] - theta H/[8nu(1-theta)].
The bound is meaningful with measured signed remainder debt, not an assumption that any linearization has nonnegative remainder.

If R=0 and r^T A_* N>=0, and the a_i-weighted mean of beta_i is bounded by Bbeta in [0,1] uniformly in theta (Bbeta=1 always), then K=(3-2 Bbeta) mean(tr B)/2>0. Optimizing as in PR #569 yields
mean sigma >= 1/4 + [max(sqrt(K)-sqrt(H/(8nu)),0)]^2.
If h=0, theta=1 is allowed directly. Without the sign/uniform-mean assumptions keep the fixed-theta debt inequality.

Important divergence constraint: integrating div(rho N) at any fixed phase gives
2 int rho r^T A_* N = (3/2-tr B) int rho / theta.
Thus a globally nonnegative metric remainder requires tr B<=3/2. In particular, choosing B=I/2+grad U(c,s) gives tr B=3/2, and nonnegative metric remainder would force r^T A_* N=0 everywhere by smoothness. A generic incompressible remainder cannot be assumed to satisfy that sign; the negative-debt term is essential. This is a necessary audit check, not a new closure assumption.

## 4. Validation and remaining obligations

The local exact-rational checker validates 27 matrix inverse/Riccati/trace identities, 81 scaled positive-definite margins, 486 square-completion cases and 16 nonnormal discrete Lyapunov-tail enclosures. It uses only Python Fraction, verifies a nonnormal example with exact contraction metric, and does not run ODE integration, construct a PDE profile, certify the Floquet multipliers of a real candidate, establish the remainder sign, or verify finite-energy reconstruction. The analytic future-integral and monodromy proofs above are separate from the algebra regression. No fleet jobs or live policy changes.
