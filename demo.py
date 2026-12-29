"""Offline end-to-end consumer of the synthetic checkpoint."""
import json

from motor import query


def demonstrate():
    contract = query("describe", {})
    search = query("retrieve", dict(effector="fingers", task="type", sequence="ABA",
                                    device="linear keys 2 mm travel"))
    examples = {}
    proposal = dict(id="alternate")
    for key in search["value"]["matched"]:
        inspected = query("inspect", {"id": key})
        facts = inspected["record"]["facts"]
        if key == proposal["id"]:
            for field in contract["operations"]["applicable"]["inputs"]:
                if field != "id":
                    proposal[field] = facts[field]["value"]
        examples[key] = dict(strategy=facts["strategy"]["value"],
                             result=facts["result"]["value"],
                             limitation=facts["limitation"]["value"],
                             evidence=inspected["evidence"])
    original = query("applicable", proposal)
    changed = query("applicable", dict(proposal, posture="standing"))
    del proposal["geometry"]
    missing = query("applicable", proposal)
    pair = query("compare", dict(left="alternate", right="repeat"))
    return dict(dataset=contract["dataset"], sha256=contract["sha256"],
                status=search["status"], unresolved=search["value"]["unresolved"],
                matches=examples, original_differences=original["value"].split(),
                changed_differences=changed["value"].split(), missing=missing["missing"],
                comparison=pair["value"], comparison_status=pair["status"],
                limitation=pair["explanation"])


if __name__ == "__main__":
    print(json.dumps(demonstrate(), indent=2))
