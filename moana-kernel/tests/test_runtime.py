#!/usr/bin/env python3
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

KERNEL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KERNEL_ROOT))

from runtime import (  # noqa: E402
    AdmissionError,
    GenerationState,
    LeaseState,
    MoanaKernelRuntime,
    StateError,
)

PACK = KERNEL_ROOT / "packs" / "navier_stokes" / "finite_window_enstrophy"
TEST_SIGNATURE = {
    "algorithm": "ed25519",
    "key_id": "test-key-only",
    "signature": "0" * 128,
}


class FakeClock:
    def __init__(self):
        self.value = 100.0

    def __call__(self):
        return self.value

    def advance(self, seconds):
        self.value += seconds


class RuntimeLifecycleTests(unittest.TestCase):
    def make_signed_pack(self, destination: Path, *, duplicate_pack_id=False) -> Path:
        destination.mkdir(parents=True, exist_ok=True)
        pack = destination / "pack"
        shutil.copytree(PACK, pack)
        manifest_path = pack / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["trust_state"] = "signed"
        manifest["signature"] = dict(TEST_SIGNATURE)
        raw = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
        if duplicate_pack_id:
            needle = '"pack_id": "navier-stokes.finite-window-enstrophy",'
            self.assertIn(needle, raw)
            raw = raw.replace(
                needle,
                needle + '\n  "pack_id": "navier-stokes.finite-window-enstrophy",',
                1,
            )
        manifest_path.write_text(raw, encoding="utf-8")
        return pack

    @staticmethod
    def trust_verifier(manifest, raw, root):
        # Test double only: production must verify Ed25519 with a pinned trust store.
        return (
            manifest.get("signature", {}).get("key_id") == "test-key-only"
            and raw == (root / "manifest.json").read_bytes()
        )

    def make_runtime(self, *, clock=None, max_inflight=1, verifier=True):
        return MoanaKernelRuntime(
            trust_verifier=self.trust_verifier if verifier else None,
            clock=clock or FakeClock(),
            max_inflight_leases=max_inflight,
        )

    def stage_ready(self, runtime, temp, generation_id):
        pack = self.make_signed_pack(Path(temp) / generation_id)
        runtime.stage_pack(generation_id, pack)
        return runtime.initialize_generation(generation_id, lambda metadata: True)

    def activate(self, runtime, temp, generation_id):
        self.stage_ready(runtime, temp, generation_id)
        return runtime.activate_generation(generation_id)

    def test_stage_initialize_activate_and_release_checkpointed_lease(self):
        clock = FakeClock()
        runtime = self.make_runtime(clock=clock)
        with tempfile.TemporaryDirectory() as temp:
            pack = self.make_signed_pack(Path(temp))
            staged = runtime.stage_pack("generation-1", pack)
            self.assertEqual(staged["state"], GenerationState.STAGED.value)
            ready = runtime.initialize_generation("generation-1", lambda metadata: True)
            self.assertEqual(ready["state"], GenerationState.READY.value)
            active = runtime.activate_generation("generation-1")
            self.assertEqual(active["state"], GenerationState.ACTIVE.value)

            lease = runtime.issue_lease(
                "verify-certificate",
                cpu_threads=1,
                memory_mib=128,
                runtime_seconds=30,
                requires_checkpoint=True,
            )
            self.assertEqual(lease["state"], LeaseState.ACTIVE.value)
            released = runtime.release_lease(
                lease["lease_id"],
                checkpoint_id="checkpoint-1",
                result_sha256="a" * 64,
            )
            self.assertEqual(released["state"], LeaseState.RELEASED.value)
            self.assertEqual(released["checkpoint_id"], "checkpoint-1")
            self.assertEqual(runtime.generation_snapshot("generation-1")["active_leases"], 0)

    def test_failed_initializer_preserves_current_active_generation(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            pack2 = self.make_signed_pack(Path(temp) / "second")
            runtime.stage_pack("generation-2", pack2)

            failed = runtime.initialize_generation(
                "generation-2",
                lambda metadata: (_ for _ in ()).throw(RuntimeError("ABI mismatch")),
            )
            self.assertEqual(failed["state"], GenerationState.FAILED.value)
            self.assertEqual(runtime.active_generation_id, "generation-1")
            self.assertEqual(
                runtime.generation_snapshot("generation-1")["state"],
                GenerationState.ACTIVE.value,
            )

    def test_drain_blocks_new_leases_and_replacement_waits_for_old_leases(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            lease = runtime.issue_lease(
                "long-check",
                cpu_threads=1,
                memory_mib=128,
                runtime_seconds=30,
            )
            self.stage_ready(runtime, temp, "generation-2")
            draining = runtime.begin_drain("generation-1")
            self.assertEqual(draining["state"], GenerationState.DRAINING.value)
            with self.assertRaises(StateError):
                runtime.issue_lease(
                    "must-not-start",
                    cpu_threads=1,
                    memory_mib=128,
                    runtime_seconds=10,
                )
            with self.assertRaises(StateError):
                runtime.activate_generation("generation-2")

            runtime.release_lease(lease["lease_id"])
            active = runtime.activate_generation("generation-2")
            self.assertEqual(active["state"], GenerationState.ACTIVE.value)
            self.assertEqual(
                runtime.generation_snapshot("generation-1")["state"],
                GenerationState.READY.value,
            )

    def test_rollback_waits_for_task_boundary(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            self.stage_ready(runtime, temp, "generation-2")
            runtime.begin_drain("generation-1")
            runtime.activate_generation("generation-2")

            lease = runtime.issue_lease(
                "new-generation-task",
                cpu_threads=1,
                memory_mib=64,
                runtime_seconds=30,
            )
            with self.assertRaises(StateError):
                runtime.rollback()
            runtime.release_lease(lease["lease_id"])
            rolled_back = runtime.rollback()
            self.assertEqual(rolled_back["generation_id"], "generation-1")
            self.assertEqual(runtime.active_generation_id, "generation-1")

    def test_unsigned_development_pack_is_not_trusted(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(AdmissionError):
                runtime.stage_pack("unsigned", PACK)
            self.assertEqual(runtime.active_generation_id, None)

    def test_missing_or_false_host_signature_verifier_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.make_signed_pack(Path(temp) / "pack-a")
            runtime_without_verifier = self.make_runtime(verifier=False)
            with self.assertRaises(AdmissionError):
                runtime_without_verifier.stage_pack("no-verifier", pack)

            runtime_false_verifier = MoanaKernelRuntime(
                trust_verifier=lambda manifest, raw, root: False,
            )
            with self.assertRaises(AdmissionError):
                runtime_false_verifier.stage_pack("bad-signature", pack)

    def test_expired_lease_cannot_be_released_as_completed(self):
        clock = FakeClock()
        runtime = self.make_runtime(clock=clock)
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            lease = runtime.issue_lease(
                "short-task",
                cpu_threads=1,
                memory_mib=64,
                runtime_seconds=10,
            )
            clock.advance(11)
            snapshot = runtime.lease_snapshot(lease["lease_id"])
            self.assertEqual(snapshot["state"], LeaseState.EXPIRED.value)
            with self.assertRaises(StateError):
                runtime.release_lease(lease["lease_id"])

    def test_resource_limits_and_forbidden_capabilities_are_rejected(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            base = dict(cpu_threads=1, memory_mib=64, runtime_seconds=10)
            with self.assertRaises(AdmissionError):
                runtime.issue_lease("two-cpus", **dict(base, cpu_threads=2))
            with self.assertRaises(AdmissionError):
                runtime.issue_lease("too-much-memory", **dict(base, memory_mib=257))
            with self.assertRaises(AdmissionError):
                runtime.issue_lease("too-long", **dict(base, runtime_seconds=61))
            with self.assertRaises(AdmissionError):
                runtime.issue_lease("network", **base, network=True)
            with self.assertRaises(AdmissionError):
                runtime.issue_lease("remote", **base, remote_dispatch=True)
            with self.assertRaises(AdmissionError):
                runtime.issue_lease("native", **base, native_build=True)

    def test_checkpoint_and_result_hash_are_validated(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            lease = runtime.issue_lease(
                "checkpointed-task",
                cpu_threads=1,
                memory_mib=64,
                runtime_seconds=30,
                requires_checkpoint=True,
            )
            with self.assertRaises(AdmissionError):
                runtime.release_lease(lease["lease_id"])
            with self.assertRaises(AdmissionError):
                runtime.release_lease(
                    lease["lease_id"],
                    checkpoint_id="cp",
                    result_sha256="not-a-hash",
                )
            released = runtime.release_lease(
                lease["lease_id"],
                checkpoint_id="cp",
                result_sha256="b" * 64,
            )
            self.assertEqual(released["state"], LeaseState.RELEASED.value)

    def test_finalize_requires_inactive_drained_generation(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            with self.assertRaises(StateError):
                runtime.finalize_generation("generation-1")

            self.stage_ready(runtime, temp, "generation-2")
            runtime.begin_drain("generation-1")
            runtime.activate_generation("generation-2")
            finalized = runtime.finalize_generation("generation-1")
            self.assertEqual(finalized["state"], GenerationState.FINALIZED.value)
            with self.assertRaises(StateError):
                runtime.rollback()

    def test_duplicate_generation_id_is_rejected(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            pack = self.make_signed_pack(Path(temp) / "pack")
            runtime.stage_pack("generation-1", pack)
            with self.assertRaises(StateError):
                runtime.stage_pack("generation-1", pack)

    def test_duplicate_manifest_keys_are_rejected(self):
        runtime = self.make_runtime()
        with tempfile.TemporaryDirectory() as temp:
            pack = self.make_signed_pack(Path(temp) / "pack", duplicate_pack_id=True)
            with self.assertRaises(AdmissionError):
                runtime.stage_pack("duplicate-keys", pack)

    def test_inflight_lease_limit_is_enforced(self):
        runtime = self.make_runtime(max_inflight=1)
        with tempfile.TemporaryDirectory() as temp:
            self.activate(runtime, temp, "generation-1")
            lease = runtime.issue_lease(
                "first",
                cpu_threads=1,
                memory_mib=64,
                runtime_seconds=30,
            )
            with self.assertRaises(AdmissionError):
                runtime.issue_lease(
                    "second",
                    cpu_threads=1,
                    memory_mib=64,
                    runtime_seconds=30,
                )
            runtime.release_lease(lease["lease_id"])
            second = runtime.issue_lease(
                "second",
                cpu_threads=1,
                memory_mib=64,
                runtime_seconds=30,
            )
            self.assertEqual(second["state"], LeaseState.ACTIVE.value)


if __name__ == "__main__":
    unittest.main(verbosity=2)
