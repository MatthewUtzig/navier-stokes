# Exact trace-free cubic bound for a general velocity gradient

## Result

For every real trace-free matrix A in R^(3x3), not merely symmetric A,

    |<A^2,A>_F| <= |A|_F^3 / sqrt(6).

Here <X,Y>_F = tr(X^T Y). This is the pointwise cubic estimate needed when the velocity-gradient matrix is not symmetric. It is stronger in scope than checking only symmetric strain matrices.

## Proof

Write A=S+Omega, where S=(A+A^T)/2 is symmetric trace-free and Omega=(A-A^T)/2 is skew. In three dimensions there is a vector w with Omega x = w cross x, so Omega^2 = w w^T - |w|^2 I and |Omega|_F^2=2|w|^2.

Expanding the Frobenius contraction and using cyclicity of trace, symmetry/skew orthogonality, and tr(S)=0 gives

    <A^2,A>_F = tr(S^3) - tr(S Omega^2)
              = tr(S^3) - w^T S w.

For symmetric trace-free S, the sharp eigenvalue inequalities are

    |tr(S^3)| <= |S|_F^3/sqrt(6),
    ||S||_op <= sqrt(2/3) |S|_F.

Put x=|S|_F and q=|w|^2. Then

    |<A^2,A>| <= x^3/sqrt(6) + sqrt(2/3) x q
               = x^3/sqrt(6) (1+2q/x^2)
               <= x^3/sqrt(6) (1+2q/x^2)^(3/2)
               = (x^2+2q)^(3/2)/sqrt(6)
               = |A|_F^3/sqrt(6).

The x=0 case is immediate. Equality is attained for Omega=0 and S proportional to diag(2,-1,-1), up to orthogonal conjugation and sign.

## Navier-Stokes relevance and limits

For a divergence-free velocity, A=grad u is trace-free pointwise. Thus the cubic stretching contraction can be bounded by the sharp 1/sqrt(6) coefficient without assuming grad u symmetric. This is a local algebraic estimate only: by itself it does not close the enstrophy inequality, control the pressure/nonlocal transfer, or prove regularity or blow-up. It must not be promoted to a PDE singularity result.

## Verification

The companion script checks the decomposition identity and sharp inequality using exact rational arithmetic on all 3x3 matrices with entries in {-1,0,1} and trace zero, plus the sharp equality case. The proof above, rather than finite enumeration, establishes the continuum matrix inequality.
