# Cap-free shifted all-q strain-excess closure

**Status:** conditional profile obstruction; exact pointwise algebra and cap-free Sobolev closure.  
**Parent results:** ALL_Q_STRAIN_EXCESS_MOMENT_CLOSURE, SHIFTED_STRAIN_EXCESS_POINTWISE, CLOSED_FORM_SHIFTED_STRAIN_ENVELOPE.

## 1. Setup and lower moments

Let W(s,y) be a smooth divergence-free backward-similarity profile with the decay and period regularity needed for integration by parts. Put S=(grad W+grad W^T)/2, K=(grad W-grad W^T)/2, Omega=curl W, and lambda_1=lambda_max(S). Define period averages
[
A=\overline{\|\nabla\Omega\|_2^2},\quad
B=\overline{\|\Omega\|_2^2},\quad
X_*=\sup_s\|\nabla W\|_2,\quad
Y_*=\sup_s\|\Delta W\|_2.
]
Let c=1/4, Z=(lambda_1-c)_+, and let C_S=2^{2/3}/(sqrt(3) pi^{2/3}) be the sharp scalar Sobolev constant in R^3.

The enstrophy identity gives
[
\overline{\int \Omega\cdot S\Omega\,dy}=\nu A+cB.
]
Since Omega dot S Omega <= lambda_1 |Omega|^2,
[
\overline{\int Z|\Omega|^2\,dy}\geq\nu A.
]
Jensen with measure |Omega|^2 ds dy yields, for every real q>=1,
[
L_q:=\frac{(\nu A)^q}{B^{q-1}}
\leq\overline{\int Z^q|\Omega|^2\,dy}.
\tag{1}
]

## 2. Exact shifted pointwise envelope

Set Q=|grad W|_F^2=|S|_F^2+|K|_F^2 and a=sqrt(2/3). Trace-freeness gives lambda_1<=a|S|_F, while |Omega|^2=2|K|_F^2. With t=|S|_F/sqrt(Q) and theta=c/sqrt(Q),
[
Z^q|\Omega|^2
\leq 2Q^{(q+2)/2}(at-\theta)_+^q(1-t^2).
]
Define
[
\alpha_q(\theta)=2\max_{0\leq t\leq1}(at-\theta)_+^q(1-t^2).
\tag{2}
]
For theta>=a this is zero. For 0<=theta<a, the unique maximizer satisfies qa(1-t^2)=2t(at-theta). Writing u=at-theta gives
[
u(q,\theta)=\frac{\sqrt{\theta^2+q(q+2)a^2}-(q+1)\theta}{q+2},
\qquad t=\frac{u+\theta}{a},
]
and
[
\alpha_q(\theta)=2u(q,\theta)^q
\left(1-\frac{(u(q,\theta)+\theta)^2}{a^2}\right).
\tag{3}
]
At theta=0 this is the existing unshifted matrix coefficient
[
C_{mat}(q)=\frac4{q+2}\left(\frac{2q}{3(q+2)}\right)^{q/2}.
]
For theta>0, alpha_q(theta)<C_mat(q). The envelope derivative is
[
\partial_\theta\log\alpha_q(\theta)=-q/u(q,\theta)<0,
\tag{4}
]
so alpha decreases with theta and increases with Q.

## 3. Cap-free amplitude-tail split

Fix any R>0 and split into Q<=R^2 and Q>R^2. On the first set, monotonicity gives alpha_q(c/sqrt(Q))<=alpha_q(c/R). On the second, alpha_q<=C_mat(q) and
[
Q^{(q+2)/2}\leq R^{-(4-q)}Q^3,qquad 1<q<4.
]
Thus the following pointwise inequality holds without any L-infinity bound on grad W:
[
Z^q|\Omega|^2
\leq \alpha_q(c/R)Q^{(q+2)/2}
+C_{mat}(q)R^{-(4-q)}Q^3.
\tag{5}
]

Sobolev interpolation gives
[
I_{q+2}:=\overline{\int Q^{(q+2)/2}}
\leq U_q:=C_S^{3q/2}X_*^{(4-q)/2}Y_*^{3q/2},
]
and
[
I_6:=\overline{\int Q^3}
\leq U_6:=C_S^6Y_*^6.
]
Combining (1) and (5), every profile must satisfy, for every 1<q<4 and every R>0,
[
\boxed{
L_q\leq \alpha_q(c/R)U_q
+C_{mat}(q)R^{-(4-q)}U_6.
}
\tag{6}
]
This retains the positive 1/4 threshold while using only the existing L2/H2 profile bounds; no pointwise gradient cap is assumed.

## 4. Strict improvement for every 1<q<3

Let u_0=a sqrt(q/(q+2))=u(q,0). The explicit formula shows u(q,theta)<=u_0 for theta>=0. Integrating (4),
[
\alpha_q(\theta)\leq C_{mat}(q)e^{-q\theta/u_0}.
]
If R>=qc/u_0, then x=qc/(u_0R)<=1 and 1-e^{-x}>=x/2, so
[
\alpha_q(c/R)\leq C_{mat}(q)
\left(1-\frac{qc}{2u_0R}\right).
]
Consequently, whenever
[
R^{3-q}>\frac{2u_0U_6}{qcU_q},
\tag{7}
]
the right side of (6) is strictly smaller than the old unshifted bound C_mat(q)U_q. For every 1<q<3 such an R exists, since 3-q>0. An explicit sufficient choice is
[
R=2\max\left\{\frac{qc}{u_0},
\left(\frac{2u_0U_6}{qcU_q}\right)^{1/(3-q)}\right\}.
]
Thus the shifted threshold gives a strictly sharper all-q profile obstruction for every exponent in (1,3), without introducing a new pointwise certificate field. For q>=3, (6) remains valid, but this asymptotic argument alone does not guarantee strict improvement.

For q=2, c=1/4, and illustrative ratio U_6/U_2=1, R=3 is sufficient: theta=1/12 and the exact coefficient satisfies alpha_2(1/12)+C_mat(2)/9<C_mat(2)=1/3. This is an algebraic example, not a claim about the unknown profile's actual norm ratio.

## 5. Research use and limitations

For a candidate certificate, evaluate the one-dimensional function
[
F_q(R)=\alpha_q(c/R)U_q+C_{mat}(q)R^{-(4-q)}
U_6
]
with outward-rounded interval arithmetic and minimize it over R. If L_q>inf_R F_q(R) for any rational q in (1,3), the candidate profile is ruled out by this necessary condition.

The companion exact-rational checker verifies the shifted optimizer, the zero-shift limit, and a strict q=2 tail-split example. It does not certify the PDE profile, the Sobolev theorem, the missing Alpoge-Buckmaster certificate, or finite-time blow-up.
