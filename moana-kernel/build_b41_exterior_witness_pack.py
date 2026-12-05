#!/usr/bin/env python3
"""Assemble an unsigned, offline, byte-pinned B.41 exterior-witness pack."""
import argparse
import hashlib
import json
from pathlib import Path
from registry import open_regular_file_beneath, validate_pack

PINS = {
    "moana-kernel/b41_exterior_witness_entry.py": (
        "verify.py", "570b5ef0a739974f7780340c37cf9bd2daf89fcba14f9b48910b8aa09ad2d496"),
    "research/check_b41_exterior_moment.py": (
        "check_b41_exterior_moment.py", "1bf9bc1cc89db92708f817d5e883303329746f9a63ae6d2ecdd8d66ba6e82228"),
    "research/check_b41_exterior_quotient.py": (
        "check_b41_exterior_quotient.py", "27c337c38b2a5be58b270ac88b19b40270370f84d3839960bbc959336b603d00"),
    "research/check_b41_exterior_witness.py": (
        "check_b41_exterior_witness.py", "aaef44babe8472bbefb849a32b333ce2f47105681f1da422b294cede33935ac3"),
}
MAX_SOURCE_BYTES = 65536


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True,
                       allow_nan=False)+"\n").encode("utf-8")


def schema(properties, name):
    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": "moana.kernel.certificate.ns.b41-exterior-witness-"+name+".v1",
            "type": "object", "properties": properties,
            "required": sorted(properties), "additionalProperties": False}


def assemble(source_root, output):
    data = {}
    for rel, (target, expected) in PINS.items():
        with open_regular_file_beneath(source_root, rel) as stream:
            content = stream.read(MAX_SOURCE_BYTES+1)
        if len(content)>MAX_SOURCE_BYTES or hashlib.sha256(content).hexdigest()!=expected:
            raise ValueError(f"unapproved source bytes: {rel}")
        data[target] = content
    rational = {"type": "string", "pattern": r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$"}
    bounded = dict(rational, maxLength=156)
    vector = {"type": "array", "items": bounded, "minItems": 1, "maxItems": 6}
    matrix = {"type": "array", "items": vector, "minItems": 2, "maxItems": 6}
    data["certificate.schema.json"] = json_bytes(schema({
        "example_only": {"type":"boolean"},
        "d": dict(vector, minItems=2), "lo": matrix, "hi": matrix,
        "witness": matrix, "b": {"type":"integer","minimum":1,"maximum":5},
        "tau": bounded}, "input"))
    data["result.schema.json"] = json_bytes(schema({
        "example_only": {"type":"boolean"},
        "status": {"enum":["example-only-positive-index-certified",
                           "conditional-positive-index-certified","inconclusive"]},
        "criterion": {"enum":["rank","exterior","leading-product","aggregate","none"]},
        "required_positive_index": {"type":"integer","minimum":1,"maximum":5},
        "exterior_moment_upper": rational, "leading_product_lower": rational,
        "aggregate_moment_lower": {"anyOf":[{"type":"null"},rational]},
        "requested_metric_margin": rational,
        "input_bounds_independently_validated":{"const":False},
        "upstream_certificate_verified":{"const":False},
        "dispatch_authorized":{"const":False}}, "output"))
    data["example.json"] = json_bytes({
        "example_only": True, "d": ["1","1"], "lo":[["100","0"],["0","1/4"]],
        "hi":[["100","0"],["0","1/2"]], "b":1, "witness":[["1"],["0"]], "tau":"1/2"})
    roles = {"verify.py":"entrypoint","certificate.schema.json":"input-schema",
             "result.schema.json":"output-schema"}
    artifacts = [{"path":p, "role":roles.get(p,"supporting-data"),
                  "sha256":hashlib.sha256(body).hexdigest()} for p,body in sorted(data.items())]
    manifest = {
        "abi_version":"moana.kernel.pack.v1",
        "pack_id":"navier-stokes.b41-exterior-witness-reference",
        "pack_version":"0.1.0","domain_id":"pde.navier-stokes",
        "kind":"certificate-verifier","lifecycle":"experimental",
        "trust_state":"unsigned-development","runtime_execution":False,
        "deterministic":True,"capabilities":["read-artifact"],
        "entrypoint":"verify.py","input_schema":"certificate.schema.json",
        "output_schema":"result.schema.json","artifacts":artifacts,
        "resource_profile":{"max_cpu_threads":1,"max_memory_mib":128,
                            "max_runtime_seconds":30,"priority":"low",
                            "network":False,"remote_dispatch":False,"native_build":False},
        "backends":[{"backend_id":"python-reference","language":"python","status":"enabled",
                     "abi_version":"moana.kernel.plugin.v1","artifact_path":"verify.py",
                     "artifact_sha256":PINS["moana-kernel/b41_exterior_witness_entry.py"][1]},
                    {"backend_id":"zig","language":"zig","status":"disabled",
                     "reason":"Requires measured bottleneck and differential exact equivalence."},
                    {"backend_id":"arm64","language":"arm64-asm","status":"disabled",
                     "reason":"Requires a validated Zig backend and architecture-specific profiling."}]}
    output.mkdir(mode=0o700, parents=False, exist_ok=False)
    for rel, body in sorted(data.items()):
        with (output/rel).open("xb") as f:
            f.write(body)
    with (output/"manifest.json").open("xb") as f:
        f.write(json_bytes(manifest))
    report = validate_pack(output)
    if (not report["manifest_valid"] or not report["artifact_hashes_valid"]
            or report["trusted"] or report["execution_allowed"] or report["dispatch_authorized"]):
        raise ValueError(f"unexpected registry decision: {report}")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    print(json.dumps(assemble(Path(__file__).resolve().parents[1],args.output),sort_keys=True))
