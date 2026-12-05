# Finite polynomial inverse for nonresonant radial Floquet modes

**Evidence class:** exact finite-dimensional operator identity with rational regression; not a profile coefficient computation or blow-up result.

For a spherical harmonic of degree \(\ell\), a radial power \(r^\beta\) conjugates the Laplacian channel to
\[
L_\ell(r^\beta g(\log r)Y_{\ell m})
=r^{\beta-2}\left[P_{\ell,\beta}(\partial_z)g\right]Y_{\ell m},
\quad z=\log r,
\]
where
\[
P_{\ell,\beta}(D)=D^2+(2\beta+1)D+P_0,\qquad
P_0=(\beta-\ell)(\beta+\ell+1).
\]
For a nonresonant exponent, \(P_0\ne0\). Write \(Q=D^2+(2\beta+1)D\). On polynomials of degree at most \(q\), \(Q^{q+1}=0\), because each application lowers polynomial degree by at least one. Consequently the inverse is the finite Neumann series
\[
\boxed{
P_{\ell,\beta}(D)^{-1}S
=\sum_{k=0}^{q}\frac{(-1)^k}{P_0^{k+1}}Q^kS,
\qquad \deg S\le q,\quad P_0\ne0.
}
\]
This is an exact identity, not an asymptotic expansion. It applies to complex \(\beta\) as well, provided \(P_0\ne0\); the companion regression exercises rational real exponents with exact fractions. For nonzero complex Floquet frequency, the same formula has complex coefficients and remains finite.

At the resonant exponents \(\beta=\ell\) or \(\beta=-\ell-1\), \(P_0=0\) and this inverse is unavailable. Those modes must instead be handled by the separate triangular logarithmic recursion. This cleanly separates resonant and nonresonant radial channels.

The exact checker verifies \(P_{\ell,\beta}(D)g=S\) coefficient-by-coefficient for multiple \(\ell,\beta,q\) and rational source polynomials. It does not determine which modes occur in the candidate DSS profile, nor whether their nonlinear source coefficients cancel.
