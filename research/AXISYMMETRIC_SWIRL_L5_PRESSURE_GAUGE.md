# Degree-five pressure resonance for the axisymmetric poloidal–swirl hierarchy

**Date:** 2026-12-05  
**Parent:** `AXISYMMETRIC_POLOIDAL_SWIRL_L3_CONDITION.md`  
**Status:** formal next-order compatibility calculation, conditional on the degree-three condition. This is not a global profile construction.

## 1. Hierarchy through the degree -5 velocity coefficient

Use the leading field (a), its pressure (q=r^{-2}Q), and the forced degree-(-3) correction (C) from the parent note. Let the degree-(-4) pressure be (r^{-4}R(c)), where (R) solves
\[
(\Delta_{S^2}+12)R=-G_4.
\]
This is solvable only when
\[
F_3:=279b^3-135bg^2-168\alpha g^2-25\alpha^2bg^2=0.
\]
The degree-three pressure gauge may be added to (R); denote its coefficient by (k).

The degree-(-5) velocity coefficient (D) is forced by
\[
\partial_sD-2D+(a\cdot\nabla)C+(C\cdot\nabla)a
=-\nabla(r^{-4}R)+\Delta C.
\]
For a similarity-time-periodic solution with stationary lower coefficients, the unique periodic choice is
\[
D=\frac12\left((a\cdot\nabla)C+(C\cdot\nabla)a
+\nabla(r^{-4}R)-\Delta C\right).
\]
On the (F_3=0) surface, this coefficient is divergence-free.

## 2. Degree-five pressure resonance

At the next pressure order, (r^{-6}S_6(c)), the source is
\[
G_6=\operatorname{tr}(M_C^2)+2\operatorname{tr}(M_A M_D),
\]
and the angular equation is
\[
(\Delta_{S^2}+30)S_6=-G_6.
\]
The kernel is the degree-five spherical harmonics. For the axisymmetric family, only the zonal projection against
(P_5(c)=\tfrac18(63c^5-70c^3+15c)) can be nonzero.

The exact projection is
\[
\boxed{
\int_{S^2}G_6(n)P_5(n_z)\,dS
=-\frac{32\pi\alpha g^2}{3003}
\left(
-148\alpha^2g^2+11128\alpha b+39\alpha h
+14417b^2-559g^2
\right).
}
\]
Here (h) is the degree-one pressure gauge in (Q). The degree-three pressure gauge (k) in (R) cancels from this projection.

Thus, on the degree-three compatibility surface (F_3=0), the next pressure equation requires
\[
\boxed{
\alpha g^2
\left(
-148\alpha^2g^2+11128\alpha b+39\alpha h
+14417b^2-559g^2
\right)=0.
}
\]

## 3. Interpretation

- If (alpha=0), this degree-five projection vanishes automatically; it adds no restriction at this order.
- If (alpha\ne0) and (g\ne0), it fixes the leading degree-one pressure gauge:
\[
h=\frac{148\alpha^2g^2-11128\alpha b-14417b^2+559g^2}{39\alpha}.
\]
- The degree-five condition therefore does not, by itself, rule out all mixed axisymmetric profiles. It propagates information from the next asymptotic order into the pressure gauge that must ultimately be fixed by global matching.
- The degree-three condition must be imposed first. Off that surface, the proposed (R) and (D) do not solve the preceding hierarchy.

For normalized swirl amplitude g=1 and b nonzero, the degree-three equation has the two real branches
\[
\alpha_\pm(b)=\frac{-168\pm\sqrt{27900b^4-13500b^2+28224}}{50b}.
\]
As b tends to zero, the branch with the plus sign has \(\alpha_+(b)=-45b/56+O(b^3)\), while the other has \(\alpha_-(b)=-168/(25b)+O(b)\). Substituting the plus branch into the degree-five gauge formula gives \(h=-2408/(135b)+O(b)\); the minus branch gives \(h=-8288/(325b)+O(b)\). Thus neither branch approaches the pure-swirl point with bounded leading pressure gauge. Whether global pressure matching enforces such boundedness is a separate unresolved issue.

The two branch asymptotics can be independently checked without floating point by `python3 -B research/check_l5_gauge_branch_asymptotics.py`. It verifies the leading coefficients `b h -> -2408/135` on the finite branch and `b h -> -8288/325` on the singular branch. Thus both L3-compatible branches force an unbounded degree-one pressure gauge as `b -> 0`; if global matching requires bounded `h`, neither branch can approach the pure-swirl point under that requirement. This is a conditional matching obstruction, not an unconditional exclusion of the mixed family.

This remains a finite-dimensional asymptotic diagnostic. Passing the degree-three and degree-five pressure conditions does not establish the remaining vector equations, convergence of the expansion, stability, or blow-up.
