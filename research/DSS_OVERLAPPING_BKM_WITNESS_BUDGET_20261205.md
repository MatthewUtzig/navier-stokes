# Sharp BKM budget from overlapping spacetime witness windows

Date: 2026-12-05. Status: conditional analytic reduction and exact-rational
finite certificate checker; not a construction of a Navier–Stokes solution.

This complements the local period-error transfer (PR #473) and the sparse
disjoint spacetime witness transfer (PR #483, inspected while open). Here
windows may have arbitrary lengths, overlapping supports and different
witnesses; no periodicity or fixed time density is needed. The point is to
combine independent witness receipts without counting any time twice.

## 1. Witness receipt in similarity time

Let a classical unforced incompressible solution exist for \(0\le t<T\),
with smooth divergence-free finite-energy initial data on \(\mathbb R^3\)
and the regularity/decay required by the BKM continuation criterion.
Write \(\tau=T-t,\ s=-\log(\tau/T),\
u(t,x)=\tau^{-1/2}U(s,(x-x_*)/\sqrt{\tau})\). Set
\(g(s)=\|\operatorname{curl}U(s)\|_{L^\infty(\mathbb R^3)}\).
The exact identity is
\[
 \int_{t_1}^{t_2}\|\operatorname{curl}u(t)\|_\infty\,dt
 =\int_{s(t_1)}^{s(t_2)} g(s)\,ds.
\]

For a finite window \(I_i=[a_i,b_i)\), \(0\le a_i<b_i<\infty\),
choose \(\phi_i\in C_c^\infty((a_i,b_i)\times\mathbb R^3;\mathbb R^3)\).
Suppose sound independent estimates establish
\[
 L_i\le J_i:=\int_{I_i}\int U\cdot\operatorname{curl}_y\phi_i\,dy\,ds
 \le H_i,\qquad
 \sup_{s\in I_i}\|\phi_i(s)\|_{L^1_y}\le M_i,\quad M_i>0.
\]
Integration by parts in space and Hölder yield
\[
 |J_i|\le M_i\int_{I_i}g(s)\,ds.
\]
For a signed enclosure define
\[
 w_i=\frac{\max(0,L_i,-H_i)}{M_i}.
\]
Thus \(w_i\ge0\) and \(\int_{I_i}g\ge w_i\). The same receipt applies to
co-rotated/translated spatial witnesses if their norm and signed integral
are certified. No extra temporal derivative of the spatial coordinate
change is used in this spatial pairing. The verifier does NOT authenticate
the enclosure or its PDE origin.

## 2. Sharp finite aggregation theorem

Given any finite list of intervals and nonnegative weights \(w_i\), let
\[
 D=\max_{\mathcal S:\ I_i\text{ pairwise disjoint up to endpoints}}
       \sum_{i\in\mathcal S} w_i.
\]
Every nonnegative measurable \(g\) satisfying the interval receipts has
\(\int_0^\infty g\ge D\). Indeed, sum over a maximizing disjoint family.
This is best possible using only these finitely many receipts, even if
windows are nested, duplicated, or share endpoints.

Proof of sharpness: Sort all distinct endpoints \(t_0<\cdots<t_m\).
Set \(F_0=0\). For \(j=1,\ldots,m\), set
\[
 F_j=\max\left(F_{j-1},\
       \max_{i:b_i=t_j}(F_{k(i)}+w_i)\right),\qquad
 t_{k(i)}=a_i,
\]
with an empty inner maximum omitted. Induction shows \(F_j\) is the
maximum disjoint weight of windows ending no later than \(t_j\): an optimal
family either has no interval ending at \(t_j\), or has exactly one such
interval as its last member, with preceding windows ending by its start.
Therefore \(F_m=D\). The increments \(F_j-F_{j-1}\) are nonnegative.
Define an abstract piecewise-constant density
\[
 g_*(s)=\frac{F_j-F_{j-1}}{t_j-t_{j-1}}
 \quad(t_{j-1}\le s<t_j),
\]
zero elsewhere. Then
\(\int_{I_i}g_*=F_{\operatorname{end}(i)}-F_{k(i)}\ge w_i\)
by the recurrence, and its total integral is \(D\).
An empty list has optimum zero and density zero.

This construction proves optimality in the scalar receipt model, not
attainability by an actual Navier–Stokes trajectory. The algorithm needs
sorting plus a linear pass over the endpoint and receipt lists; exact
rational arithmetic avoids floating-point comparisons. A maximizing
disjoint index list and the feasible cell masses give respectively a lower
and upper certificate for the abstract optimum.

Example: \([0,2)\) with weight 6, \([0,1)\) and \([1,2)\) with weight 4
each, and \([1/2,3/2)\) with weight 7. The optimum is 8, not the sum 21
and not the largest single weight 7. A feasible abstract density places
mass 4 in each half \([1/2,1)\), \([1,3/2)\).

## 3. Infinite-window blow-up gate

If receipts are supplied for an actual classical trajectory on \([0,T)\)
and finite subfamilies have unbounded optimum \(D\), the nonnegative
similarity-time BKM integral is infinite. The physical-time identity and
BKM continuation criterion exclude smooth continuation through \(T\).
No eventual per-period error bound, positive window density, nor
disjointness of all submitted windows is required. A finite positive
optimum is only a finite BKM lower bound. Bounded finite optima do not
prove regularity or imply existence of a globally integrable density
satisfying every infinite-family receipt; shrinking windows can
concentrate mass in the limit.

The remaining proof obligation is to produce arbitrarily large certified
budgets along ONE actual unforced smooth-data trajectory, or to prove a
profile/stability theorem supplying them. A set of unrelated trajectories,
exploratory simulations, or unsigned/uncertified witness claims cannot
be combined into this theorem. Receipts must bind to the same solution,
scaling, time origin and terminal time.

## 4. Reproduction

Run the accompanying standard-library checker and tests from their
directory: python3 -B -m unittest -q test_dss_overlapping_bkm_budget.
Input is an array of records with rational start, end, low, high, and
norm_upper. Rationals must be integers or strings (not JSON floats).
Output includes the exact lower bound, maximizing indices, and feasible
cell masses. The checker performs only local scalar arithmetic; it
does not allocate Moana leases, run PDE jobs, or authenticate receipts.
