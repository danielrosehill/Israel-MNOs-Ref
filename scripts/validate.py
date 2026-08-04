#!/usr/bin/env python3
"""Validate data/operators.json against schema/operators.schema.json.

Two passes. The first is plain JSON Schema. The second checks the things a
schema cannot express: that every id referenced actually exists, that each PLMN
is really the concatenation of its MCC and MNC, and that an MVNO is nested
under the MNO its host_mno names. Those cross-references are the parts that rot
first when records are edited by hand.

Usage:
    python3 scripts/validate.py            # validate the repo's data file
    python3 scripts/validate.py FILE       # validate some other file

Exits non-zero on any error. Warnings do not affect the exit code.
"""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO / "schema" / "operators.schema.json"
DEFAULT_DATA_PATH = REPO / "data" / "operators.json"


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def schema_pass(data, schema, errors):
    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        print("note: jsonschema not installed, skipping schema pass "
              "(pip install jsonschema)")
        return
    validator = Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        where = "/".join(str(p) for p in err.path) or "<root>"
        errors.append(f"schema: {where}: {err.message}")


def walk_operators(data):
    """Yield (operator, parent_or_None) for every operator in the tree."""
    for mno in data.get("operators", []):
        yield mno, None
        for mvno in mno.get("mvnos", []):
            yield mvno, mno


def integrity_pass(data, errors, warnings):
    source_ids = {s["id"] for s in data.get("sources", [])}
    operator_ids = {op["id"] for op, _ in walk_operators(data)}
    seen_plmn = {}

    def check_source_refs(refs, where):
        for ref in refs or []:
            if ref not in source_ids:
                errors.append(f"{where}: unknown source id '{ref}'")

    for op, parent in walk_operators(data):
        oid = op["id"]

        check_source_refs(op.get("sources"), f"{oid}.sources")

        cid = op.get("carrier_id")
        if cid:
            expected = cid["mcc"] + cid["mnc"]
            if cid["plmn"] != expected:
                errors.append(
                    f"{oid}.carrier_id: plmn '{cid['plmn']}' is not "
                    f"mcc+mnc ('{expected}')")
            check_source_refs(cid.get("sources"), f"{oid}.carrier_id.sources")
            if cid["plmn"] in seen_plmn:
                errors.append(
                    f"{oid}.carrier_id: plmn {cid['plmn']} already used by "
                    f"'{seen_plmn[cid['plmn']]}'")
            else:
                seen_plmn[cid["plmn"]] = oid

        host = op.get("host_mno")
        if host and host not in operator_ids:
            errors.append(f"{oid}.host_mno: unknown operator id '{host}'")

        if op["operator_type"] == "MVNO":
            if parent is None:
                errors.append(
                    f"{oid}: MVNOs must be nested under their host, not at "
                    f"top level")
            elif host != parent["id"]:
                errors.append(
                    f"{oid}: nested under '{parent['id']}' but host_mno says "
                    f"'{host}'")

        for key in ("frequencies_4g", "frequencies_5g"):
            fs = op.get(key, {})
            if fs.get("inherits_from_host") and fs.get("bands"):
                errors.append(
                    f"{oid}.{key}: inherits_from_host is true but bands is "
                    f"not empty; keep the band list in one place only")
            if fs.get("inherits_from_host") and not host:
                errors.append(
                    f"{oid}.{key}: inherits_from_host is true but no "
                    f"host_mno is set")
            for band in fs.get("bands", []):
                check_source_refs(band.get("sources"),
                                  f"{oid}.{key}.{band['band']}.sources")
                for other in band.get("shared_with", []):
                    if other not in operator_ids:
                        errors.append(
                            f"{oid}.{key}.{band['band']}.shared_with: unknown "
                            f"operator id '{other}'")

        subs = op.get("subscribers_est")
        if subs:
            check_source_refs(subs.get("sources"), f"{oid}.subscribers_est")
            rng = subs.get("range")
            val = subs.get("value")
            if rng and val is not None and not rng[0] <= val <= rng[1]:
                errors.append(
                    f"{oid}.subscribers_est: value {val} outside range {rng}")
            if subs.get("confidence") in ("confirmed", "reported") \
                    and subs.get("basis") == "unknown":
                warnings.append(
                    f"{oid}.subscribers_est: confidence is "
                    f"'{subs['confidence']}' but basis is 'unknown'")

        net = op.get("network", {})
        for other in net.get("ran_sharing_with", []):
            if other not in operator_ids:
                errors.append(
                    f"{oid}.network.ran_sharing_with: unknown operator id "
                    f"'{other}'")

        for dispute in op.get("disputed", []):
            for claim in dispute["claims"]:
                check_source_refs(claim.get("sources"),
                                  f"{oid}.disputed[{dispute['field']}]")
            if dispute.get("resolution") is None:
                warnings.append(
                    f"{oid}: unresolved dispute on '{dispute['field']}'")

        if not op.get("last_verified"):
            warnings.append(f"{oid}: no last_verified date")

    for entry in data.get("out_of_scope_plmn", []):
        check_source_refs(entry.get("sources"), f"out_of_scope {entry['plmn']}")

    used = set()
    for op, _ in walk_operators(data):
        used.update(op.get("sources") or [])
        cid = op.get("carrier_id")
        if cid:
            used.update(cid.get("sources") or [])
        for key in ("frequencies_4g", "frequencies_5g"):
            for band in op.get(key, {}).get("bands", []):
                used.update(band.get("sources") or [])
        if op.get("subscribers_est"):
            used.update(op["subscribers_est"].get("sources") or [])
        for dispute in op.get("disputed", []):
            for claim in dispute["claims"]:
                used.update(claim.get("sources") or [])
    for entry in data.get("out_of_scope_plmn", []):
        used.update(entry.get("sources") or [])
    for orphan in sorted(source_ids - used):
        warnings.append(f"source '{orphan}' is registered but never cited")


def main():
    data_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DATA_PATH
    data = load(data_path)
    schema = load(SCHEMA_PATH)

    errors, warnings = [], []
    schema_pass(data, schema, errors)
    integrity_pass(data, errors, warnings)

    for warning in warnings:
        print(f"warn:  {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    mnos = len(data.get("operators", []))
    mvnos = sum(len(m.get("mvnos", [])) for m in data.get("operators", []))
    print(f"\n{data_path.name}: {mnos} network operators, {mvnos} MVNOs, "
          f"{len(data.get('out_of_scope_plmn', []))} out-of-scope PLMNs, "
          f"{len(data.get('sources', []))} sources")
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
