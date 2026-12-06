import ctypes
import unittest

from moana_kernel_loader import (
    ABI_VERSION,
    DEFAULT_BUFFER_BYTES,
    MAX_BUFFER_BYTES,
    KernelContextV1,
    KernelError,
    KernelManager,
    KernelV1,
    RunFn,
    SelfTestFn,
)


class FakeEntry:
    def __init__(self, pointer):
        self.pointer = pointer
        self.restype = None
        self.argtypes = None

    def __call__(self):
        return self.pointer


class FakeLibrary:
    def __init__(self, name, *, abi_version=ABI_VERSION, self_test_status=0, run_status=0):
        self._self_test_callback = SelfTestFn(lambda: self_test_status)

        def run(context_pointer):
            context = context_pointer.contents
            if run_status:
                return run_status
            if context.abi_version != ABI_VERSION:
                return -1
            if context.input_len > context.output_capacity:
                return -2
            if context.input_len:
                ctypes.memmove(context.output_ptr, context.input_ptr, context.input_len)
            context.output_len.contents.value = context.input_len
            return 0

        self._run_callback = RunFn(run)
        self._api = KernelV1(
            abi_version,
            ctypes.sizeof(KernelV1),
            name.encode("utf-8"),
            self._self_test_callback,
            self._run_callback,
        )
        self._pointer = ctypes.pointer(self._api)
        self.moana_kernel_v1 = FakeEntry(self._pointer)


class KernelLoaderTests(unittest.TestCase):
    def manager(self, libraries, signed=None, max_buffer_bytes=DEFAULT_BUFFER_BYTES):
        signed = set(libraries) if signed is None else set(signed)
        return KernelManager(
            library_loader=lambda path: libraries[path],
            manifest_verifier=lambda path: path in signed,
            max_buffer_bytes=max_buffer_bytes,
        )

    def test_load_and_run_identity_kernel(self):
        manager = self.manager({"v1": FakeLibrary("identity-v1")})
        self.assertEqual(manager.swap("v1"), "identity-v1")
        self.assertEqual(manager.run(b"navier-stokes"), b"navier-stokes")

    def test_unsigned_module_is_rejected_before_loading(self):
        manager = self.manager({"v1": FakeLibrary("identity-v1")}, signed=set())
        with self.assertRaisesRegex(KernelError, "manifest"):
            manager.swap("v1")
        self.assertIsNone(manager.current_name)

    def test_wrong_abi_is_rejected(self):
        manager = self.manager({"bad": FakeLibrary("bad", abi_version=2)})
        with self.assertRaisesRegex(KernelError, "ABI version"):
            manager.swap("bad")

    def test_small_struct_is_rejected(self):
        library = FakeLibrary("small")
        library._api.struct_size = 1
        manager = self.manager({"small": library})
        with self.assertRaisesRegex(KernelError, "too small"):
            manager.swap("small")

    def test_failed_self_test_is_rejected(self):
        manager = self.manager({"bad": FakeLibrary("bad", self_test_status=1)})
        with self.assertRaisesRegex(KernelError, "self-test"):
            manager.swap("bad")

    def test_failed_swap_keeps_current_kernel(self):
        manager = self.manager({
            "good": FakeLibrary("good"),
            "bad": FakeLibrary("bad", abi_version=99),
        })
        manager.swap("good")
        with self.assertRaises(KernelError):
            manager.swap("bad")
        self.assertEqual(manager.current_name, "good")

    def test_old_kernel_is_retained_until_inflight_lease_drains(self):
        manager = self.manager({
            "v1": FakeLibrary("kernel-v1"),
            "v2": FakeLibrary("kernel-v2"),
        })
        manager.swap("v1")
        with manager.lease() as old:
            manager.swap("v2")
            self.assertEqual(old.name, "kernel-v1")
            self.assertEqual(manager.current_name, "kernel-v2")
            self.assertEqual(manager.retired_count, 1)
        self.assertEqual(manager.retired_count, 0)

    def test_output_capacity_error_is_propagated(self):
        manager = self.manager({"v1": FakeLibrary("identity-v1")})
        manager.swap("v1")
        with self.assertRaisesRegex(KernelError, "status -2"):
            manager.run(b"long-input", output_capacity=2)

    def test_run_requires_active_kernel(self):
        manager = self.manager({})
        with self.assertRaisesRegex(KernelError, "no kernel"):
            manager.run(b"x")

    def test_input_and_output_buffers_are_capped_before_allocation(self):
        manager = self.manager({"v1": FakeLibrary("identity-v1")}, max_buffer_bytes=4)
        manager.swap("v1")
        with self.assertRaisesRegex(KernelError, "input exceeds"):
            manager.run(b"12345")
        with self.assertRaisesRegex(KernelError, "output capacity exceeds"):
            manager.run(b"1234", output_capacity=5)
        self.assertEqual(manager.run(b"1234"), b"1234")

    def test_buffer_limit_configuration_is_strictly_bounded(self):
        for value in (0, -1, True, MAX_BUFFER_BYTES + 1, float(DEFAULT_BUFFER_BYTES)):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    KernelManager(max_buffer_bytes=value)


if __name__ == "__main__":
    unittest.main()
