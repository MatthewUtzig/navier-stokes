## DSS spatial-lattice dilation: corrected fixed-cell energy audit

See prior branch content; this v2 branch rebases the exact same two-file change onto current `main` to avoid a concurrent-base divergence.

The full proof and scope are recorded in the original branch commit `d1479fd2201ff8a451f89666a80e27bd9afb97db` and reproduced in this branch's review record. The key statement: for continuous `f` with periods `Z^3` and `alpha Z^3`, scalar dilation `f(alpha z)` preserves the unit-cell L2 norm (irrational alpha forces spatial constancy; rational alpha=p/q gives common period 1/q). Combined with the exact fixed-cell pullback energy inequality, this excludes nonzero smooth profiles satisfying the full scaled spatial-period lattice and exact DSS time recurrence. It does not apply to the whole-space decaying Alpöge–Buckmaster profile, nor to a torus solution obtained by localization/gluing.

**Status:** conditional exclusion lemma only; not a blow-up or global-regularity theorem.
