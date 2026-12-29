# MCI-02 development review

[Plan and prior observations](follow-up-plan.md) frozen in 37c07e1. Replay 0.2.0 from 6b379b62ca7386b8bee44c511ecd5a70ad56b747. Seven study tests and all twelve [old cases](history/cases.json) passed with the original digest. Those oracles establish historical behavior only. The first twelve [successor cases](cases.json) replay the same inputs with reviewed expectations. Four retrieval outcomes are unchanged. Geometry probes and travel become unresolved, posture remains unknown, and four comparisons use expanded field-level expectations.

| Probe | 0.2.0 | 0.3.0 |
|---|---|---|
| Reference proposed as geometry | same | unresolved, geometry unavailable |
| 19 mm pitch as geometry | different | unresolved, geometry unavailable |
| Self geometry equality | true | null |
| Reference as classification | unsupported | same |
| Each of unknown, empty and space on the original 195 cells, raw | 116 different, 79 null | 195 null |
| Ordered pairs, including self | 225 unresolved | 225 unresolved |

For each token the successor also tests the full 300 cells separately through raw Engine and wrapper. Input probes do not increase the observation count. Known seated and standing contrasts differ, while arbitrary text cannot establish a difference. Synthetic wide and narrow targets differ. The two synthetic ABA strategies share letters and differ in fingering. None establishes an empirical cost.

## Separate verification

Codex execution 01a2c353-d555-74e1-9e20-1ae03854244f reviewed selection.py at SHA-256 b74ae51731a8a327167efafbaaeed0c7d94720b00740ea62b6451b0d8ebdf840 before the evidence lock changed. Four unit tests and 24 blocking-state probes covered both target types and orderings. Rejected invalid revival and confirmed no fallback after correction invalidation.

The same technical execution independently rebuilt the successor twice, checked all 15 attributions, eight methods bindings, 24 shared cases and 2,400 raw and wrapper requests across 20 fields. It rejected a substituted method binding. Invalidation suppressed all eight fields and blocked eligibility. Tested study SHA-256 46ee6296bd042734057595d71357f64f70bdcae3720be38de6fc8b82cae10cff, rule SHA-256 08fbd91e5b2cb71d49d1b95ff7fb492ca49ffc58023d5d650233732c26568315. Recheck on any evidence, reader, mapping or policy change. No publication review.

The [contextual reviewer](source-review03.md) saw the method rationale early. A separate [fresh review](../sces/records/verification/review-alternation-method--1.json) verified the same primary bytes independently. See [source decisions](decisions-03.md).
