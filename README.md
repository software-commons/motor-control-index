# Motor Control Index

Offline development fixture 0.1.0 for movement preparation, mechanics, coordination, execution and learning. **No research findings or approved release.** Nine simulated records demonstrate three operations. Start with [the governance decision](docs/governance.md), [first search register](research/scope.md) and [measurement boundary](docs/measurement.md).

## Offline run

Use Python 3.12. Prepare separate checkouts of software-commons/commons-engine, software-commons/.github at the evidence baseline and software-commons/.github at the interpretation pin listed in the handoff. The commands assume sibling directories engine, policy and standard respectively. Install into an active clean environment from a local wheel directory containing the pinned requirements. Only the engine is needed for normal consumption.

```sh
python -m pip install --no-index --find-links ../wheels -r ../policy/tools/sces/requirements.txt setuptools==80.9.0 wheel==0.45.1
python -m pip install --no-index --no-deps --no-build-isolation ../engine
python motor.py build
python demo.py
python motor.py describe
python motor.py retrieve '{"effector":"fingers","task":"type","sequence":"ABA","device":"linear keys 2 mm travel"}'
python motor.py inspect '{"id":"alternate"}'
python motor.py compare '{"left":"alternate","right":"repeat"}'
python motor.py compare '{"left":"wide","right":"narrow"}'
python -B -m unittest -v
python -I -B ../policy/tools/sces/validate.py --repo . --repository software-commons/motor-control-index
python -I -B ../standard/tools/qualification/knowledge.py build fixtures/cases.json --fixture
```

The demo prints a synthetic evidence trace. Its overall search status is conflicting because one matching setup has a disputed device. The two complete alternatives remain inspectable. The coverage test checks registry/coverage/current.json against its frozen snapshot, the search register, deferred checks and operation cases. Preserve prior snapshots when updating the assessment.

Examples use PowerShell 7.3+ or POSIX quoting. For an actionable setup check, use this Python example from the project directory after building.

```python
import motor
proposal = motor.read("cases.json")[4]["inputs"]
print(motor.query("applicable", proposal)["value"].split())  # []
proposal["posture"] = "standing"
print(motor.query("applicable", proposal)["value"].split())  # ['posture']
del proposal["geometry"]
print(motor.query("applicable", proposal)["missing"])  # ['geometry']
```

## Operation review · MCI-01

All branches use design policy and simulated rows only. Record, field and relation evidence resolves inside build/knowledge.json to exact fixture locators. Inspect alternate for the sequence, support, device assumptions and limits. Its alternative link points to repeat. The two scripted results differ in correct transitions. Neither establishes speed, comfort, risk or a preferred fingering.

| Operation | Contract and oracle | Limits and open review |
|---|---|---|
| retrieve | Exact case-sensitive strings for effector, task, sequence and device. Returns matched, excluded and unresolved IDs. ABA matches alternate, partial and repeat with dispute unresolved. | Filter status covers the whole query. Inspect individual matches before use. Partial lacks geometry. No fuzzy search. |
| applicable | Record id and all setup strings in fixtures/profile.json. Split returned text on whitespace for differing names. Empty means exact declared conditions. | Omitted input returns missing names. Unknown facts yield null and an unknown list. A match cannot certify transportability. |
| compare | Two IDs as left and right. Check objective, outcome, geometry, frame, error and exposure for equality. Width change gives false, unknown geometry gives null. | Preserve both strategies and outcomes. Neither equality nor small travel authorizes ranking. Missing prerequisites block comparison conclusions. |

No composition, classifier, optimization, training, clinical advice, measurement inference or external resolution. The command line adds local inspection and missing-input diagnostics. Generic evaluation uses Commons Engine. Open the generated file with Engine.open and a separately recorded sha256 for direct use. No approval supplied. Approved discovery is intentionally unavailable.

## Data lifecycle

fixtures/movements.json is the sole synthetic record input. Its schema is schemas/domain/movements.schema.json. The profile declares edition, fields and operation projections. motor.py exports deterministic common-contract bytes with a digest of the parsed inputs. Reject modified packages against a trusted checkout. Never trust a modified checkout on its own. Fixtures use permanent local lowercase keys, explicit states and simulated results only. Preserve prior snapshots, increment affected editions and replace withdrawn values with explicit withdrawn states in successor editions. Rebuild, replay and review after changes to source, conditions, interpretation or dependencies.

For future research allocate permanent IDs in registry/entities by shard, hold leads in registry/candidates and freeze coverage in registry/coverage. Bind each material field to exact SCES revisions under sces/records and retain permitted bytes under sces/artifacts. Distinguish observation, inference and simulation, keep predictions separate and retain original definitions. Append corrections with predecessor links, invalidate affected outputs and publish advisories under the approved process. No third-party study material included. No repository redistribution license selected. Confirm rights before distributing any source, data or software. The shared policies and engine retain their own terms.
