# First-moment cancellation for the differentiated Riesz pressure kernel

**Status:** proved kernel identity; conditional decay lemma; no claim of DSS-profile existence.

## 1. Kernel and exact angular identity

In three dimensions, away from the origin, the kernel of the double Riesz transform (R_iR_j) is a nonzero scalar multiple of
[
K_{ij}(z)=|z|^{-3}igl(\delta_{ij}-3\widehat z_i\widehat z_j\bigr),
\qquad \widehat z=z/|z|.
]
The normalization and overall sign do not affect the cancellation below. Writing (n=z/|z|), differentiation gives
[
\partial_k K_{ij}(z)=c|z|^{-4}
\left(-3\delta_{ij}n_k-3\delta_{ik}n_j-3\delta_{jk}n_i
+15n_in_jn_k\right).
]

The spherical moments in dimension three are
[
\langle n_a n_b\rangle=\frac{\delta_{ab}}{3},
\qquad
\langle n_i n_j n_k n_\ell\rangle
=\frac{\delta_{ij}\delta_{k\ell}
+\delta_{ik}\delta_{j\ell}
+\delta_{i\ell}\delta_{jk}}{15}.
]
Consequently,
[
\begin{aligned}
\left\langle \partial_k K_{ij}(n)n_\ell\right\rangle
={}&-\delta_{ij}\delta_{k\ell}
-\delta_{ik}\delta_{j\ell}
-\delta_{jk}\delta_{i\ell}\\
&+\delta_{ij}\delta_{k\ell}
+\delta_{ik}\delta_{j\ell}
+\delta_{i\ell}\delta_{jk}=0.
\end{aligned}
]
Also (\langle\partial_kK_{ij}(n)\rangle=0), since the differentiated kernel is odd. Thus both the constant and linear Taylor terms vanish on every centered spherical shell. The exact rational checker in `check_dss_pressure_kernel_first_moment.py` verifies all (3^4=81) index choices without floating-point arithmetic.

## 2. Consequence for the pressure gradient

Let (F_{ij}=W_iW_j), and assume for (|x|\ge R_0)
[
|D^mW(x)|\le A_m(1+|x|)^{-1-m},
\qquad m=0,1,2.
]
Then
[
|D^mF(x)|\le C(1+|x|)^{-2-m},
\qquad m=0,1,2.
]
For the canonical pressure (q=R_iR_jF_{ij}), the differentiated singular integral has kernel (\partial_kK_{ij}), homogeneous of degree (-4).

Set (R=|x|\ge 2R_0) and split the integral at (|z|=R/2).

**Near field.** Taylor-expand
[
F(x-z)=F(x)-z_\ell\partial_\ell F(x)+\mathcal R(x,z),
\qquad
|\mathcal R(x,z)|\le C R^{-4}|z|^2.
]
The constant and linear terms vanish shell-by-shell by the two angular identities above. The remainder is absolutely integrable and satisfies
[
\int_{|z|<R/2}|\partial K(z)|\,|\mathcal R(x,z)|\,dz
\le C R^{-4}\int_0^{R/2}dr
\le C R^{-3}.
]
The standard local distribution term in the derivative of the Riesz kernel is a fixed multiple of (D F(x)), also (O(R^{-3})).

**Far field.** For (R/2\le |z|\le 2R), use (|\partial K(z)|\le CR^{-4}) and
[
\int_{|y|\le 3R}|F(y)|\,dy\le CR,
]
giving (O(R^{-3})). For (|z|>2R), (|x-z|\ge |z|/2), so
[
\int_{|z|>2R}|\partial K(z)|\,|F(x-z)|\,dz
\le C\int_{2R}^{\infty}r^{-4}r^{-2}r^2\,dr
\le CR^{-3}.
]

Therefore
[
\boxed{|\nabla q(x)|\le C(1+|x|)^{-3}.}
]
There is no logarithmic loss in this pressure-gradient estimate under the stated two-derivative decay assumptions.

## 3. Relevance to the DSS trace argument

This estimate supplies the pressure-gradient decay needed to control the pressure boundary flux in the radial energy identity for a sufficiently regular discretely self-similar profile. It supports the positive spherical-trace route used by the localized (L^3) transfer argument.

It does **not** establish that a nonzero DSS profile exists, does not verify any numerical certificate, and does not by itself imply Navier–Stokes blow-up. Those are separate proof obligations.

## 4. Reproducibility

Run:
```sh
python3 -B -m unittest discover -s research -p 'test_dss_pressure_kernel_first_moment.py' -v
python3 -B research/check_dss_pressure_kernel_first_moment.py
```

The verification is an exact rational check of the angular tensor identity; the analytic near/far-field estimates remain part of the written proof.
