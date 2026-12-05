#!/usr/bin/env python3
"""Assemble the unsigned, offline, byte-pinned B.41 parametric index pack."""
import argparse
import hashlib
import json
from pathlib import Path
from registry import open_regular_file_beneath, validate_pack

PINS={
    "moana-kernel/b41_parametric_index_entry.py":("verify.py","94575571ef2938d98da55b2bbc14eefddfd7da46b8e9209a9bb9535c77f57122"),
    "research/check_b41_affine_row_schur.py":("check_b41_affine_row_schur.py","205951292baa5c193cb62777ae5b9d12541e03c8190447a73e22f039501d3f29"),
    "research/check_b41_affine_row_face_min.py":("check_b41_affine_row_face_min.py","64fa107508d10aecb3015d538c6072bc5534a641579d88be33395eec40f3ac17"),
    "research/check_b41_polynomial_rank_event.py":("check_b41_polynomial_rank_event.py","563e1d69af0cb682502adb5bffe856d9e1badfa39967e2445101305b74297e2e"),
}
MAX_SOURCE_BYTES=65536


def json_bytes(x):
    return (json.dumps(x,sort_keys=True,indent=2,ensure_ascii=True,allow_nan=False)+"\n").encode()


def obj(properties):
    return {"type":"object","properties":properties,"required":sorted(properties),
            "additionalProperties":False}


def array(items,lo,hi):
    return {"type":"array","items":items,"minItems":lo,"maxItems":hi}


def integer(lo,hi):
    return {"type":"integer","minimum":lo,"maximum":hi}


def input_schema():
    r={"type":"string","pattern":r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$","maxLength":80}
    common={"schema":{"const":"moana.kernel.b41.parametric-index.v1"},
            "example_only":{"type":"boolean"},"tau":r}
    box=dict(common,mode={"const":"affine-row-box"},d=array(r,1,12),b=integer(0,11),
             A=array(array(r,1,12),1,12),row=integer(0,11),
             slopes=array(array(r,1,12),1,4),bounds=array(array(r,2,2),1,4))
    line=dict(common,mode={"const":"affine-matrix-line"},d=array(r,1,5),b=integer(0,4),
              A=array(array(r,1,8),1,5),B=array(array(r,1,8),1,5),interval=array(r,2,2))
    return {"$schema":"https://json-schema.org/draft/2020-12/schema",
            "$id":"moana.kernel.b41.parametric-index.v1","oneOf":[obj(box),obj(line)]}


def output_schema():
    r={"type":"string","pattern":r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$"}
    rational=obj({"kind":{"const":"rational-parameters"},"parameters":array(r,1,4),
                  "positive_index":{"anyOf":[{"type":"null"},integer(0,5)]}})
    algebraic=obj({"kind":{"const":"algebraic-rank-event"},
                   "polynomial_ascending":array(r,2,25),"isolating_interval":array(r,2,2),
                   "coefficient_signs":array(integer(-1,1),2,6),"positive_index":integer(0,5)})
    result=obj({"schema":{"const":"moana.kernel.b41.parametric-index-result.v1"},
                "mode":{"enum":["affine-row-box","affine-matrix-line"]},
                "example_only":{"type":"boolean"},
                "status":{"enum":["example-only-positive-index-certified","conditional-positive-index-certified",
                                  "lower-form-index-failure","inconclusive-budget"]},
                "required_positive_index":integer(1,12),"requested_metric_margin":r,
                "witness":{"oneOf":[{"type":"null"},rational,algebraic]},
                "input_sha256":{"type":"string","pattern":"^[a-f0-9]{64}$"},
                "input_bounds_independently_validated":{"const":False},
                "upstream_certificate_verified":{"const":False},"dispatch_authorized":{"const":False}})
    return dict(result,**{"$schema":"https://json-schema.org/draft/2020-12/schema",
                          "$id":"moana.kernel.b41.parametric-index-result.v1"})


def assemble(source_root,output):
    data={}
    for rel,(target,expected) in PINS.items():
        with open_regular_file_beneath(source_root,rel) as f:
            raw=f.read(MAX_SOURCE_BYTES+1)
        if len(raw)>MAX_SOURCE_BYTES or hashlib.sha256(raw).hexdigest()!=expected:
            raise ValueError(f"unapproved source bytes: {rel}")
        data[target]=raw
    data["certificate.schema.json"]=json_bytes(input_schema())
    data["result.schema.json"]=json_bytes(output_schema())
    data["example.json"]=json_bytes({"schema":"moana.kernel.b41.parametric-index.v1",
        "example_only":True,"mode":"affine-row-box","d":["1","1"],
        "A":[["0","1/2"],["1","0"]],"slopes":[["1","0"],["1","0"]],
        "row":0,"bounds":[["-2","2"],["-2","2"]],"b":1,"tau":"1"})
    data["irrational_failure_example.json"]=json_bytes({"schema":"moana.kernel.b41.parametric-index.v1",
        "example_only":True,"mode":"affine-matrix-line","d":["1","1","1"],
        "A":[["5/3","0","0"],["0","0","1"],["0","0","1"]],
        "B":[["0","0","0"],["4","3","0"],["4","-3","0"]],
        "interval":["0","1"],"b":2,"tau":"1"})
    roles={"verify.py":"entrypoint","certificate.schema.json":"input-schema",
           "result.schema.json":"output-schema"}
    artifacts=[{"path":p,"role":roles.get(p,"supporting-data"),"sha256":hashlib.sha256(v).hexdigest()}
               for p,v in sorted(data.items())]
    manifest={"abi_version":"moana.kernel.pack.v1",
        "pack_id":"navier-stokes.b41-parametric-index-reference","pack_version":"0.1.0",
        "domain_id":"pde.navier-stokes","kind":"certificate-verifier","lifecycle":"experimental",
        "trust_state":"unsigned-development","runtime_execution":False,"deterministic":True,
        "capabilities":["read-artifact"],"entrypoint":"verify.py",
        "input_schema":"certificate.schema.json","output_schema":"result.schema.json","artifacts":artifacts,
        "resource_profile":{"max_cpu_threads":1,"max_memory_mib":128,"max_runtime_seconds":30,
            "priority":"low","network":False,"remote_dispatch":False,"native_build":False},
        "backends":[{"backend_id":"python-reference","language":"python","status":"enabled",
            "abi_version":"moana.kernel.plugin.v1","artifact_path":"verify.py",
            "artifact_sha256":PINS["moana-kernel/b41_parametric_index_entry.py"][1]},
            {"backend_id":"zig","language":"zig","status":"disabled",
             "reason":"Requires measured bottleneck and exact differential verification."},
            {"backend_id":"arm64","language":"arm64-asm","status":"disabled",
             "reason":"Requires validated Zig backend and architecture-specific profiling."}]}
    output=Path(output)
    output.mkdir(mode=0o700,parents=False,exist_ok=False)
    for rel,body in sorted(data.items()):
        with (output/rel).open("xb") as f:
            f.write(body)
    with (output/"manifest.json").open("xb") as f:
        f.write(json_bytes(manifest))
    report=validate_pack(output)
    if (not report["manifest_valid"] or not report["artifact_hashes_valid"] or report["trusted"]
            or report["execution_allowed"] or report["dispatch_authorized"]):
        raise ValueError(f"unexpected registry decision: {report}")
    return report


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    print(json.dumps(assemble(Path(__file__).resolve().parents[1],args.output),sort_keys=True))
