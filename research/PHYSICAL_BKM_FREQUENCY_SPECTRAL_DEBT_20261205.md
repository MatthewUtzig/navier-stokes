# Physical BKM receipts from the Dirichlet quotient and spectral separation

Date: 2026-12-05. Classification: conditional theorem and exact rational
arithmetic checker. This is a receipt source for PRs #546 and #550,
not a construction of a singular solution. No forcing is introduced.

## 1. Physical-time identity

Consider a smooth finite-energy incompressible solution of the unforced
3D Navier-Stokes equations with viscosity nu>0 on R^3 (sufficient decay)
or T^3. On a compact pre-terminal time interval [a,b], suppose E and Z
below are positive and all displayed integrations by parts are justified.

Write omega=curl u, S=(grad u+grad u^T)/2, g=||omega||_infty,

    E=||u||_2^2, Z=||omega||_2^2=||grad u||_2^2,
    P=||grad omega||_2^2=||Delta u||_2^2, q=Z/E,
    X=integral omega dot S omega.

The energy and enstrophy identities are E'=-2 nu Z and
Z'=2 X-2 nu P. Incompressibility and integration by parts give
||S||_2^2=Z/2. Since S is symmetric and trace-free, for any unit vector e,

    |e^T S e| <= ||S||_F ||ee^T-I/3||_F = sqrt(2/3)||S||_F.

Consequently |X| <= sqrt(2/3) g ||S||_2 ||omega||_2 = g Z/sqrt(3).
Differentiation of log q and the Cauchy inequality Z^2<=EP yield

    (log q)' = 2 X/Z - 2 nu (P/Z-q),
    P/Z-q >= 0.

In particular, integrating the identity and the upper bound on X proves

    integral_a^b g dt >= sqrt(3) [ (1/2) log(q(b)/q(a))
                                  + nu integral_a^b (P/Z-q) dt ].

The maximum of the right side and zero is also a valid bound.
This is a physical-time inequality along the *actual* PDE trajectory.
It needs no DSS ansatz, numerical approximation or guessed stretching
sign. Compared with the enstrophy-only endpoint estimate, log q includes
kinetic-energy loss and the dissipative frequency variance. These terms
must be used together; an independently added energy-loss term would
double count. Growth of q without bound along times approaching T
suffices for BKM divergence under the stated hypotheses, but the
existence of such growth has not been established.

## 2. Sharp abstract spectral-separation improvement

Normalize the Fourier kinetic-energy spectral measure to probability,
using lambda=|xi|^2 (or the corresponding periodic Laplace eigenvalue).
Its mean is q and its second moment is P/E. Thus

    P/Z-q = Var(lambda)/q.

Suppose certified fractions alpha and beta of kinetic energy lie in
lambda<=L and lambda>=H respectively, 0<=L<H, alpha,beta>=0 and
alpha+beta<=1. Then, if alpha+beta>0,

    Var(lambda) >= alpha*beta/(alpha+beta) * (H-L)^2.

Indeed let the two actual band masses be A>=alpha and B>=beta and
their conditional means m_L<=L and m_H>=H. For positive A,B, Jensen
gives Var(lambda)>=A(m_L-q)^2+B(m_H-q)^2, which by completing the square
is at least A*B/(A+B)*(m_H-m_L)^2. The factor A*B/(A+B) is increasing
in each argument. If either certified mass is zero, use the trivial
zero lower bound; if both are zero, also define the factor as zero.

This constant is sharp for abstract probability measures: assign
masses alpha and beta to L and H and put the remaining mass at
(alpha*L+beta*H)/(alpha+beta). For positive alpha,beta the remaining
mass lies strictly between the bands, at the resulting mean.
This is not a claim that such a spectral probability is a PDE solution.

The usual independent-pair argument gives only alpha*beta*(H-L)^2.
The improved coefficient gains a factor 1/(alpha+beta), e.g. five
when each certified band contains 10% of energy.

If the same band lower bounds and q<=Q hold almost everywhere on a
physical interval of length d, then

    integral (P/Z-q) dt >= d*alpha*beta*(H-L)^2/((alpha+beta)*Q).

Use this debt in the first inequality. Independent certified lower
bounds on the debt from other methods are also allowed, taking the
maximum rather than adding bounds on the same quantity.

## 3. Exact arithmetic receipt

The companion Python helper accepts positive rational upper q(a),
positive lower q(b), positive nu and a nonnegative independently
verified lower bound on the integrated spectral debt. It replaces the
endpoint ratio by its conservative lower ratio. For r>0, reduce
r=2^k y, 1<=y<2, and set z=(y-1)/(y+1). The log expansion is

    log y = 2 sum_{j>=0} z^(2j+1)/(2j+1).

The first N terms are a lower bound and the nonnegative remainder is
at most 2*z^(2N+1)/((2N+1)*(1-z^2)). Apply the same enclosure to log 2,
reversing its endpoints when multiplying by negative k. Round the
result outward on a dyadic 2^-40 grid. If the final bracket is
positive, multiply its lower bound by 265/153<sqrt(3) and round down.
Otherwise return zero; this avoids using a lower multiplier on a
negative expression. All arithmetic is fractions and integers.

The resulting nonnegative mass can be encoded as a lower receipt
with unit weight on [a,b] in the common physical-grid adapter.
A real independent verifier must certify endpoint and spectral
enclosures, the full actual trajectory scope and the proof artifacts
before approval. Do not invent approvals from these arithmetic tests.
If a sequence of verified receipts gives divergent aggregate lower
bounds on physical BKM mass, then the continuation criterion applies.
Finite receipts alone do not establish blow-up.

Run from research/:

    python3 -B -m unittest -v test_frequency_bkm_receipt

The implementation is a lightweight pure Python reference. No
profiling evidence justifies a Zig port yet; no runtime is deployed.
