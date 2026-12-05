import json
from pathlib import Path
from verify import verify_bytes


def rejected(raw):
    try:
        verify_bytes(raw)
    except ValueError:
        return
    raise AssertionError("unsound receipt acceptance")


def main():
    raw = Path(__file__).with_name("example.json").read_bytes()
    good = json.loads(raw)
    result = verify_bytes(raw)
    assert result["eta"] == "1/4" and result["block_tests"] == 1
    assert not result["dispatch_authorized"] and not result["upstream_mapping_verified"]
    for key, value in (("eta","3"),("eta","0"),("metric_diagonal",["1","0","1"]),
                       ("R",[["0","-1","1"]]),("G",[["1"]]),
                       ("max_block_tests",True),("max_block_tests",129),
                       ("eta",0.25),("unknown","1")):
        bad = dict(good); bad[key] = value
        rejected(json.dumps(bad).encode())
    rejected(raw.replace(b'"eta":', b'"eta":"1/4","eta":', 1))
    rejected(b"x"*65537)
    cycle = dict(good, G=[["5","1"],["1","5"]], R=[["1","1"]],
                 metric_diagonal=["1","1"], max_block_tests=1)
    rejected(json.dumps(cycle).encode())
    cycle["max_block_tests"] = 2
    assert verify_bytes(json.dumps(cycle).encode())["block_tests"] == 2
    print("PASS: positive forest and cycle receipts, 12 rejection cases")


if __name__ == "__main__":
    main()
