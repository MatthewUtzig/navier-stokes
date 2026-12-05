# Sharp affine-covariant mass interpolation on R^5 (Q5/R5)

**Status:** R1 analytic corollary with exact-rational p=2 constant regression. Not formally verified and not a Navier–Stokes blow-up proof.

## Theorem

Let p>1, q=p-1, d=7p-5. Let f>=0 on R^5 have finite positive mass
[
M=\int_{\mathbb R^5}f,
qquad
\mu=M^{-1}\int_{\mathbb R^5}x f(x)\,dx,
]
and positive-definite unnormalized covariance matrix
[
S=\int_{\mathbb R^5}(x-\mu)(x-\mu)^T f(x)\,dx.
]
Let
[
A_0=\pi^{5/2}\frac{\Gamma(1+1/q)}{\Gamma(7/2+1/q)}.
]
Then the sharp affine-covariant inequality is
[
\boxed{
\int_{\mathbb R^5}f^p
\ge
\frac{2p}{d}
\left[\frac{(q/d)^{5/2}}{A_0}\right]^q
\frac{M^{d/2}}{(\det S)^{q/2}}.
}
\tag{1}
]
Writing the normalized covariance as C=S/M gives the equivalent form
[
\int f^p
\ge
\frac{2p}{d}
\left[\frac{(q/d)^{5/2}}{A_0}\right]^q
\frac{M^p}{(\det C)^{q/2}}.
\tag{2}
]

Equality is attained by an ellipsoidal profile. With
[
R^2=\frac{d}{qM},
qquad
a=\frac{M}{A_0R^5},
]
one optimizer is
[
f_*(x)=\frac{a}{\sqrt{\det S}}
\left(1-\frac{(x-\mu)^TS^{-1}(x-\mu)}{R^2}\right)_+^{1/q}.
\tag{3}
]

## Proof by whitening

Set y=S^{-1/2}(x-mu) and
[
g(y)=\sqrt{\det S}\,f(\mu+S^{1/2}y).
]
The change of variables gives
[
\int g=M,\qquad
\int yy^Tg(y)\,dy=I_5,\qquad
\int |y|^2g(y)\,dy=5.
]
It also gives
[
\int g^p=(\det S)^{q/2}\int f^p.
]
For any nonnegative density h on R^5 with mass M and total second moment J=\int|y|^2h, the isotropic inequality is
[
\int h^p\ge
\frac{2p}{d}
\left[\frac{(5q/d)^{5/2}}{A_0}\right]^q
\frac{M^{d/2}}{J^{5q/2}}.
]
Apply this to g, for which J=5. The factors of 5 cancel, yielding (1). The radial optimizer for g transforms into (3), proving sharpness.

## Relation to the radial/axial block-moment inequality

Split x=(X,z), with X in R^4. Let
[
J_r=\int |X-\mu_X|^2f,qquad
J_z=\int (z-\mu_z)^2f.
]
Write S in corresponding 4+1 block form. Fischer's determinant inequality and AM-GM give
[
\det S\le \det(S_{XX})S_{zz}
\le (J_r/4)^4J_z.
]
Consequently, (1) implies
[
\int f^p\ge
\frac{2p}{d}A_0^{-q}
4^{2q}(q/d)^{5q/2}
\frac{M^{d/2}}{J_r^{2q}J_z^{q/2}},
]
which is exactly the sharp anisotropic block-trace coefficient. Thus the full covariance determinant gives a stronger bound when shape and cross-covariance data are available; the block inequality is the sharp relaxation when only J_r and J_z are known.

## Exact p=2 specialization

For p=2, q=1, d=9 and A_0=16 pi^2/105:
[
\int f^2\ge
\frac{35}{2916\pi^2}
\frac{M^{9/2}}{\sqrt{\det S}}
=
\frac{35}{2916\pi^2}
\frac{M^2}{\sqrt{\det C}}.
\tag{4}
]
If S=(J/5)I_5, then det S=(J/5)^5 and (4) reduces to
[
\int f^2\ge
\frac{875\sqrt5}{2916\pi^2}
\frac{M^{9/2}}{J^{5/2}},
]
the sharp isotropic moment inequality. The block-trace reduction gives the coefficient 140/(729 pi^2) in the separate radial/axial p=2 inequality.

## Covariance-ellipsoid localized Lp floor

The same covariance data also locate a definite amount of Lp mass in a bounded ellipsoid. Let C=S/M and, for t>5, define
[
E_t=\{x:(x-\mu)^TC^{-1}(x-\mu)\le t\}.
]
Markov's inequality gives
[
\int_{E_t}f\ge\left(1-\frac5t\right)M,
]
because the full quadratic moment is
[
\int (x-\mu)^TC^{-1}(x-\mu)f=\operatorname{tr}(C^{-1}S)=5M.
]
The ellipsoid volume is
[
|E_t|=V_5t^{5/2}\sqrt{\det C},\qquad V_5=\frac{8\pi^2}{15}.
]
Hölder therefore yields
[
\int_{E_t}f^p\ge
\frac{(1-5/t)^pM^p}{V_5^qt^{5q/2}(\det C)^{q/2}}.
]
The scalar factor is maximized at
[
t_*=\frac dq,\qquad 1-\frac5{t_*}=\frac{2p}{d}.
]
Thus
[
\boxed{
\int_{E_{d/q}}f^p\ge
\frac{(2p/d)^p}{V_5^q(d/q)^{5q/2}}
\frac{M^p}{(\det C)^{q/2}}.
}
\tag{5}
]
Equivalently, the final mass/covariance factor is (M^{d/2}/(\det S)^{q/2}). This localized floor is weaker than the sharp global affine bound (1), but it guarantees that a definite portion of the Lp mass lies inside a finite covariance ellipsoid.

For p=2, the ellipsoid is E_9, it contains at least 4M/9 mass, and
[
\int_{E_9}f^2\ge
\frac{10}{6561\pi^2}
\frac{M^{9/2}}{\sqrt{\det S}}.
\tag{6}
]
For a real-valued Q5 field q, take f=|q|^4, set Z_4=\int|q|^4, and let S_4 be its unnormalized centered covariance. Then
[
\int_{E_9(q^4)}|q|^8\ge
\frac{10}{6561\pi^2}
\frac{Z_4^{9/2}}{\sqrt{\det S_4}}.
]
If only the centered radial and axial q^4 moments J_{r,4}, J_{z,4} are available, block Hadamard gives the localized block-trace consequence
[
\int_{E_9(q^4)}|q|^8\ge
\frac{160}{6561\pi^2}
\frac{Z_4^{9/2}}{J_{r,4}^2J_{z,4}^{1/2}}.
]
This local coefficient is weaker than the global anisotropic coefficient 140/(729 pi^2), but it certifies that some of the L8 mass is inside the covariance ellipsoid.

## Q5 use and limitations

The determinant form is useful when a moving Q5 core has a controlled full covariance tensor, including anisotropy and X-z cross-covariance. It can be applied to f=|q|^m for any real-valued lifted field q and m>0, provided the mass and covariance are finite and nondegenerate. The localized corollary additionally places Lp mass inside a finite ellipsoid, which may help when pressure or strain estimates require spatial localization.

These are instantaneous geometric inequalities. They do not prove that the PDE controls det S, propagates positive mass, or closes pressure/strain feedback. Those remain separate evolution estimates.
