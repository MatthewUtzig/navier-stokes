const PI: f64 = 3.14159265358979323846264338327950288;
const TWO_PI: f64 = 6.28318530717958647692528676655900576;

export fn moana_abi_version() u32 {
    return 1;
}

// Returns source-circulation-free Biot–Savart kernels for one circular ring.
// Multiply both outputs by the source circulation Gamma.
// out_r = radial velocity at (Rt, 0, zt); out_z = axial velocity.
// Error codes: 1 invalid geometry/sample count, 2 singular denominator,
// 3 null output pointer.
export fn moana_ring_kernel(
    rt: f64,
    rs: f64,
    h: f64,
    n: u32,
    out_r: ?*f64,
    out_z: ?*f64,
) i32 {
    if (!(rt > 0.0 and rt < 1.0e12) or
        !(rs > 0.0 and rs < 1.0e12) or
        !(h != 0.0 and h > -1.0e12 and h < 1.0e12) or
        n < 16 or n > 10000000)
    {
        return 1;
    }
    const radial_out = out_r orelse return 3;
    const axial_out = out_z orelse return 3;

    var radial_sum: f64 = 0.0;
    var axial_sum: f64 = 0.0;
    var i: u32 = 0;
    const nf: f64 = @floatFromInt(n);
    while (i < n) : (i += 1) {
        const fi: f64 = @floatFromInt(i);
        const phi = TWO_PI * (fi + 0.5) / nf;
        const c = @cos(phi);
        const d2 = rt * rt + rs * rs - 2.0 * rt * rs * c + h * h;
        if (!(d2 > 0.0 and d2 < 1.0e300)) {
            return 2;
        }
        const inv_d3 = 1.0 / (d2 * @sqrt(d2));
        radial_sum += c * inv_d3;
        axial_sum += (rs - rt * c) * inv_d3;
    }

    const dphi = TWO_PI / nf;
    radial_out.* = rs * h * radial_sum * dphi / (4.0 * PI);
    axial_out.* = rs * axial_sum * dphi / (4.0 * PI);
    return 0;
}
