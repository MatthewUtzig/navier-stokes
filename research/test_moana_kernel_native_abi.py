"""Optional native C ABI smoke test for the Moana kernel loader.

The verifier callback is deliberately permissive only inside this test fixture;
production code must keep signed-manifest verification enabled.
"""
import platform
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from moana_kernel_loader import KernelError, KernelManager


C_SOURCE = r"""
#include <stdint.h>
#include <stddef.h>
#include <string.h>

typedef struct {
    uint32_t abi_version;
    uint32_t flags;
    uint8_t *input_ptr;
    uint64_t input_len;
    uint8_t *output_ptr;
    uint64_t output_capacity;
    uint64_t *output_len;
} KernelContextV1;

typedef int32_t (*SelfTestFn)(void);
typedef int32_t (*RunFn)(KernelContextV1 *);

typedef struct {
    uint32_t abi_version;
    uint32_t struct_size;
    const char *name;
    SelfTestFn self_test;
    RunFn run;
} KernelV1;

static int32_t self_test(void) { return 0; }

static int32_t run_kernel(KernelContextV1 *ctx) {
    if (!ctx || ctx->abi_version != 1 || !ctx->output_len) return -1;
    if (ctx->input_len > ctx->output_capacity) return -2;
    if (ctx->input_len && (!ctx->input_ptr || !ctx->output_ptr)) return -3;
    if (ctx->input_len) memcpy(ctx->output_ptr, ctx->input_ptr, (size_t)ctx->input_len);
    *ctx->output_len = ctx->input_len;
    return 0;
}

static KernelV1 api = {1, sizeof(KernelV1), "c-identity-v1", self_test, run_kernel};

__attribute__((visibility("default")))
const KernelV1 *moana_kernel_v1(void) { return &api; }
"""


@unittest.skipUnless(platform.system() == "Linux" and shutil.which("cc"),
                     "requires Linux and a C compiler")
class NativeKernelAbiTests(unittest.TestCase):
    def test_native_abi_round_trip_zero_length_and_capacity(self):
        with tempfile.TemporaryDirectory(prefix="moana-abi-") as tmp:
            root = Path(tmp)
            source = root / "identity.c"
            library = root / "libidentity.so"
            source.write_text(C_SOURCE, encoding="utf-8")
            subprocess.run(
                ["cc", "-shared", "-fPIC", "-O2", "-o", str(library), str(source)],
                check=True,
                capture_output=True,
                text=True,
            )
            manager = KernelManager(
                manifest_verifier=lambda _path: True,
                max_buffer_bytes=1024,
            )
            self.assertEqual(manager.swap(str(library)), "c-identity-v1")
            self.assertEqual(manager.run(b"Navier-Stokes ABI"), b"Navier-Stokes ABI")
            self.assertEqual(manager.run(b""), b"")
            with self.assertRaisesRegex(KernelError, "status -2"):
                manager.run(b"payload", output_capacity=1)
            with self.assertRaisesRegex(KernelError, "buffer limit"):
                manager.run(b"12345", output_capacity=2048)


if __name__ == "__main__":
    unittest.main(verbosity=2)
