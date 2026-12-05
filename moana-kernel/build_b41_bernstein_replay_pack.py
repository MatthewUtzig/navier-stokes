#!/usr/bin/env python3
"""Assemble an unsigned, offline, byte-pinned correlated B.41 replay pack."""
import argparse
import hashlib
import json
from pathlib import Path
from registry import open_regular_file_beneath, validate_pack

ENTRY = "moana-kernel/b41_bernstein_replay_entry.py"
PINS = {
    ENTRY: ("verify.py", "29a367636a6a3ce1a8d34362155f495e2c9269630a16debc2e9de06c15361dd6"),
    "research/b41_descartes_index.py": ("b41_descartes_index.py", "ce358a685485bad93e79c1a30affa3b96f19ba29bde735171c64b1966633e12c"),
    "research/bernstein_cell_bound.py": ("bernstein_cell_bound.py", "b4f8238edba69d54c5ab0794a764ea7f7e15ba1eb14eb193a0cfebfb5f459737"),
    "research/bernstein_matrix_bound.py": ("bernstein_matrix_bound.py", "61fc09a8eebe675f83e2cf03d092eb5ac35e69e1a639e32ee0eec0291e453c77"),
    "research/bernstein_characteristic_bound.py": ("bernstein_characteristic_bound.py", "7b41253c5347edf6562dc8f692611ce7a1c2a76f912dba4c197858ec72b42bb5"),
    "research/bernstein_principal_minor_bound.py": ("bernstein_principal_minor_bound.py", "341676e2c4b4513e4b2f504045e08f327d3b7f49683ab6d78721ed75048a5de6"),
    "research/b41_bernstein_positive_index.py": ("b41_bernstein_positive_index.py", "4ee4bd6bcf86db22c9890c0529db95e477b823426e97a1409ca01bf1b9e3db9d"),
    "research/b41_bernstein_index_replay.py": ("b41_bernstein_index_replay.py", "f6a172c752c021e1f6d6d8209d195602e2ab9399bf2372ce1a16567474b0ad26"),
}
MAX_SOURCE_BYTES = 65536


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True,
                       allow_nan=False)+"\n").encode("ascii")


def obj(props):
    return {"type":"object", "properties":props, "required":sorted(props),
            "additionalProperties":False}


def schema(props, name):
    return {"$schema":"https://json-schema.org/draft/2020-12/schema",
            "$id":"moana.kernel.certificate.ns.b41-bernstein-replay-"+name+".v1",
            **obj(props)}


def integer(lo, hi):
    return {"type":"integer", "minimum":lo, "maximum":hi}


def nullable(value):
    return {"anyOf":[{"type":"null"},value]}


def assemble(source_root, output):
    data = {}
    for rel, (target, expected) in PINS.items():
        with open_regular_file_beneath(source_root, rel) as stream:
            body = stream.read(MAX_SOURCE_BYTES+1)
        if len(body)>MAX_SOURCE_BYTES or hashlib.sha256(body).hexdigest()!=expected:
            raise ValueError(f"unapproved source bytes: {rel}")
        data[target]=body

    rational={"type":"string","maxLength":96,
              "pattern":r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$"}
    term={"type":"array","minItems":5,"maxItems":5,
          "prefixItems":[integer(0,3),integer(0,3),integer(0,6),integer(0,6),rational],
          "items":False}
    digest={"type":"string","pattern":"^[0-9a-f]{64}$"}
    path={"type":"string","maxLength":6,"pattern":"^[0123]*$"}
    matrix_schema="navier_stokes.bernstein_positive_index.v1"
    cover_schema="navier_stokes.bernstein_positive_index_cover.v1"
    data["certificate.schema.json"]=json_bytes(schema({
        "example_only":{"type":"boolean"},
        "matrix":obj({"schema":{"const":matrix_schema},"dimension":integer(1,4),
                      "terms":{"type":"array","maxItems":490,"items":term},
                      "threshold":rational,"max_nonpositive":integer(0,3),
                      "max_depth":integer(0,6),"max_cells":integer(1,256)}),
        "cover":obj({"schema":{"const":cover_schema},"input_sha256":digest,
                     "leaf_paths":{"type":"array","minItems":1,"maxItems":256,
                                   "uniqueItems":True,"items":path}})
    }, "input"))
    data["result.schema.json"]=json_bytes(schema({
        "example_only":{"type":"boolean"},
        "status":{"enum":["example-only-positive-index-certified",
                          "conditional-positive-index-certified","inconclusive"]},
        "visited":integer(1,256),"certified_leaves":integer(0,256),
        "positive_index_lower_bound":nullable(integer(1,4)),
        "max_nonpositive":nullable(integer(0,3)),
        "failed_leaf":nullable(path),"input_sha256":digest,
        "input_bounds_independently_validated":{"const":False},
        "upstream_certificate_verified":{"const":False},
        "dispatch_authorized":{"const":False}
    }, "output"))
    matrix={"schema":matrix_schema,"dimension":2,
            "terms":[[0,0,0,0,"1"],[1,1,0,0,"-1"]],
            "threshold":"0","max_nonpositive":1,"max_depth":0,"max_cells":1}
    matrix_hash=hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(",",":"),
                        ensure_ascii=True,allow_nan=False).encode("ascii")).hexdigest()
    data["example.json"]=json_bytes({"example_only":True,"matrix":matrix,
        "cover":{"schema":cover_schema,"input_sha256":matrix_hash,"leaf_paths":[""]}})

    roles={"verify.py":"entrypoint","certificate.schema.json":"input-schema",
           "result.schema.json":"output-schema"}
    artifacts=[{"path":name,"role":roles.get(name,"supporting-data"),
                "sha256":hashlib.sha256(body).hexdigest()}
               for name,body in sorted(data.items())]
    manifest={
        "abi_version":"moana.kernel.pack.v1",
        "pack_id":"navier-stokes.b41-bernstein-replay-reference",
        "pack_version":"0.1.0","domain_id":"pde.navier-stokes",
        "kind":"certificate-verifier","lifecycle":"experimental",
        "trust_state":"unsigned-development","runtime_execution":False,
        "deterministic":True,"capabilities":["read-artifact"],
        "entrypoint":"verify.py","input_schema":"certificate.schema.json",
        "output_schema":"result.schema.json","artifacts":artifacts,
        "resource_profile":{"max_cpu_threads":1,"max_memory_mib":128,
                            "max_runtime_seconds":30,"priority":"low",
                            "network":False,"remote_dispatch":False,"native_build":False},
        "backends":[{"backend_id":"python-reference","language":"python",
                     "status":"enabled","abi_version":"moana.kernel.plugin.v1",
                     "artifact_path":"verify.py","artifact_sha256":PINS[ENTRY][1]},
                    {"backend_id":"zig","language":"zig","status":"disabled",
                     "reason":"Requires measured bottleneck and differential exact equivalence."},
                    {"backend_id":"arm64","language":"arm64-asm","status":"disabled",
                     "reason":"Requires a validated Zig backend and architecture-specific profiling."}]
    }
    output.mkdir(mode=0o700,parents=False,exist_ok=False)
    for name,body in sorted(data.items()):
        with (output/name).open("xb") as stream:
            stream.write(body)
    with (output/"manifest.json").open("xb") as stream:
        stream.write(json_bytes(manifest))
    report=validate_pack(output)
    if (not report["manifest_valid"] or not report["artifact_hashes_valid"]
            or report["trusted"] or report["execution_allowed"] or report["dispatch_authorized"]):
        raise ValueError(f"unexpected registry decision: {report}")
    return report


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    print(json.dumps(assemble(Path(__file__).resolve().parents[1],args.output),sort_keys=True))
