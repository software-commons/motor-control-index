"""Run from the repository with -I -B and the trusted, pinned policy checkout."""
import json
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


METHOD = "alternation-method"
METHOD_FIELDS = {"definitions", "instruction", "formula", "reported_unit", "unit_caveat",
                 "method_locator", "method_citation", "method_recheck"}


def validate(directory, root):
    pins = json.loads((root / "governance.json").read_bytes())
    head = subprocess.check_output(["git", "-C", directory, "rev-parse", "HEAD"], text=True).strip()
    if head != pins["policy"]:
        raise ValueError("unexpected verifier revision")
    verifier = directory / "tools/sces/validate.py"
    if sha256(verifier.read_bytes()).hexdigest() != "d9cc54c045722a9449f9dcdecfa0c1a73f15e7cf14a27e8b79b56cce6157822f":
        raise ValueError("unexpected verifier bytes")
    sys.path.insert(0, str(verifier.parent))
    from validate import Registry, key, policy_bundle
    now = datetime.now(timezone.utc)
    registry = Registry(root, policy_bundle(), now, repository=pins["repository"])
    if (root / "sces/publication.json").exists():
        raise ValueError("development only")
    selected = set()
    for claim in registry.entries["claim"]:
        identity = key(claim)
        if registry.dispositions.get(identity, {}).get("evidence") == "supported":
            registry.check_eligibility(identity, now)
            selected.add((claim["id"], str(claim["revision"])))
    document = json.loads((root / "build/studies/knowledge.json").read_bytes())
    projected = []
    for row in document["records"]:
        name = row["id"]
        evidence = document["evidence"][name]
        if (row["evidence"] != [name] or evidence["locator"] != "sces:claim/" + name
                or evidence["status"] != "provisional"):
            raise ValueError("unexpected claim binding")
        projected.append((name, evidence["revision"]))
        for field, fact in row["facts"].items():
            expected = [name, "mapping"]
            if field == "unresolved_proposal":
                expected = ["mapping"]
                if fact["value"] is not None:
                    raise ValueError("invalid unresolved sentinel")
            if name == "finger-repetition" and field in METHOD_FIELDS:
                expected = [METHOD, "mapping"]
                if not fact["value"]:
                    raise ValueError("missing method")
            if fact["evidence"] != expected:
                raise ValueError("wrong field binding")
        if name == "finger-repetition":
            method = document["evidence"][METHOD]
            if method["status"] != "provisional" or method["locator"] != "sces:claim/" + METHOD:
                raise ValueError("unexpected method binding")
            if not METHOD_FIELDS <= row["facts"].keys():
                raise ValueError("incomplete methods")
            projected.append((METHOD, method["revision"]))
    if not selected or sorted(selected) != sorted(projected):
        raise ValueError("projected and eligible claim revisions differ")
    print(f"{len(selected)} eligible claims. No publication decision.")


if __name__ == "__main__":
    validate(Path(sys.argv[1]).resolve(), Path(__file__).resolve().parents[1])
