"""Pure X48 publication receipt gate. Never authenticates or dispatches workers."""
from __future__ import annotations

import hashlib
import json
import re
from typing import Any

CANDIDATE_SCHEMA = "moana.publication.candidate.v1"
OBSERVATION_SCHEMA = "moana.publication.observation.v1"
MAX_FILES = 64
MAX_OBSERVATION_AGE = 300
_COMMON = {"task_id", "repository", "base_ref", "head_ref", "pr_number",
           "head_sha", "files"}
_CANDIDATE_KEYS = _COMMON | {"schema"}
_OBSERVATION_KEYS = _COMMON | {
    "schema", "state", "merge_sha", "main_sha", "merge_parents",
    "reachable_from_main", "merged_at", "observed_at", "changed_paths",
    "deleted_paths",
}


def _hex(value: Any, length: int) -> bool:
    return type(value) is str and re.fullmatch(rf"[0-9a-f]{{{length}}}", value) is not None


def _integer(value: Any, lo: int, hi: int) -> bool:
    return type(value) is int and lo <= value <= hi


def _token(value: Any) -> bool:
    return type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", value) is not None


def _repository(value: Any) -> bool:
    return type(value) is str and len(value.split("/")) == 2 and all(_token(p) for p in value.split("/"))


def _path(value: Any) -> bool:
    if type(value) is not str or not 1 <= len(value) <= 512:
        return False
    if not re.fullmatch(r"[A-Za-z0-9._/-]+", value):
        return False
    return all(p not in {"", ".", ".."} and p.lower() != ".git"
               for p in value.split("/"))


def _ref(value: Any) -> bool:
    return (_path(value) and len(value) <= 200 and ".." not in value
            and not value.startswith("-")
            and all(not p.startswith(".") and not p.endswith((".lock", "."))
                    for p in value.split("/")))


def _manifest(value: Any) -> bool:
    return (type(value) is dict and 1 <= len(value) <= MAX_FILES
            and all(_path(p) and type(m) is dict and set(m) == {"sha256", "mode"}
                    and _hex(m["sha256"], 64) and m["mode"] in ("100644", "100755")
                    for p, m in value.items()))


def _common_valid(value: dict[str, Any]) -> bool:
    return (_token(value["task_id"]) and _repository(value["repository"])
            and _ref(value["base_ref"]) and _ref(value["head_ref"])
            and value["base_ref"] != value["head_ref"]
            and _integer(value["pr_number"], 1, 2**31-1)
            and _hex(value["head_sha"], 40) and _manifest(value["files"]))


def observation_digest(observation: dict[str, Any]) -> str:
    """Canonical JSON digest, NOT a signature or authentication mechanism."""
    return hashlib.sha256(json.dumps(
        observation, sort_keys=True, separators=(",", ":"),
        ensure_ascii=True, allow_nan=False,
    ).encode("ascii")).hexdigest()


def validate_publication(candidate: Any, observation: Any, *,
                         expected_repository: str, expected_base_ref: str,
                         trusted_observation_digests: frozenset[str],
                         now: int, max_age: int = MAX_OBSERVATION_AGE) -> dict[str, Any]:
    """Accept only an exact, fresh, externally authenticated merge observation.

    The caller owns the trusted digest set and must verify the GitHub readback,
    file modes/content, full changed-file list and actual commit ancestry before
    inserting an observation digest. A worker-supplied digest is never trusted.
    This gate does not mark a scientific theorem verified, grant a lease, or
    grant dispatch permission. It does not perform I/O.
    """
    result = {"publication_complete": False, "dispatch_authorized": False,
              "scientific_verification": "not_assessed", "receipt_digest": None,
              "reasons": []}
    errors = result["reasons"]
    if not (_repository(expected_repository) and _ref(expected_base_ref)
            and _integer(now, 1, 2**63-1)
            and _integer(max_age, 1, MAX_OBSERVATION_AGE)
            and type(trusted_observation_digests) is frozenset
            and len(trusted_observation_digests) <= 1024
            and all(_hex(x, 64) for x in trusted_observation_digests)):
        errors.append("invalid_trusted_configuration")
        return result

    if (type(candidate) is not dict or set(candidate) != _CANDIDATE_KEYS
            or candidate["schema"] != CANDIDATE_SCHEMA or not _common_valid(candidate)):
        errors.append("invalid_candidate")
        return result
    if (type(observation) is not dict or set(observation) != _OBSERVATION_KEYS
            or observation["schema"] != OBSERVATION_SCHEMA or not _common_valid(observation)):
        errors.append("invalid_observation")
        return result

    if (candidate["repository"] != expected_repository
            or candidate["base_ref"] != expected_base_ref):
        errors.append("wrong_repository_or_base")
    if any(candidate[key] != observation[key] for key in _COMMON):
        errors.append("candidate_observation_mismatch")

    merge, main, parents = (observation["merge_sha"], observation["main_sha"],
                            observation["merge_parents"])
    if (not _hex(merge, 40) or not _hex(main, 40)
            or type(parents) is not list or len(parents) != 2
            or not all(_hex(p, 40) for p in parents)
            or parents[0] == parents[1] or parents[1] != candidate["head_sha"]
            or merge in parents or main == candidate["head_sha"]):
        errors.append("invalid_exact_head_merge")
    if observation["state"] != "MERGED" or observation["reachable_from_main"] is not True:
        errors.append("merge_not_confirmed_on_main")

    changed, deleted = observation["changed_paths"], observation["deleted_paths"]
    if (type(changed) is not list or not 1 <= len(changed) <= MAX_FILES
            or not all(_path(p) for p in changed)
            or len(set(changed)) != len(changed)
            or set(changed) != set(candidate["files"])
            or type(deleted) is not list or deleted != []):
        errors.append("unexpected_changed_paths")

    merged_at, observed_at = observation["merged_at"], observation["observed_at"]
    if (not _integer(merged_at, 1, 2**63-1)
            or not _integer(observed_at, 1, 2**63-1)
            or not merged_at <= observed_at <= now
            or now-observed_at > max_age):
        errors.append("stale_or_invalid_observation_time")

    if errors:
        return result
    digest = observation_digest(observation)
    if digest not in trusted_observation_digests:
        errors.append("untrusted_observation_digest")
        return result
    result["receipt_digest"] = digest
    result["publication_complete"] = True
    return result
