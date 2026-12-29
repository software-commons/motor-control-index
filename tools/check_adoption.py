"""Read-only bootstrap check for SCIRS indexes using the baseline caller."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(root, policy, standard, engine):
    pins = json.loads((root / "governance.json").read_bytes())
    workflow = (root / ".github/workflows/domain.yml").read_text()
    for key, folder in (("policy", policy), ("standard", standard), ("engine", engine)):
        sha = subprocess.check_output(["git", "-C", folder, "rev-parse", "HEAD"], text=True).strip()
        require(sha == pins[key], f"wrong {key} checkout")
        require(f"path: {key}\n          ref: {sha}\n" in workflow, f"{key} workflow drift")
    manifest = json.loads((policy / "evidence/v1/policy.json").read_bytes())
    require(manifest["revision_tag"] == pins["tag"], "unexpected tag")
    require(manifest["sha256"] == pins["bundle"], "bundle drift")
    for path, digest in manifest["files"].items():
        require(hashlib.sha256((policy / path).read_bytes()).hexdigest() == digest, path)
    adoption = json.loads((root / "sces/adoption.json").read_bytes())
    require(adoption["repository"] == pins["repository"] and adoption["mode"] == "index",
            "repository or mode mismatch")
    require(adoption["policy_sha256"] == pins["bundle"], "wrong manifest")
    caller = (policy / "templates/sces-ci.yml").read_text()
    require((root / ".github/workflows/sces-ci.yml").read_text() ==
            caller.replace("POLICY_GIT_COMMIT", pins["policy"]), "caller differs from template")
    agents = (root / "AGENTS.md").read_text(encoding="utf8")
    for key in ("policy", "standard", "bundle"):
        require(pins[key] in agents, f"missing {key} in AGENTS")
    require("sces/** -text" in (root / ".gitattributes").read_text().splitlines(),
            "evidence bytes must be preserved")
    require(pins["policy"] in (standard / "docs/standards/INDEX_REPOSITORY_STANDARD.md").read_text(encoding="utf8"),
            "non-baseline policy needs a protected compatibility decision")
    require("ref: " + pins["engine"] in (standard / ".github/workflows/knowledge.yml").read_text(),
            "reader differs from interpretation workflow")
    require(not (root / "sces/publication.json").exists(), "publication requires separate controls")


if __name__ == "__main__":
    check(Path(__file__).resolve().parents[1], *(Path(p) for p in sys.argv[1:]))
