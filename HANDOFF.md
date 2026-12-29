# Historical pre-adoption record

This entry describes the original local archive only. Its SHA256SUMS and blocker list are historical. See [current governance](docs/governance.md) for updated controls.

# Development checkpoint · MCI-01

Local work based on software-commons/motor-control-index main ce4f2351dcf3c32b28e06a40af2242b5d8f26324 (README only). SHA256SUMS lists the exact draft files including the generated package, excluding itself and Git metadata. Use the SHA-256 of that manifest as snapshot identity. Rebuild before checking it from a source checkout. No active SCES selection, approved research, publication or release.

## Decisions and blockers

- Proposed original SCES baseline ab26f278422772f2d9e5d4dd016407d14372a710. Local sces-v1.0 resolves there and matches remote tag object 64d1827dc4c6ac5205e914b72e6eb8f02b283fbc. Bundle 14da3f31f697ab828d4a4560f060dbe511861020db54bea7bc531e20ea0855ce verified by --policy-only. Validator SHA-256 d9cc54c045722a9449f9dcdecfa0c1a73f15e7cf14a27e8b79b56cce6157822f.
- GitHub returned no protection for motor-control-index main. The active organization repository tag rule covers sces-v1.0.1 only (71bd4a3e651253ede1e4506e4db6781043ff4837, bundle 94833c2d5ffff7f2d9b3ba99dd74f2573e115f54491b04530429e21a433b200d). No applicable Motor Control compatibility decision found. Do not inherit another domain's exception. Proposed manifest and caller are scaffolding only.
- Interpretation profile from protected software-commons/.github main 2db0a594e7dbc50c62659c9e306e9c2e3c48a0da. Fixture validator SHA-256 40b336eb833a6e783f1fed557d040ab6cacf8037d17180f9b534c1f380a7b8da. First reader Commons Engine 1.1.1 a86b40ced8a6c064b47033a14bcfcbd16f16a35f matches that workflow. No predecessor. Replay with original pins before considering a successor.
- Governance owners must establish an authorized protected baseline or approve a compatible successor and require PRs, authenticated checks, restricted bypass and protected changes to evidence controls. Verify CI and authorized review before research. No remote settings changed. No license granted by this draft.
- After adoption follow research/scope.md. Zero of six searches completed. No independent source review, adjudication or real claim trace. No evidence gap inferred. Three of three operations implemented synthetically, zero scientifically reviewed. No cases graded independently. Review each operation against the README contracts and fixtures/cases.json, reopen sources independently and record receipts. Withhold the publication caller and all release steps pending active evidence and separate authorization.
- Ten of ten measurement tests deferred in docs/measurement.md. Stop at this boundary. No polling or scheduled continuation.

## Local verification

Run python demo.py after building to trace the synthetic ABA comparison. The coverage snapshot under registry/coverage/snapshots records the blocked search and test dispositions. Use README commands with Python 3.12.16 and the exact pins above. Ten domain tests and 12 shared operation cases passed (four per operation). The first filter read unrelated disputed devices. Restricting device comparison to matching tasks, sequences and effectors fixed the gaze case without suppressing the ABA conflict. Changed evidence is rejected against rebuilt input. SCES registry valid with no active publication. Package SHA-256 25e2b78847cf8ff28fdc5ca0c5400e8c1a4c9d5b9d764154a05b756bf9d5a549. Canonical cases digest 6924e0e1dd04caeac224bd71a253c434609a3e793aa0dc5882bc2ad856bf1427.

From standard run python -B -m unittest discover -s tests/sces and repeat for tests/qualification and tests/knowledge. Qualification 10 and knowledge 5 passed, plus the four cases in knowledge/v1/example via fixture mode. SCES had 45 passes, one Windows symlink privilege skip and 17 Git setup errors after environment restoration lost an empty GIT_CONFIG_VALUE_0. All 17 passed in a fresh Python process from tests/sces using python -B -m unittest with the failing dotted test names. Aggregate 62 passes and one skip, no clean single-process run. Repeat in protected CI.
