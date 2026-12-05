# Appendix B.41 global conditions — reference verifier

This Moana domain pack checks the global hypotheses used by
`lean/Breakdown/CertCell/CertPivotCount.lean` and the `PassesPivotCount`
structure in `lean/Breakdown/CertCell/StatementDefs.lean`.

**Scope warning:** this is a normalized reference schema, not a parser for the
unpublished Alpöge–Buckmaster certificate. A passing synthetic/reference input
does not verify the upstream certificate, the local B.39/B.40 inequalities,
or a Navier–Stokes blowup theorem.

## Mathematical conditions checked

Let (A) be the slaved variables, (B) the free variables, and (C) the
global real column set assembled from the node matrices (Y_\xi).

1. **Global pivot coverage.** Every variable in (A\sqcup B) is a pivot at
   at least one node.
2. **Positive pivot slack.** Every node/variable pivot has a strictly positive
   exact-rational slack.
3. **Root-front nonnegativity.** The root front matrix (V_{root}) is supplied
   with an exact rational Gram witness (V_{root}=GG^T). This is sufficient
   for positive semidefiniteness, but is not a complete representation of all
   possible PSD matrices.
4. **Global column accounting.** The global column table is in bijection with
   the disjoint union of node-local (Y_\xi) columns. A real column contributes
   one real column; a complex column contributes its real and imaginary parts
   as two distinct real columns. Identical vector values are not deduplicated.
5. **B.41 dimension bound.** The total number of realified global columns is
   at most (|B|), the number of free variables.

The last condition gives
[
\dim\ker F \ge |A|+|B|-|C| \ge |A|,
]
where (F:\mathbb R^{A\sqcup B}\to\mathbb R^C) is the map of inner
products against all global columns. Its kernel is the orthogonal complement
used in B.41. Positive pivot slacks and complete pivot coverage make the
B.41 lower bound strictly positive on every nonzero vector in that kernel,
provided the local B.41 inequality has already been established.

## Reference-schema mapping to Lean

| Reference input | Lean object |
|---|---|
| `slaved_variables` | finite type (A) |
| `free_variables` | finite type (B) |
| `nodes[].pivots` | (T.pivots(\xi)) |
| `nodes[].pivot_slack` | (T.slack(\xi,j)) |
| `nodes[].y_columns` | local real/complex columns of (Y_\xi) |
| `global_columns` | finite type (T.Column), with `columnNode` and `column` |
| `root_front.matrix` | (T.front(T.root)) |
| `root_front.gram_factor` | exact witness for (T.front(T.root)\succeq0) |

The checker validates the local-to-global column bijection explicitly. It
counts columns with multiplicity, and it does not infer global column count by
deduplicating equal vector entries.

## Run

From the repository root:

```bash
python3 -B moana-kernel/packs/navier_stokes/b41_global_conditions/verify.py --self-test
python3 -B moana-kernel/packs/navier_stokes/b41_global_conditions/verify.py certificate.json
```

The output status is always `reference-only-verified`; the report explicitly
sets `upstream_mapping_verified=false`. The schema and checker use only the
Python standard library and exact `fractions.Fraction` arithmetic.

## Remaining work before upstream use

- Obtain the actual numerical certificate and its field definitions.
- Map every upstream node, pivot, slack, (Y_\xi) column and root (V) field
  into this normalized schema.
- Check that the paper's real/complex column realification agrees exactly with
  the certificate's serialized representation.
- Integrate this global gate with the local B.39/B.40 interval verifiers.
- Independently validate the upstream interval/Arb semantics and all join
  conditions.

No upstream certificate is included in this pack.
