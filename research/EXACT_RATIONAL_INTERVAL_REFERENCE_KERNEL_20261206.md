# Exact-rational reference interval kernel for certificate verification

**Date:** 2026-12-06
**Status:** reference arithmetic component only; not a full Navier–Stokes certificate verifier.

## Purpose

Extend the repository's existing exact rational interval reference implementation with outward-rounded square roots. The goal is to provide an independent reference for the rational and algebraic operations used in future certificate verification, avoiding Python floats and ambiguous interval ordering.

## Arithmetic contract

- Endpoints are exact Fraction values; float and bool endpoints are rejected.
- Addition, subtraction, multiplication, division and integer powers use exact rational endpoint arithmetic.
- Division rejects any denominator interval containing zero.
- Square roots use integer square root to construct outward-rounded dyadic endpoints at a requested bit precision (128 bits by default).
- Interval comparisons remain explicit and three-valued; equality and truthiness are rejected unless a named predicate is used.

## Verification

The suite now has 12 tests, including exact arithmetic, zero-crossing rejection, outward/tight 128-bit square-root bounds, exact square roots, and binary64-collision protection.

## Limitations

This is not a replacement for Arb/FLINT and does not implement transcendental functions, matrix norms, eigenvalue enclosures, polynomial root isolation, or the certificate's full analytic inequalities. It is a small independent reference oracle for rational and square-root operations. Before integration with the published certificate, compare it against a pinned python-flint version and add cross-library enclosure tests.