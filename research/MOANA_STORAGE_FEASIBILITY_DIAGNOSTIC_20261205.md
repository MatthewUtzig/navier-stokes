# Moana storage feasibility subcheck and X48/X24 operational observation

Date: 2026-12-05. Scope: non-authorizing Python reference module; no
live policy, signed roster, roles, queues, leases or deployments changed.

The X48 passive sample at 20:50 UTC observed a 526 GiB root filesystem
with about 496 GiB available, about 370 GiB available on /home, and
about 1.8 TiB available on the distinct scratch filesystem. The
corresponding root capacity had been only 30 GiB in the earlier audit.

At 21:02 UTC three connected X24-named hosts reported 30 GiB root
filesystems with only about 2.5, 6.1, and 5.4 GiB available respectively.
The fourth connected device's resource probe returned no usable output.
All three responding X24 hosts reported the queried Moana services
inactive. These are rounded passive observations, not signed admission
telemetry. No host-to-host transfer or remote compute was initiated.

The documented 64 GiB root-free floor is mathematically impossible
on a filesystem whose total capacity is less than 64 GiB. Merely
waiting for utilization to decline cannot fix that condition. A
filesystem with sufficient total capacity but insufficient available
bytes is a different failure mode. The operator should resolve the
capacity mismatch through an approved storage resize or approved
policy change, never silently weaken the floor.

moana/fleet/storage_preflight.py supplies a pure storage subcheck:
- exact integer-byte floors, explicitly supplied by the signed policy;
- strict sample fields and malformed-data rejection;
- distinct root and scratch device identity requirement;
- separate capacity-infeasible versus insufficient-available reasons;
- dispatch_authorized is always false, including on storage pass.

read_storage uses the same open directory descriptor for fstat and
fstatvfs, avoiding separate path resolution for identity and capacity.
It is a local diagnostic collector, not an authenticated mount witness.
Device identities must be compared inside the same host, boot, and
mount namespace. The authoritative admission layer must separately
verify freshness, identity, role, route, budget, and fenced lease.
No threshold is changed by this module. It is not wired to a live
scheduler and does not authorize the observer/control-plane roles.

Run python3 -B -m unittest moana.tests.test_storage_preflight.
The test suite covers malformed inputs, capacity mismatch, pressure,
mount aliasing, exact thresholds, large integers, and real descriptor
sampling. No Zig conversion is justified for this small diagnostic.
