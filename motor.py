"""Build and inspect the offline Motor Control teaching fixture."""
import json
import re
import sys
from pathlib import Path

from commons_engine import DataError, Engine, VERSION, digest, encode, parse

ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT / "build" / "knowledge.json"


def read(name):
    return parse((ROOT / "fixtures" / name).read_bytes())


def operation(kind, explanation, **options):
    return dict(kind=kind, explanation=explanation, evidence=["design"], **options)


def project(rows, profile):
    fields = profile["fields"]
    edition = profile["edition"]
    ledger = {"design": dict(status="policy", revision=edition, locator="fixtures/profile.json")}
    records = []
    for key, row in sorted(rows.items()):
        if key in ledger or not re.fullmatch("[a-z][a-z0-9-]*", key):
            raise ValueError(f"invalid or reserved fixture id: {key}")
        if set(row) - {"alternative"} != set(fields) or row["basis"] != "simulated":
            raise ValueError(f"{key}: expected complete synthetic record")
        locator = f"fixtures/movements.json#/{key}"
        ledger[key] = dict(status="policy", revision=edition, locator=locator)
        facts = {}
        for field in fields:
            value = row[field]
            ref = key
            if isinstance(value, dict) and set(value) == {"state"} and value["state"] in (
                "unknown", "inapplicable", "conflicting", "insufficient", "withdrawn"
            ):
                ref = f"{key}-{field}"
                if ref in rows:
                    raise ValueError(f"ambiguous evidence id: {ref}")
                ledger[ref] = dict(status=value["state"], revision=edition, locator=f"{locator}/{field}")
                value = None
            elif not isinstance(value, str) or not value.strip():
                raise ValueError(f"{key}: invalid {field}")
            facts[field] = dict(value=value, evidence=[ref])
        links = []
        if "alternative" in row:
            target = row["alternative"]
            if target not in rows or target == key:
                raise ValueError("invalid alternative")
            links.append(dict(relation="alternative", id=target, evidence=[key]))
        records.append(dict(id=key, label=key, aliases=[], facts=facts, links=links, evidence=[key]))

    def inputs(name):
        return dict.fromkeys(profile[name], "string")

    def equal(field):
        return {"eq": [{"field": field}, {"input": field}]}

    operations = {
        "retrieve": operation(
            "filter", "Exact effector, task, sequence and device. Inspect each match for limits.",
            inputs=inputs("retrieve"), expression={"if": [
                {"all": [equal(k) for k in inputs("retrieve") if k != "device"]},
                equal("device"), {"const": False}]}),
        "applicable": operation(
            "rule", "List differing setup fields. Empty means exact match. Null means unresolved.",
            inputs=inputs("applicable"), output="string",
            expression={"concat": [
                {"if": [equal(k), {"const": ""}, {"const": k + " "}]}
                for k in inputs("applicable")]}),
        "compare": operation(
            "compare", "Check objective, outcome, geometry, frame, error and exposure. "
            "Strategy and result show trade-offs. No ranking from travel or cross-study conversion.",
            fields=profile["compare"]),
    }
    doc = dict(contract="software-commons/1.0", dataset="motor-control-index-fixture",
               edition=edition, source=digest(encode([profile, rows])),
               requires=["compare", "filter", "rule"],
               coverage=dict(scope="Synthetic exact-match exercises only",
                             limitations=["No observations, review or measurement qualification"],
                             exclusions={"ranking": "Travel alone cannot establish speed or comfort",
                                         "fatigue": "No longitudinal data"}),
               schema=dict(id="motor/setup", edition=edition, fields=dict.fromkeys(fields, "string")),
               rules=dict(edition=edition, operations=operations), evidence=ledger, records=records)
    Engine(doc)
    return doc


def build():
    if VERSION != "1.1.1":
        raise ValueError("Install the pinned Commons Engine 1.1.1")
    return project(read("movements.json"), read("profile.json"))


def query(name, args):
    doc = build()
    engine = Engine.open(PACKAGE, sha256=digest(encode(doc)))
    if name == "describe":
        return engine.describe()
    if name == "inspect":
        if set(args) != {"id"}:
            raise ValueError("inspect requires only id")
        row = next(r for r in doc["records"] if r["id"] == args["id"])
        refs = {ref for f in row["facts"].values() for ref in f["evidence"]}
        return dict(record=row, evidence={k: doc["evidence"][k] for k in sorted(refs)})
    operations = engine.describe()["operations"]
    if name not in operations:
        raise ValueError("Unsupported operation. No ranking, conversion or measurement certification.")
    contract = operations[name]["inputs"]
    missing = sorted(k for k in contract if args.get(k) is None or
                     isinstance(args[k], str) and not args[k].strip())
    if missing:
        return dict(status="unresolved", missing=missing, value=None)
    return engine.run(name, **args)


if __name__ == "__main__":
    try:
        command = sys.argv[1] if len(sys.argv) > 1 else "describe"
        if command == "build":
            data = encode(build())
            PACKAGE.parent.mkdir(exist_ok=True)
            PACKAGE.write_bytes(data)
            print(digest(data))
        else:
            args = parse(sys.argv[2].encode()) if len(sys.argv) > 2 else {}
            if not isinstance(args, dict):
                raise ValueError("expected a JSON object")
            print(json.dumps(query(command, args), indent=2))
    except (DataError, ValueError, KeyError, StopIteration, OSError) as error:
        sys.exit(f"Request refused: {error or 'unknown record'}")
