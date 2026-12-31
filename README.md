# Motor Control Index

**Research draft 0.3.0** contains 15 independently reviewed reports of human movement studies. Each result describes what one paper reported in a specific task. No release approval, general ranking, clinical guidance or measurement certification is implied. The separate 0.1.0 fixture contains nine fictional examples.

See [governance](docs/governance.md), [methods and source retrieval](research/method.md), [coverage and limits](research/coverage-review.md), [operation review](research/replay-03.md) and [the Measurement Index checkpoint](docs/measurement.md). See the [handoff](HANDOFF.md), [mapping policy](docs/mapping.md) and [source decisions](research/decisions-03.md).

## Offline run

Use Python 3.12. Prepare separate checkouts of software-commons/commons-engine, software-commons/.github at the evidence baseline and software-commons/.github at the interpretation pin in [governance.json](governance.json). The commands assume sibling directories engine, policy and standard respectively. Install into an active clean environment from a local wheel directory containing the pinned requirements. Only the engine is needed for normal consumption.

```sh
python -m pip install --no-index --find-links ../wheels -r ../policy/tools/sces/requirements.txt setuptools==80.9.0 wheel==0.45.1
python -m pip install --no-index --no-deps --no-build-isolation ../engine
python -I -B tools/check_adoption.py ../policy ../standard ../engine
python -B studies.py build
python studies.py describe
python studies.py retrieve '{"effector":"fingers","task":"word-copying","sequence":"successive-keys","device":"online-keyboard"}'
python studies.py inspect '{"id":"typing-transition"}'
python studies.py applicable '{"id":"typing-transition","condition":"classification","proposed":"French-AZERTY-reference"}'
python studies.py inspect '{"id":"finger-repetition"}'
python studies.py applicable '{"id":"typing-transition","condition":"geometry","proposed":"French-AZERTY-reference"}'
python studies.py applicable '{"id":"typing-transition","condition":"geometry","proposed":"19 mm pitch"}'
python studies.py applicable '{"id":"typing-transition","condition":"geometry"}'
python studies.py compare '{"left":"typing-transition","right":"finger-repetition"}'
python -I -B tools/validate_studies.py ../policy
python -I -B ../standard/tools/qualification/knowledge.py build/studies research/cases.json --fixture
```

### Interpreting the study response

The retrieval returns typing-transition. Its claim maps through basis-typing-transition to [Pinet et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9356123/). The paper reports shorter intervals between successive keys for the bimanual class. The participants used physical keyboards in an online study. French AZERTY is the coding reference, not a measurement of their key spacing or which fingers they actually used. Only classification matches this reference. Both geometry requests return unresolved with geometry in unknown. Omitting the proposal returns missing. Neither hypothetical ABA fingering has been tested by this contrast.

The engine accepts four exact filter labels or * to skip an individual restriction. Use all four wildcards to list records and inspect by ID for limitations and rights. The application check compares one condition per request. Unknown data propagate as null. A single matching label never establishes overall applicability. Compare returns field-level equalities and preserves both results. All current pairs lack at least one prerequisite. Do not combine endpoints or infer a ranking. Unsupported actions are refused.

The generated common document in build/studies/knowledge.json carries schema motor/study, rules and evidence links. Data and rules are independently identified by the engine. Only consume trusted bytes with the recorded SHA-256. The lock registry/study-inputs.json binds every evidence file. The pinned SCES job and eligibility check are required in addition to that integrity check. The selector checks replacement history before projecting supported claims. The 15 reports include a separate methods claim for finger-repetition. Read [the field and input rules](docs/mapping.md) before interpreting any match. No active publication exists.

### Separate synthetic workflow and regression suite

```sh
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

## Fictional operation examples

Run `motor.py build` without arguments. For queries, pass at most one JSON object. Use an empty object for `describe` and only a known, nonblank string `id` for `inspect`. For the three operations below, omitted, null or blank inputs return `unresolved` with the missing names. Extra fields such as `measurement` and non-string values other than null cause an input error even when another field is missing.

All branches use design policy and simulated rows only. Record, field and relation evidence resolves inside build/knowledge.json to exact fixture locators. Inspect alternate for the sequence, support, device assumptions and limits. Its alternative link points to repeat. The two scripted results differ in correct transitions. Neither establishes speed, comfort, risk or a preferred fingering.

| Operation | Contract and oracle | Limits and open review |
|---|---|---|
| retrieve | Exact case-sensitive strings for effector, task, sequence and device. Returns matched, excluded and unresolved IDs. ABA matches alternate, partial and repeat with dispute unresolved. | Filter status covers the whole query. Inspect individual matches before use. Partial lacks geometry. No fuzzy search. |
| applicable | Record id and all setup strings in fixtures/profile.json. Split returned text on whitespace for differing names. Empty means exact declared conditions. | Omitted input returns missing names. Unknown facts yield null and an unknown list. A match cannot certify transportability. |
| compare | Two IDs as left and right. Check objective, outcome, geometry, frame, error and exposure for equality. Width change gives false, unknown geometry gives null. | Preserve both strategies and outcomes. Neither equality nor small travel authorizes ranking. Missing prerequisites block comparison conclusions. |

No composition, classifier, optimization, training, clinical advice, measurement inference or external resolution. The command line adds local inspection and missing-input diagnostics. Generic evaluation uses Commons Engine. Open the generated file with Engine.open and a separately recorded sha256 for direct use. No approval supplied. Approved discovery is intentionally unavailable.

## Data lifecycle

fixtures/movements.json is the sole synthetic record input. Its schema is schemas/domain/movements.schema.json. The profile declares edition, fields and operation projections. motor.py exports deterministic common-contract bytes with a digest of the parsed inputs. Reject modified packages against a trusted checkout. Never trust a modified checkout on its own. Fixtures use permanent local lowercase keys, explicit states and simulated results only. Preserve prior snapshots, increment affected editions and replace withdrawn values with explicit withdrawn states in successor editions. Rebuild, replay and review after changes to source, conditions, interpretation or dependencies.

The first contrast per study has the permanent ID experiment-PMID in registry/entities, sharded by the last two digits. Preserve these IDs and allocate distinct suffixes for additional contrasts. Each references a specific claim revision. The frozen screening ledger is research/candidates.json. Keep disposition snapshots under registry/coverage, scientific records under sces/records and permitted captures under sces/artifacts. Never promote a fixture to an observation. Respect the reuse terms in each source and the separate shared policy and engine licenses.

The rights value in study inspection covers the primary record. See [separate CC BY-NC 4.0 terms for the methods source](sces/records/source/pmc-10578277--1.json).

## License and attribution

For authorized original contributions, [Apache-2.0](LICENSE) covers code and tests. [CC BY 4.0](LICENSE-DATA) covers data and documentation. Credit Software Commons Motor Control Index contributors and retain individual credits. See [NOTICE](NOTICE) for attribution, exclusions and upstream terms. Existing grants and specific notices remain in effect.
