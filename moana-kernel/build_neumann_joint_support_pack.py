#!/usr/bin/env python3
"""Build an unsigned, offline, byte-pinned Neumann joint-support reference pack."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from registry import open_regular_file_beneath, validate_pack

ENTRY = "research/check_neumann_joint_support_supersolution.py"
SCHEMA_SOURCE = "moana-kernel/packs/navier_stokes/interval_matrix_neumann/certificate.schema.json"
PINS = {
    "research/check_neumann_signed_square.py":
        "86be609ccc8341a5fb41e12764219b4d4c5429ddb9b9a894d8661346b1e4ee02",
    "research/check_neumann_exact_original_box.py":
        "a8ef29958ddecc8b86dd9e2934885a65a948997d59ec742f97f21828b39e13fc",
    "research/check_neumann_exact_operator_support.py":
        "62e25d8adfb735dc5b527c695b0658dbf8cb4b6760c63cffc09ce6131a145776",
    ENTRY:
        "85c2338b7451455cb7ce31175249d24f5bc49206128ebc8220948e8e79372177",
    "moana-kernel/packs/navier_stokes/interval_matrix_neumann/verify.py":
        "fef7142873e65aab081823d0732bfaf287021de91ab8a1cffe50704459db27bd",
    SCHEMA_SOURCE:
        "f7e66d5a88d6c6b2a536989a226c3b770136a8ab22fe6b85b17f81280944653e",
}
MAX_SOURCE_BYTES = 128 * 1024


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True,
                       allow_nan=False) + "\n").encode("utf-8")


def load_pinned(root: Path) -> dict[str, bytes]:
    out = {}
    for rel, expected in PINS.items():
        with open_regular_file_beneath(root, rel) as stream:
            data = stream.read(MAX_SOURCE_BYTES+1)
        if len(data)>MAX_SOURCE_BYTES or hashlib.sha256(data).hexdigest()!=expected:
            raise ValueError(f"unapproved source bytes: {rel}")
        out[rel] = data
    return out


def output_schema() -> dict[str, Any]:
    rational = {"type":"string","pattern":r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$"}
    arr = {"type":"array","items":rational}
    cand = {"type":"object","additionalProperties":False,
            "required":["orientation","method","inverse_norm_inf_upper"],
            "properties":{
                "orientation":{"enum":["right","left"]},
                "method":{"enum":["first-power","exact-original-box-edge-hull",
                                  "joint-operator-support","joint-support-supersolution"]},
                "inverse_norm_inf_upper":rational,"square_q":rational,
                "weights":arr,"row_support":arr,"numerator_norm":rational,
                "supersolution":arr,"fixed_point_lower":arr,
                "fixed_point_weighted_error_upper":rational,"refinement_bounds":arr}}
    return {"$schema":"https://json-schema.org/draft/2020-12/schema",
            "type":"object","additionalProperties":False,
            "required":["matrix_id","example_only","status","selected","candidates",
                        "input_bounds_independently_validated","evidence_hashes_rehashed"],
            "properties":{
                "matrix_id":{"type":"string","minLength":1,"maxLength":128},
                "example_only":{"type":"boolean"},
                "status":{"enum":["example-only-invertible",
                                  "conditional-invertibility-certified","inconclusive"]},
                "selected":{"anyOf":[{"type":"null"},cand]},
                "candidates":{"type":"array","items":cand},
                "input_bounds_independently_validated":{"const":False},
                "evidence_hashes_rehashed":{"const":False}}}


def assemble(source_root: Path, output: Path) -> dict[str, Any]:
    """Copy only pinned bytes; never run pack code or replace an existing output."""
    source_root = source_root.resolve(strict=True)
    data = load_pinned(source_root)
    schema = json.loads(data.pop(SCHEMA_SOURCE))
    schema["$id"] = "moana.kernel.certificate.ns.neumann-joint-support-input.v1"
    schema["title"] = "Small-block Neumann joint-support reference input"
    schema["properties"]["dimension"]["maximum"] = 5
    for name in ("weights","matrix_interval","approx_inverse"):
        s = schema["properties"][name]
        s["maxItems"] = 5
        if name!="weights":
            s["items"]["maxItems"] = 5
    data["certificate.schema.json"] = json_bytes(schema)
    data["result.schema.json"] = json_bytes(output_schema())
    artifacts = []
    for path, body in sorted(data.items()):
        role = ("entrypoint" if path==ENTRY else "input-schema" if path=="certificate.schema.json"
                else "output-schema" if path=="result.schema.json" else "supporting-data")
        artifacts.append({"path":path,"role":role,"sha256":hashlib.sha256(body).hexdigest()})
    manifest = {
        "abi_version":"moana.kernel.pack.v1",
        "pack_id":"navier-stokes.neumann-joint-support-reference",
        "pack_version":"0.1.0","domain_id":"pde.navier-stokes",
        "kind":"certificate-verifier","lifecycle":"experimental",
        "trust_state":"unsigned-development","runtime_execution":False,
        "deterministic":True,"capabilities":["read-artifact"],
        "entrypoint":ENTRY,"input_schema":"certificate.schema.json",
        "output_schema":"result.schema.json","artifacts":artifacts,
        "resource_profile":{"max_cpu_threads":1,"max_memory_mib":128,
                            "max_runtime_seconds":30,"priority":"low",
                            "network":False,"remote_dispatch":False,"native_build":False},
        "backends":[{"backend_id":"python-reference","language":"python","status":"enabled",
                     "abi_version":"moana.kernel.plugin.v1","artifact_path":ENTRY,
                     "artifact_sha256":PINS[ENTRY]},
                    {"backend_id":"zig-accelerator","language":"zig","status":"disabled",
                     "reason":"No profiled CPU bottleneck or differential exact-rational Zig backend."}],
    }
    output.mkdir(mode=0o700,parents=False,exist_ok=False)
    for rel,body in sorted(data.items()):
        target=output/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        with target.open("xb") as f:
            f.write(body)
    with (output/"manifest.json").open("xb") as f:
        f.write(json_bytes(manifest))
    report=validate_pack(output)
    if not report["manifest_valid"] or not report["artifact_hashes_valid"] or report["dispatch_authorized"]:
        raise ValueError(f"built reference pack failed registry validation: {report}")
    return report


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path,help="new directory on an approved scratch filesystem")
    args=parser.parse_args()
    report=assemble(Path(__file__).resolve().parents[1],args.output)
    print(json.dumps(report,sort_keys=True))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
