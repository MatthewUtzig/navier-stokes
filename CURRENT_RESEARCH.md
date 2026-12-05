

## 2026-12-05 — Cutoff-justified vorticity enstrophy identity

For the smooth profile interface, the pointwise bounds through two spatial derivatives imply \(\omega=O(r^{-2})\) and \(\nabla\omega=O(r^{-3})\). A radial cutoff in the vorticity equation gives explicit errors \(O(R^{-1})\) for the dilation term and \(O(R^{-3})\) for transport and diffusion. Relative-periodic endpoint terms cancel for all \(Q\in O(3)\). Therefore the period-averaged identity \(\overline{T}=\nu\overline{D}+\frac14\overline{G}\) is justified without assuming \(W\in L^2\). The velocity convention \(N=\int(W\cdot\nabla)W\cdot(-\Delta W)\) satisfies \(N=-T\). Exact-rational radial-integral and shell-exponent checks are included. This applies to the smooth profile class; a direct weak-profile argument remains open.


## 2026-12-05 — Weak-profile enstrophy identity

Extended the period-averaged vorticity identity to the weak profile norms \(W\in L^\infty_sL^6_y\), \(\nabla W\in L^\infty_sL^2_y\), \(\nabla^2W\in L^2_{s,y}\), assuming the distributional period/relative-period trace condition. Local vorticity time regularity gives Lions–Magenes traces; radial cutoff errors vanish by an \(L^2\) drift tail and \(O(R^{-1})\) transport/diffusion bounds. Exact interpolation and Hölder exponents are checked in a companion script. The velocity nonlinear convention remains \(N=-T\). Formalizing the trace and product lemmas in Lean remains open.
