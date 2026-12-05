# Field-level temporal concentration obstruction for the strain second moment

**Date:** 2026-12-05
**Status:** rigorous obstruction for the period-averaged enstrophy identity; not a profile solution or blow-up theorem.
**Motivation:** strengthen the abstract temporal-spike obstruction by realizing it with smooth, divergence-free, compactly supported spatial fields.

## 1. Target and conclusion

For a smooth divergence-free field (W(s,y)), periodic in (s\in\mathbb T_1), write
\[
\Omega=\nabla\times W,\qquad S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),
\]
and define
\[
B(s)=\|\Omega(s)\|_2^2,\quad
A(s)=\|\nabla\Omega(s)\|_2^2,\quad
C(s)=\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy,
\]
\[
I(s)=\int_{\mathbb R^3}|\Omega|^2\lambda_{\max}(S)^2\,dy,
\qquad
Q=\frac{\overline I}{\overline B}.
\]
The exact DSS-profile enstrophy identity would imply
\[
\overline C=\nu\overline A+\tfrac14\overline B.
\tag{1}
\]

**Claim.** For every fixed \(\nu>0\), there is a sequence of smooth, similarity-time-periodic, divergence-free fields \(W_n\), each compactly supported in space, such that:

1. \(\overline B_n\) and \(\overline A_n\) stay bounded above and bounded away from zero;
2. a stronger variant below satisfies the time-local scalar identity \(C_n=\nu A_n+\tfrac14B_n+\tfrac12B_n'\) exactly at every \(s\) (and hence (1));
3. \(Q_n\to\infty\).

Thus no locally bounded universal estimate for \(Q\) can follow from (1), \(\overline A\), and \(\overline B\) alone. The full profile PDE (or stronger certified time-resolved information) is essential.

## 2. An explicit periodic divergence-free seed

On \(\mathbb T_{2\pi}^3\), set
\[
U(x,y,z)=
\begin{pmatrix}
2\cos y+2\cos(x+y)\\
-\sin x-2\cos(x+y)\\
2\sin x-2\cos y-2\cos(x+y)
\end{pmatrix}.
\tag{2}
\]
Direct differentiation gives \(\nabla\cdot U=0\). With \(\Omega_U=\nabla\times U\) and \(S_U=\operatorname{sym}\nabla U\), exact Fourier orthogonality gives
\[
\frac1{(2\pi)^3}\int_{\mathbb T_{2\pi}^3}|\Omega_U|^2
=\frac{37}{2},\qquad
\frac1{(2\pi)^3}\int_{\mathbb T_{2\pi}^3}|\nabla\Omega_U|^2
=\frac{61}{2},
\]
\[
\frac1{(2\pi)^3}\int_{\mathbb T_{2\pi}^3}
\Omega_U\cdot S_U\Omega_U=3.
\tag{3}
\]
At \((x,y)=(0,0)\),
\[
S_U=
\begin{pmatrix}
0&-1/2&1\\
-1/2&0&0\\
1&0&0
\end{pmatrix},
\qquad
\Omega_U=(0,-2,-1).
\]
The eigenvalues of this strain matrix are \(0,\pm\sqrt5/2\). Hence
\(|\Omega_U|^2\lambda_{\max}(S_U)^2=25/4>0\) at that point, and by continuity its integral over any neighborhood is positive.

A periodic vector potential for (2) is
\[
\mathcal P=
\begin{pmatrix}
2\sin y+\sin(x+y)\\
-2\cos x-\sin(x+y)\\
-\cos x+2\sin y+2\sin(x+y)
\end{pmatrix},
\qquad \nabla\times\mathcal P=U.
\tag{4}
\]

## 3. Compactly supported template with positive stretching

Fix a smooth radial cutoff \(\chi\in C_c^\infty(B_2)\), equal to one on \(B_1\), and put
\[
U_L(y)=\nabla\times\big(\chi(y/L)\mathcal P(y)\big).
\tag{5}
\]
Then \(U_L\in C_c^\infty(\mathbb R^3)\) and is exactly divergence-free. It agrees with \(U\) on \(B_L\).

Let \(B_L,A_L,C_L,I_L\) denote the four spatial quantities in Section 1 for this fixed field \(U_L\). They are finite; \(B_L,A_L>0\), and \(I_L>0\) because the core contains a neighborhood where the integrand identified above is positive.

Moreover, \(C_L>0\) for all sufficiently large \(L\). Indeed, on the cutoff annulus,
\[
U_L=\chi_L U+\nabla\chi_L\times\mathcal P,
\qquad
\nabla U_L=\chi_L\nabla U+O(L^{-1}),
\]
where \(\chi_L(y)=\chi(y/L)\); the error is uniform because \(U\) and \(\mathcal P\) are smooth periodic fields. Thus
\[
C_L=\int \chi_L^3(\Omega_U\cdot S_U\Omega_U)\,dy+O(L^2)
=3L^3\int\chi^3\,dy+O(L^2)>0.
\tag{6}
\]
The second equality uses the zero-mean periodic remainder estimate for a smooth weight varying on scale \(L\). Fix one sufficiently large \(L\) from now on.

## 4. Smooth periodic concentration in similarity time

Define
\[
\widetilde\lambda_n(s)
=1+(n-1)\exp\big(-n^4\sin^2(\pi s)\big),
\qquad s\in\mathbb T_1,
\]
and normalize
\[
c_n=\left(\int_0^1\widetilde\lambda_n(s)^2\,ds\right)^{1/2},
\qquad
\lambda_n=\widetilde\lambda_n/c_n.
\tag{7}
\]
Then \(\overline{\lambda_n^2}=1\), \(\lambda_n\) is smooth and positive, and its peak is of order \(n\) on a time interval of width \(n^{-2}\).

For each fixed \(k>0\), Laplace's method at the two endpoints of the period gives
\[
\int_0^1e^{-k n^4\sin^2(\pi s)}\,ds
\sim\frac{1}{n^2\sqrt{\pi k}}.
\tag{8}
\]
Expanding the second and third powers in (7) therefore shows
\[
c_n^2\longrightarrow 1+\frac1{\sqrt{2\pi}},
\qquad
\overline{\lambda_n^3}\asymp n\longrightarrow\infty.
\tag{9}
\]
Also
\[
0<c_*\le m_n:=\overline{\lambda_n^{3/2}}\le1
\tag{10}
\]
with \(c_*\) independent of \(n\): the lower bound follows from \(\lambda_n\ge c_n^{-1}\) and boundedness of \(c_n\), while the upper bound is Jensen's inequality and \(\overline{\lambda_n^2}=1\).

## 5. A field-level counterexample to an averaged-moment closure

For the fixed compactly supported seed \(U_L\), define
\[
a_n=\frac{\nu A_L+B_L/4}{C_Lm_n},
\qquad
W_n(s,y)=a_n\lambda_n(s)^{1/2}U_L(\lambda_n(s)y).
\tag{11}
\]
Each \(W_n\) is smooth, periodic in similarity time, compactly supported in space at every time, and divergence-free.

A change of variables \(z=\lambda_n(s)y\) gives the exact scaling laws
\[
B_n(s)=a_n^2B_L,
\qquad
A_n(s)=a_n^2\lambda_n(s)^2A_L,
\]
\[
C_n(s)=a_n^3\lambda_n(s)^{3/2}C_L,
\qquad
I_n(s)=a_n^4\lambda_n(s)^3I_L.
\tag{12}
\]
Averaging and using \(\overline{\lambda_n^2}=1\) and the definition of \(a_n\),
\[
\overline{C_n}
=a_n^3C_Lm_n
=a_n^2(\nu A_L+B_L/4)
=\nu\overline{A_n}+\tfrac14\overline{B_n}.
\tag{13}
\]
Thus the period-averaged enstrophy identity is satisfied **exactly** for every \(n\).

By (10), \(a_n\) is bounded above and below by positive constants. Hence
\[
0<c\le\overline{B_n}=a_n^2B_L\le C,
\qquad
0<c\le\overline{A_n}=a_n^2A_L\le C.
\tag{14}
\]
But
\[
Q_n=\frac{\overline{I_n}}{\overline{B_n}}
=a_n^2\frac{I_L}{B_L}\overline{\lambda_n^3}
\longrightarrow\infty
\tag{15}
\]
by (9). This proves the claim.

## 6. Scope of the averaged-only variant

The constant-amplitude sequence \(W_n\) in Section 5 is **not** asserted to solve the DSS profile PDE. It satisfies the scalar period-averaged enstrophy identity, but generally not the time-local identity
\[
C(s)=\nu A(s)+\tfrac14B(s)+\tfrac12B'(s),
\]
nor the full vector profile equation. It is therefore not a Navier–Stokes counterexample and says nothing against the proposed blow-up construction.

What it rules out is a specific proof shortcut: the averaged enstrophy balance, even supplemented by bounded positive \(\overline A\) and \(\overline B\), cannot by itself supply a useful upper bound on \(Q\). A valid upper bound must use more than the scalar enstrophy identity: it must exploit the full vector profile PDE, stronger higher-order time regularity, or the actual computer-assisted certificate.

## 7. Stronger variant: satisfy the time-local scalar identity

The average-only construction in Section 5 can be strengthened. Keep the same \(U_L\) and \(\lambda_n\), but replace its constant amplitude by a positive periodic amplitude \(a_n(s)\).

Set
\[
\alpha=\frac{C_L}{B_L}>0,
\qquad
\beta=\frac{\nu A_L}{B_L}>0.
\]
The scalar time-local identity
\[
C_n(s)=\nu A_n(s)+\tfrac14B_n(s)+\tfrac12B_n'(s)
\tag{16}
\]
is equivalent, under the scaling laws (12), to
\[
a_n'=\alpha a_n^2\lambda_n^{3/2}
-\beta a_n\lambda_n^2-\tfrac14a_n.
\tag{17}
\]
Writing \(b_n=1/a_n\) turns (17) into the linear equation
\[
b_n'-(\beta\lambda_n^2+\tfrac14)b_n
=-\alpha\lambda_n^{3/2}.
\tag{18}
\]

This equation has an explicit positive periodic solution. Define
\[
P_n(s)=\int_0^s(\beta\lambda_n(r)^2+\tfrac14)\,dr,
\qquad
P_* = P_n(1)=\beta+\tfrac14,
\]
where the last equality uses \(\overline{\lambda_n^2}=1\). Put
\[
J_n=\int_0^1\lambda_n(r)^{3/2}e^{-P_n(r)}\,dr,
\qquad
b_n(0)=\frac{\alpha J_n}{1-e^{-P_*}},
\]
and
\[
b_n(s)=e^{P_n(s)}
\left[
b_n(0)-\alpha\int_0^s
\lambda_n(r)^{3/2}e^{-P_n(r)}\,dr
\right].
\tag{19}
\]
Then \(b_n(1)=b_n(0)\), and the formula solves (18). Since
\[
e^{-P_*}\,m_n\le J_n\le m_n,
\qquad m_n=\overline{\lambda_n^{3/2}},
\]
and \(m_n\) is bounded above and away from zero by (10), \(b_n(0)\) is uniformly bounded above and below. The bracket in (19) decreases from \(b_n(0)\) to \(b_n(0)e^{-P_*}\), while \(0\le P_n(s)\le P_*\). Consequently
\[
0<c\le b_n(s)\le C<\infty,
\qquad
0<c\le a_n(s)=b_n(s)^{-1}\le C<\infty
\tag{20}
\]
with constants independent of \(n\). The periodic solution is smooth because its coefficients are smooth and periodic.

Now define
\[
W_n(s,y)=a_n(s)\lambda_n(s)^{1/2}
U_L(\lambda_n(s)y).
\tag{21}
\]
The spatial scaling laws (12) still hold with \(a_n=a_n(s)\). By (17),
\[
\begin{aligned}
\tfrac12 B_n'
&=a_na_n'B_L\\
&=a_n^3C_L\lambda_n^{3/2}
-\nu a_n^2A_L\lambda_n^2
-\tfrac14a_n^2B_L\\
&=C_n-\nu A_n-\tfrac14B_n.
\end{aligned}
\]
Thus (16) holds **pointwise in similarity time**, not merely after averaging.

The uniform bounds (20) and \(\overline{\lambda_n^2}=1\) imply
\[
0<c\le\overline{B_n}=B_L\overline{a_n^2}\le C,
\qquad
0<c\le\overline{A_n}=A_L\overline{a_n^2\lambda_n^2}\le C.
\]
On the other hand,
\[
Q_n
=\frac{I_L}{B_L}
\frac{\overline{a_n^4\lambda_n^3}}
{\overline{a_n^2}}
\ge c\,\overline{\lambda_n^3}
\longrightarrow\infty.
\tag{22}
\]
This is stronger than the average-only construction: even the time-local scalar enstrophy identity, together with bounded positive averaged enstrophy and dissipation, does not control the strain second moment.

## 8. Consequence for the next research step

The existing Sobolev reduction
\[
Q\le C\,
\frac{\int_0^P X(s)Y(s)^3\,ds}
{\int_0^P X(s)^2\,ds}
\]
cannot be closed by the period \(L_s^2\) dissipation estimate alone. The field-level family above shows that this is not merely an artifact of treating \(X\) and \(Y\) as unrelated scalar functions.

The next legitimate targets are:

1. derive a quantitative \(L_s^3L_y^2\) bound for \(\nabla\Omega\) from the full profile equation;
2. extract a uniform-in-s dissipation envelope from the numerical certificate;
3. find a different second-moment estimate that uses the time-local enstrophy identity and avoids a cubic time moment.

**Classification:** exact field-level construction satisfying the time-local scalar enstrophy identity; no full profile PDE, no profile existence, no stability theorem, and no finite-time blow-up conclusion.

## 9. Reproduction

Run:
\[
\texttt{python3 -B research/check\_field\_level\_strain\_Q\_obstruction.py}
\]
The checker verifies the explicit seed's Fourier identities and the scaling exponents. It does not verify the cutoff asymptotic, the full PDE, or a blow-up theorem.
