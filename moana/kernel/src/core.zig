const std = @import("std");

pub const abi_version: u32 = 1;

pub const ModuleState = enum {
    active,
    quiescing,
    drained,
    candidate_loaded,
    verified,
    smoke_tested,
    switched,
    rollback_window,
    retired,
};

pub const SwapError = error{
    InvalidTransition,
    ActiveCallsRemain,
};

pub const Architecture = enum {
    aarch64_linux,
    x86_64_linux,
};

pub const PluginManifest = struct {
    abi: u32,
    architecture: Architecture,
    capabilities: u64,
    cpu_quota_pct: u8,
    memory_limit_pct: u8,
    max_parallel_jobs: u8,
    wall_clock_seconds: u32,
};

/// Advance one step in the hot-swap state machine.
/// The old module remains resident until the rollback window has closed.
pub fn advance(
    current: ModuleState,
    next: ModuleState,
    active_calls: usize,
) SwapError!ModuleState {
    const allowed = switch (current) {
        .active => next == .quiescing,
        .quiescing => next == .drained,
        .drained => next == .candidate_loaded,
        .candidate_loaded => next == .verified,
        .verified => next == .smoke_tested,
        .smoke_tested => next == .switched,
        .switched => next == .rollback_window,
        .rollback_window => next == .retired,
        .retired => false,
    };
    if (!allowed) return error.InvalidTransition;

    if ((current == .quiescing and next == .drained) or
        (current == .rollback_window and next == .retired))
    {
        if (active_calls != 0) return error.ActiveCallsRemain;
    }
    return next;
}

/// Roll back to the prior known-good module at a safe point.
pub fn rollback(current: ModuleState, active_calls: usize) SwapError!ModuleState {
    const candidate_was_loaded = switch (current) {
        .candidate_loaded, .verified, .smoke_tested, .switched, .rollback_window => true,
        else => false,
    };
    if (!candidate_was_loaded) return error.InvalidTransition;
    if (active_calls != 0) return error.ActiveCallsRemain;
    return .active;
}

/// Reject modules with incompatible ABI/architecture, excessive budgets,
/// or capabilities outside the host's allowlist.
pub fn validatePlugin(
    manifest: PluginManifest,
    host_abi: u32,
    host_architecture: Architecture,
    allowed_capabilities: u64,
) bool {
    return manifest.abi == host_abi and
        manifest.architecture == host_architecture and
        (manifest.capabilities & ~allowed_capabilities) == 0 and
        manifest.cpu_quota_pct > 0 and manifest.cpu_quota_pct <= 60 and
        manifest.memory_limit_pct > 0 and manifest.memory_limit_pct <= 70 and
        manifest.max_parallel_jobs == 1 and
        manifest.wall_clock_seconds > 0 and manifest.wall_clock_seconds <= 3600;
}

test "hot swap must drain active calls before loading and retiring" {
    try std.testing.expectError(
        error.InvalidTransition,
        advance(.active, .candidate_loaded, 0),
    );
    try std.testing.expectError(
        error.ActiveCallsRemain,
        advance(.quiescing, .drained, 1),
    );
    try std.testing.expectEqual(
        ModuleState.drained,
        try advance(.quiescing, .drained, 0),
    );
    try std.testing.expectError(
        error.ActiveCallsRemain,
        advance(.rollback_window, .retired, 1),
    );
    try std.testing.expectEqual(
        ModuleState.retired,
        try advance(.rollback_window, .retired, 0),
    );
}

test "rollback is only available after a candidate was loaded" {
    try std.testing.expectError(error.InvalidTransition, rollback(.active, 0));
    try std.testing.expectError(error.ActiveCallsRemain, rollback(.switched, 1));
    try std.testing.expectEqual(ModuleState.active, try rollback(.verified, 0));
}

test "plugin manifest enforces ABI architecture capabilities and budgets" {
    const manifest = PluginManifest{
        .abi = abi_version,
        .architecture = .aarch64_linux,
        .capabilities = 0b0011,
        .cpu_quota_pct = 60,
        .memory_limit_pct = 70,
        .max_parallel_jobs = 1,
        .wall_clock_seconds = 3600,
    };
    try std.testing.expect(validatePlugin(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0111,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version + 1,
        .aarch64_linux,
        0b0111,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version,
        .x86_64_linux,
        0b0111,
    ));
    try std.testing.expect(!validatePlugin(
        manifest,
        abi_version,
        .aarch64_linux,
        0b0001,
    ));
}
