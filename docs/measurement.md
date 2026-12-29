# Measurement boundary and resumption tests

Read software-commons/measurement-index docs/governance.md at main during setup (main observed at 79f05df1eb3cf8440e07d179dd9fdad98fdba62d). No explicitly stable contract identified. Nothing mapped or imported. The 15 study reports offer examples for future extraction. All ten tests remain deferred. The linked examples identify gaps in the current projection. Original definitions, raw values and units must remain available even if compatibility fails.

| Test and affected field or operation | Source definition to retain | Required capability and acceptance test | Example and missing evidence |
|---|---|---|---|
| T1 outcome, compare | movement time = completion minus onset with event labels | Duration and clock alignment. Refuse cue-to-contact versus movement-to-contact. Replay same events and verify duration. | [reach-preparation](../sces/records/claim/reach-preparation--1.json) Force onset and movement onset do not supply a synchronized completion event. |
| T2 sequence, result | displacement = final coordinate minus initial coordinate | Vector units and frames. Reject path length as displacement even for a closed path. | [head-cursor](../sces/records/claim/head-cursor--1.json) No initial and final coordinate vectors or common frame. |
| T3 geometry, frame, applicable | key pitch or target width along named axis | Dimensional scale and calibration. Reject pixels to mm without calibration and flag width changes. | [typing-transition](../sces/records/claim/typing-transition--1.json) Reference coding supplies neither pitch nor calibration. Compare toe target bounds in [foot-geometry](../sces/records/claim/foot-geometry--1.json). |
| T4 device, support | peak force along reported axis over recorded interval | Instrument and sample window. Reject actuation threshold as peak measured force. | [reach-preparation](../sces/records/claim/reach-preparation--1.json) Timing lacks axis-specific peak and window. |
| T5 outcome, compare | reported speed and accuracy as separate outcomes | Joint comparability and approved trade-off rule. Preserve faster but less accurate alternatives without ranking. | [click-drag](../sces/records/claim/click-drag--1.json) No joint speed and accuracy decision rule. |
| T6 error, compare | errors divided by explicitly eligible attempts | Eligible count and proportion. Reject zero denominator and distinguish omitted trials from correct trials. | [alternation-method](../sces/records/claim/alternation-method--1.json) Incorrect keys and repeated targets differ. Eligible attempts and exclusions need verification. |
| T7 exposure, applicable | active interval excluding specified breaks | Exposure rate. Distinguish equal elapsed sessions with unequal breaks. | [alternation-method](../sces/records/claim/alternation-method--1.json) Three timed trials per hand and stated rests lack trial-level active timestamps. |
| T8 population, result | trial nested within participant and block | Repeated observations and estimator. Reject pooling trials as independent people. | [head-cursor](../sces/records/claim/head-cursor--1.json) Test count lacks participant-level trial and block assignments. |
| T9 practice, compare | training blocks and lag to retest | Retention and transfer windows. Reject immediate gain as delayed retention. | [tapping-transfer](../sces/records/claim/tapping-transfer--1.json) Priming does not supply a delayed retest schedule. |
| T10 exposure, outcome | recovery interval from cessation to reassessment | Recovery and fatigue comparability. Reject immediate speed as long-term fatigue evidence. | [fatigue-learning](../sces/records/claim/fatigue-learning--1.json) Later practice days lack exact recovery intervals. |

For each future test run the same initial local guard from the repository root with the documented environment.

```sh
python -B -m unittest test_motor.MotorTests.test_absent_and_unsupported_measurement
```

This checks today's refusal only. In a separate assignment verify independent qualification of the completed Measurement Index, pin immutable release, target identities and digest, recheck any provisional mappings, then implement T1–T10 against that edition. Include missing, incompatible, revoked and unqualified dependencies for each, retaining local inspection. Require domain review before accepting derived results.
