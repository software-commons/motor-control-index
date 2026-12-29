"""Conservative development projection after byte verification.

The pinned SCES validator remains authoritative for evidence eligibility.
Only the latest event for an exact target can authorize its use.
"""
from collections import defaultdict
from pathlib import Path

from commons_engine import parse


def identity(ref):
    return ref["kind"], ref["id"], ref["revision"]


def select(records):
    by_key = {}
    events = defaultdict(list)
    claims = defaultdict(list)
    dependencies = defaultdict(list)
    conflicts = {}
    for item in records:
        key = identity(item)
        if key in by_key:
            raise ValueError("duplicate identity")
        by_key[key] = item
        kind, name, rev = key
        if kind == "disposition":
            events[identity(item["target"])].append(item)
        elif kind == "claim":
            claims[name].append(key)
        elif kind == "dependency":
            dependencies[identity(item["claim"])].append(item)
        elif kind == "conflict":
            if name not in conflicts or conflicts[name]["revision"] < rev:
                conflicts[name] = item

    blocked = {identity(c["claim"]) for c in conflicts.values() if c["status"] != "resolved"}
    latest = {}
    for target, history in events.items():
        if target not in by_key:
            raise ValueError("unbound disposition")
        prior = None
        for n, item in enumerate(sorted(history, key=lambda r: r["revision"]), 1):
            if item["revision"] != n or (prior is None and "replaces" in item):
                raise ValueError("broken disposition chain")
            if prior and (item["id"] != prior["id"] or "replaces" not in item
                          or identity(item["replaces"]) != identity(prior)
                          or item["recorded"] < prior["recorded"]
                          or prior["evidence"] == "superseded"
                          or prior["verification"] == "invalidated" and item["evidence"] != "superseded"):
                raise ValueError("invalid disposition replacement")
            if item["evidence"] == "superseded":
                successor = identity(item["successor"])
                if successor not in by_key or successor[0] != target[0] or (
                        successor[1] == target[1] and successor[2] <= target[2]):
                    raise ValueError("invalid supersession")
            prior = item
        latest[target] = prior

    def allowed(key):
        event = latest.get(key)
        if event is None:
            return key[0] == "source"
        return (event["evidence"] == "supported"
                and event["verification"] == "independently-reviewed" and key not in blocked)

    for name, keys in sorted(claims.items()):
        # Never fall back to an older positive when the successor is pending.
        target = max(keys)
        if not allowed(target):
            continue
        if any(latest.get(k, {}).get("evidence") != "superseded" for k in keys if k != target):
            raise ValueError("ambiguous correction history")
        edges = dependencies[target]
        if len(edges) != 1 or edges[0]["relation"] != "support":
            raise ValueError("requires an updated mapping for multiple or indirect sources")
        edge = edges[0]
        source = identity(edge["basis"])
        if source[0] != "source" or source not in by_key:
            raise ValueError("unbound study source")
        if allowed(source):
            yield by_key[target], edge, by_key[source]


def selected_records(root: Path, manifest):
    def rows():
        for path in manifest:
            if path.startswith("sces/records/"):
                row = parse((root / path).read_bytes())
                kind, name, revision = identity(row)
                if path != f"sces/records/{kind}/{name}--{revision}.json":
                    raise ValueError("record path mismatch")
                yield row
    return select(rows())
