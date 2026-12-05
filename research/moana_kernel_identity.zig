const ABI_VERSION: u32 = 1;

const KernelContextV1 = extern struct {
    abi_version: u32,
    flags: u32,
    input_ptr: ?[*]const u8,
    input_len: u64,
    output_ptr: ?[*]u8,
    output_capacity: u64,
    output_len: ?*u64,
};

const SelfTestFn = *const fn () callconv(.c) i32;
const RunFn = *const fn (*const KernelContextV1) callconv(.c) i32;

const KernelV1 = extern struct {
    abi_version: u32,
    struct_size: u32,
    name: [*:0]const u8,
    self_test: SelfTestFn,
    run: RunFn,
};

fn selfTest() callconv(.c) i32 {
    return 0;
}

fn run(ctx: *const KernelContextV1) callconv(.c) i32 {
    if (ctx.abi_version != ABI_VERSION) return -1;
    const input = ctx.input_ptr orelse return -2;
    const output = ctx.output_ptr orelse return -3;
    const output_len = ctx.output_len orelse return -4;
    if (ctx.input_len > ctx.output_capacity) return -5;

    const len: usize = @intCast(ctx.input_len);
    @memcpy(output[0..len], input[0..len]);
    output_len.* = ctx.input_len;
    return 0;
}

const kernel = KernelV1{
    .abi_version = ABI_VERSION,
    .struct_size = @intCast(@sizeOf(KernelV1)),
    .name = "identity-copy",
    .self_test = selfTest,
    .run = run,
};

export fn moana_kernel_v1() callconv(.c) *const KernelV1 {
    return &kernel;
}
