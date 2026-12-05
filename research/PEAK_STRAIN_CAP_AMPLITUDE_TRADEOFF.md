# Peak strain-eigenvalue floor and amplitude-cap tradeoff

**Date:** 2026-12-05  
**Status:** conditional necessary estimate for smooth unforced DSS profiles; no profile or blow-up certified.  
**Dependencies:** `EXPLICIT_SOBOLEV_STRAIN_PROFILE_THRESHOLD.md`, `PERIODIC_PROFILE_ENSTROPHY_POLYNOMIAL_TAIL_AUDIT.md`.

## 1. Profile hypotheses and peak time

Let (W(s,y)) be a nonzero smooth divergence-free solution of the unforced
similarity-profile equation on (mathbb R^3), periodic up to an orthogonal
return map, with the polynomial tails recorded in `lean/README.md).
Write
[
S=	frac12(
abla W+
abla W^{mathsf T}),quad
X(s)=|
abla W(s)|_2,quad
Y(s)=|Delta W(s)|_2.
]
The pointwise gradient-enstrophy identity is
[
	frac12 (X^2)' + 
u Y^2 + N + 	frac14 X^2=0,
]
and the Betchov identity is
[
N=	frac43int_{mathbb R^3}operatorname{tr}(S^3),dy.
]
Since (X^2) is (C^1) and periodic, choose a maximizing time (s_*).
Put (X_*=X(s_*)), (Y_*=Y(s_*)), and (r=Y_*/X_*).
Nontriviality and spatial decay imply (X_*>0) and (Y_*>0).

At (s_*), the two identities give
[
-int_{mathbb R^3}operatorname{tr}(S^3),dy
=	frac34left(
u Y_*^2+	frac14X_*^2ight).
	ag{1}
]

## 2. Sharp pointwise eigenvalue inequality

Let (S) be any symmetric trace-free (3\times3) matrix, with ordered
eigenvalues (lambda_1\geqlambda_2\geqlambda_3) and
(lambda_1+lambda_2+lambda_3=0). Then
[
lambda_1|S|^2+operatorname{tr}(S^3)
=lambda_1(lambda_1-lambda_2)(2lambda_1+lambda_2)geq0.
	ag{2}
]
Indeed, (lambda_1\geq0), (lambda_1-lambda_2\geq0), and
(lambda_2\geqlambda_3=-lambda_1-lambda_2) implies
(2lambda_1+lambda_2\geq3lambda_1/2\geq0).
Thus
[
-operatorname{tr}(S^3)
leqlambda_{max}(S)|S|^2.
	ag{3}
]
The algebraic equality pattern for nonzero (S) is
((lambda_1,lambda_2,lambda_3)=(a,a,-2a)), (a>0).

## 3. Peak strain-eigenvalue floor

Let
[
M_*=operatorname*{ess,sup}_{yinmathbb R^3}
lambda_{max}(S(s_*,y)).
]
The polynomial tails make this finite. Integrating (3), using (1), and
using the divergence-free strain identity
(|S(s_*)|_2^2=X_*^2/2), gives
[
	frac34left(
u Y_*^2+	frac14X_*^2ight)
leq M_*|S(s_*)|_2^2
=	frac12M_*X_*^2.
]
Therefore
[
oxed{
M_*geq	frac38+	frac32
u r^2>	frac38.
}
	ag{4}
]
In particular, every nontrivial profile in this class satisfies
[
oxed{
sup_{s,y}lambda_{max}(S(s,y))>	frac38.
}
	ag{5}
]
The strict inequality follows from (Y_*>0). This strengthens the earlier
period-averaged (1/4) obstruction. It is a necessary condition, not a
construction.

## 4. Joint strain-cap / peak-enstrophy tradeoff

Suppose a candidate profile has a certified global upper bound
[
sup_{s,y}lambda_{max}(S(s,y))leq M_{m cap}.
]
Equation (4) forces (M_{m cap}>3/8) and
[
r^2leqrac{2(M_{m cap}-3/8)}{3
u}.
]
Set (m=M_{m cap}-3/8>0) and
[
r_{m cap}=sqrt{rac{2m}{3
u}},qquad
r_*=sqrt{rac{3}{4
u}}.
]
The explicit amplitude estimate from
`EXPLICIT_SOBOLEV_STRAIN_PROFILE_THRESHOLD.md` is
[
X_*geq C_0^{-1}
left(
u r^{1/2}+	frac14r^{-3/2}ight),
qquad C_0=rac{2}{3^{9/4}pi}.
]
The function in parentheses decreases on (0<r<r_*) and has its global
minimum at (r_*). Since (rleq r_{m cap}), this gives the cap-dependent
necessary bound
[
oxed{
X_*geq C_0^{-1}
u^{3/4}
egin{cases}
displaystyle
left(rac{2m}{3}ight)^{1/4}
+rac14left(rac{3}{2m}ight)^{3/4},
&0<m<rac98,\[1.2em]
displaystyle
rac{2sqrt2}{3^{3/4}},
&mgeqrac98.
end{cases}
}
	ag{6}
]
At (m=9/8), (r_{m cap}=r_*), and the two expressions agree. As
(M_{m cap}downarrow3/8), the first expression diverges. Thus a profile
whose positive strain-eigenvalue cap is close to the universal floor must
have very large peak gradient enstrophy.

## 5. Numerical-candidate rejection tests

A rigorously validated candidate can be rejected if any of the following
holds:

1. Its global upper bound on (lambda_{max}(S)) is at most (3/8).
2. Its certified peak ratio (r=Y_*/X_*) violates
   (M_{m cap}\geq3/8+(3/2)\nu r^2).
3. Its certified peak (X_*) is below the right side of (6) for its
   strain cap (M_{m cap}).

All quantities must refer to the same normalized profile and viscosity.
A sampled maximum is not a certified global cap; use interval bounds or
another rigorous enclosure.

## 6. Scope

This estimate depends on the smooth polynomial-tail profile class, the
pointwise gradient-enstrophy identity, and the Betchov identity. It does
not independently verify the missing interval certificate, prove profile
existence, or establish finite-time blow-up. The algebraic equality case
need not be compatible with a global Navier–Stokes profile.

## 7. Reproduction

Run:

```bash
python3 -B research/check_peak_strain_cap_amplitude_tradeoff.py
```

The companion checker verifies the trace-free eigenvalue factorization,
the cap-to-frequency ratio algebra, and the branch point and matching of
the amplitude-cap envelope. It does not compute a profile or prove the PDE
identities.


## 8. Quantitative strain-superlevel mass

The same peak-time argument gives more than a supremum obstruction. For any
threshold \(\theta<M_{\rm cap}\), the pointwise inequality
\[
\lambda_{\max}(S)\leq\theta+
(\lambda_{\max}(S)-\theta)_+
\]
and (1) imply
\[
\int (\lambda_{\max}(S)-\theta)_+|S|^2\,dy
\geq
\frac34\nu Y_*^2+
\left(\frac{3}{16}-\frac{\theta}{2}\right)X_*^2.
\tag{7}
\]
If the right side is positive, the cap gives
\[
\boxed{
\frac{\displaystyle\int_{\{\lambda_{\max}(S)>\theta\}}|S|^2\,dy}
{\displaystyle\|S\|_2^2}
\geq
\frac{\left(\frac38+\frac32\nu r^2-\theta\right)_+}
{M_{\rm cap}-\theta}.
}
\tag{8}
\]
In particular, at the universal threshold \(\theta=3/8\),
\[
\boxed{
\int_{\{\lambda_{\max}(S)>3/8\}}|S|^2\,dy
\geq\frac{3\nu Y_*^2}{4(M_{\rm cap}-3/8)},
\qquad
\frac{\int_{\{\lambda_{\max}(S)>3/8\}}|S|^2}
{\|S\|_2^2}
\geq\frac{3\nu r^2}{2(M_{\rm cap}-3/8)}.
}
\tag{9}
\]
Thus a candidate cannot satisfy the peak-time identity by concentrating an
arbitrarily small amount of strain energy above \(3/8\) while keeping a
fixed global strain cap. This is a strain-energy-weighted concentration
condition, complementary to the vorticity-weighted tail estimates elsewhere
in the repository.


## 9. Biaxial-extension strain-energy fraction

For trace-free symmetric (3\times3) strain,
\(\det S=\tfrac13\operatorname{tr}(S^3)\). Equation (1) therefore gives
\[
\int(-\det S)_+\,dy
\geq -\int\det S\,dy
=\frac14\left(\nu Y_*^2+\frac14X_*^2\right).
\tag{10}
\]
For trace-free (S), \(\det S<0\) means that two eigenvalues are positive
and one is negative: a biaxial-extension / uniaxial-compression strain
configuration.

On this set, (3) implies
\[
(-\det S)_+
\leq\frac13\lambda_{\max}(S)|S|^2
\leq\frac{M_{\rm cap}}{3}|S|^2.
\]
Consequently any certified global cap gives the strain-energy fraction
\[
\boxed{
\frac{\displaystyle\int_{\{\det S<0\}}|S|^2\,dy}
{\displaystyle\|S\|_2^2}
\geq
\frac{3}{2M_{\rm cap}}
\left(\nu r^2+\frac14\right).
}
\tag{11}
\]
The right side is at most one whenever the cap satisfies the necessary
floor (4). This is a structural concentration condition: the negative
strain-determinant region must carry a definite fraction of the strain
energy at peak enstrophy.
