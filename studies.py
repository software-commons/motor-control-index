"""Offline inspection of the explicitly unqualified study projection."""
import json
import sys
from pathlib import Path

from commons_engine import Engine, VERSION, digest, encode, parse

from selection import selected_records

ROOT = Path(__file__).resolve().parent
STUDIES = ROOT / "build/studies/knowledge.json"
EDITION = "0.3.0"
FILTERS = ("task", "device", "effector", "sequence")
SETUP = ("population", "posture", "device", "expertise", "exposure", "geometry",
         "frame", "error", "effector", "sequence", "task", "outcome", "objective")
PHYSICAL = ("pitch", "travel", "layout", "digit_sequence", "grip", "practice")
SETUP += ("classification", *PHYSICAL)
METHOD = "alternation-method"
METHOD_FIELDS = ("definitions", "instruction", "formula", "reported_unit", "unit_caveat",
                 "method_locator", "method_citation", "method_recheck")
COMPARE = ["objective", "outcome", "geometry", "frame", "error", "exposure", "result",
           "classification", *PHYSICAL, "posture"]


def operations():
    base = {"evidence": ["policy", "mapping"]}
    tests = [{"if": [{"eq": [{"input": k}, {"const": "*"}]}, {"const": True},
                     {"eq": [{"input": k}, {"field": k}]}]} for k in FILTERS]
    # No default match for a field outside the declared setup vocabulary.
    expression = {"const": "unsupported"}
    for key in reversed(SETUP):
        same = {"eq": [{"field": key}, {"input": "proposed"}]}
        other = {"field": "unresolved_proposal"}
        if key == "posture":
            positions = {"const": ["seated", "standing"]}
            contrast = {"all": [{"contains": [positions, x]}
                                for x in ({"field": key}, {"input": "proposed"})]}
            other = {"if": [contrast, {"const": "different"}, other]}
        expression = {"if": [{"eq": [{"input": "condition"}, {"const": key}]},
                             {"if": [same, {"const": "same"}, other]},
                             expression]}
    # Evaluate complete task and device labels first. Skip missing attributes
    # on already excluded rows without suppressing conflicts among candidates.
    active = {"eq": [{"field": "basis"}, {"const": "reported"}]}
    relevant = {"if": [{"all": [active, *tests[:2]]}, {"all": tests[2:]}, {"const": False}]}
    return {
        "retrieve": dict(base, kind="filter", inputs=dict.fromkeys(FILTERS, "string"),
                         expression=relevant,
                         explanation="Exact study labels. * skips that constraint. Inspect limits."),
        "applicable": dict(base, kind="rule", inputs={"condition": "string", "proposed": "string"},
                           output="string", expression=expression,
                           explanation="Exact descriptor only. Only seated versus standing establishes difference. See docs/mapping.md."),
        "compare": dict(base, kind="compare", fields=COMPARE,
                        explanation="Literal prerequisites only. Missing or differing conditions block "
                        "comparison. No ranking, pooled measure or verified cost."),
    }


def inputs(root):
    manifest = parse((root / "registry/study-inputs.json").read_bytes())
    paths = {p.relative_to(root).as_posix() for p in (root / "sces").rglob("*") if p.is_file()}
    if paths != set(manifest) or "sces/publication.json" in paths:
        raise ValueError("changed evidence set")
    for name, expected in manifest.items():
        raw = (root / name).read_bytes()
        if digest(raw) != expected:
            raise ValueError(f"changed evidence: {name}")
    return manifest


def build(root=ROOT):
    if VERSION != "1.1.1":
        raise ValueError("wrong reader")
    manifest = inputs(root)
    ops = operations()
    ledger = {"policy": dict(revision=EDITION, status="policy", locator="studies.py#operations")}
    ledger["mapping"] = dict(revision=EDITION, status="policy", locator="docs/mapping.md")
    records = []
    fields = dict.fromkeys((*SETUP, *METHOD_FIELDS, "unresolved_proposal", "protocol",
                            "area", "result", "basis", "limitation", "citation",
                            "locator", "title", "conditions", "rights", "recheck"), "string")
    selected = {}
    for claim, binding, source in selected_records(root, manifest):
        name = claim["id"]
        if claim["category"] != "reported" or claim["revision"] != 1 or name in ledger:
            raise ValueError("requires reviewed mapping")
        selected[name] = claim, binding, source
        ledger[name] = dict(status="provisional", revision=str(claim["revision"]),
                            locator="sces:claim/" + name)
    method = selected.pop(METHOD, None)
    if method and "finger-repetition" not in selected:
        raise ValueError("orphan method")
    for name, (claim, binding, source) in selected.items():
        scope = claim["scope"]
        values = {k: v for k, v in scope.items() if k in fields and "not-specified" not in v
                  and "unspecified" not in v}
        values.update(result=claim["statement"], basis="reported", limitation=" ".join(claim["limitations"]),
                      conditions=" ".join(claim["conditions"]), citation=binding["citation"]["locator"],
                      locator=source["locator"], title=source["title"], rights=source["reuse"],
                      recheck=claim["revalidation"]["due"])
        if name == "mouse-correction":
            values.pop("effector", None)
            values["limitation"] += " Hand is a device classification only. Limb use was not specified."
        # Use only labels recoverable from the mapped claim or its cited methods.
        values["protocol"] = scope["exposure"]
        values.pop("exposure", None)
        if name == "typing-transition":
            values.update(sequence="successive-keys", classification="French-AZERTY-reference",
                          objective="copy-word", expertise="proficiency-groups")
        elif name == "foot-geometry":
            values.update(geometry=scope["exposure"], frame="floor-in-front")
            values.pop("protocol")
        elif name == "reach-preparation":
            values.update(geometry="shoulder-height-45-degrees-right", frame="body-midline")
        elif name == "click-drag":
            values.update(sequence="point-click-versus-point-drag")
        elif name == "finger-repetition":
            values.update(sequence="two-finger-alternation", exposure=scope["exposure"])
            if method:
                definition, citation, paper = method
                if definition["subject"] != claim["subject"] or definition["scope"]["study"] != scope["study"]:
                    raise ValueError("wrong method subject")
                values.update(definitions=definition["statement"], instruction=definition["conditions"][0],
                              formula="accumulative repetition/frequency", reported_unit="keys/s",
                              unit_caveat=definition["limitations"][0], method_locator=paper["locator"],
                              method_citation=citation["citation"]["locator"],
                              method_recheck=definition["revalidation"]["due"])
        elif name == "tapping-transfer":
            values.update(sequence="tap-then-walk")
        facts = {}
        for key in fields:
            evidence = [name, "mapping"]
            if key == "unresolved_proposal":
                evidence = ["mapping"]
            elif key in METHOD_FIELDS and name == "finger-repetition" and method:
                evidence = [METHOD, "mapping"]
            facts[key] = dict(value=values.get(key), evidence=evidence)
        records.append(dict(id=name, label=source["title"], aliases=[scope["study"]],
                            links=[], facts=facts, evidence=[name]))
    if not records:
        raise ValueError("no reviewed reports")
    doc = dict(contract="software-commons/1.0", dataset="motor-control-index-research",
               edition=EDITION, source=digest(encode(manifest)), requires=["compare", "filter", "rule"],
               coverage=dict(scope="Selected study reports. Research draft only.",
                             limitations=["Literal labels only. Null means unavailable in projection.",
                                          "No measurement qualification. Recheck dates before use."],
                             exclusions={"rank": "No validated joint cost or comparability decision."}),
               schema=dict(id="motor/study", edition=EDITION, fields=fields),
               rules=dict(edition=EDITION, operations=ops), evidence=ledger, records=records)
    Engine(doc)
    return doc


def query(name, args):
    return inspection(build())(name, args)


def inspection(doc):
    """Open once against a verified build for batch inspection."""
    engine = Engine.open(STUDIES, sha256=digest(encode(doc)))
    return lambda name, args: inspect_request(doc, engine, name, args)


def inspect_request(doc, engine, name, args):
    if name == "describe" and not args:
        return engine.describe()
    if name == "inspect" and set(args) == {"id"}:
        for row in doc["records"]:
            if row["id"] == args["id"]:
                return dict(status="unqualified", evidence=doc["evidence"][row["id"]],
                            sources={k: v["evidence"] for k, v in row["facts"].items()},
                            ledger=doc["evidence"],
                            **{k: v["value"] for k, v in row["facts"].items()})
        raise ValueError("unknown study")
    if name == "applicable":
        if args.get("id") not in [r["id"] for r in doc["records"]]:
            raise ValueError("unknown study")
        if not isinstance(args.get("condition"), str) or not args["condition"].strip():
            raise ValueError("invalid condition")
        if set(args) - {"id", "condition", "proposed"}:
            raise ValueError("invalid condition or extra input")
        item = args.get("proposed")
        if "proposed" not in args or isinstance(item, str) and item.strip().lower() in ("", "unknown"):
            if args["condition"] not in SETUP:
                raise ValueError("invalid condition")
            return dict(status="unresolved", missing=[args["condition"]], value=None)
    if name not in doc["rules"]["operations"]:
        raise ValueError("unsupported operation, no ranking or certification")
    return engine.run(name, **args)


if __name__ == "__main__":
    try:
        command = sys.argv[1] if len(sys.argv) > 1 else "describe"
        if command == "build":
            data = encode(build())
            STUDIES.parent.mkdir(exist_ok=True, parents=True)
            STUDIES.write_bytes(data)
            print(digest(data))
        else:
            args = parse(sys.argv[2].encode()) if len(sys.argv) > 2 else {}
            if not isinstance(args, dict):
                raise ValueError("expected JSON object")
            print(json.dumps(query(command, args), indent=2))
    except (ValueError, KeyError, OSError) as exc:
        sys.exit(f"Request refused: {exc}")
