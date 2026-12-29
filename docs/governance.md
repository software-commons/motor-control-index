# First adoption decision

Effective on protected integration only. Motor Control adopts the original published SCIRS evidence baseline. No migration, multipart capability, previous release, selection or inherited compatibility decision exists here.

The [original adoption procedure](https://github.com/software-commons/.github/blob/ab26f278422772f2d9e5d4dd016407d14372a710/docs/standards/SCES_ADOPTION.md) identifies sces-v1.0 as published. Its [tag push passed qualification](https://github.com/software-commons/.github/actions/runs/45108031099). The annotated tag object 64d1827dc4c6ac5205e914b72e6eb8f02b283fbc resolves to the exact SCIRS baseline in governance.json. Shared ruleset 30757536 protects that existing tag against update and deletion without bypass. The observed object was identical before and after enabling protection. Existing v1.0.1 protections remain separate. The policy validator checks the bundle and the domain job compares each file digest. This path also serves Perception and Cognition and Affect, each subject to its own adoption checks.

The first SCIRS 2.0 reader is Commons Engine 1.1.1, the exact interpreter pinned by the shared interpretation workflow. Use the pins in governance.json and the README commands to replay. Keep immutable inputs and original approvals for replay on any future migration. No claim or candidate automatically inherits a new reader.

## Repository controls

Motor Control ruleset 30757543 uses the Measurement Index bootstrap pattern. It requires a PR, resolved discussions, current GitHub Actions checks Evidence / SCES validation and Motor Control validation, and forbids deletion and force pushes with no bypass actors. Only merge commits are permitted. Review the exact candidate including caller, filters, selection and release paths before merge. Verify action provider, base, test merge and resulting tree. Never treat a check name as proof of independent review. No active publication is allowed by this development workflow. The independent protected release requirements, including exact-artifact selection, interpretation checks and review, remain separate.

## Reuse

Run python -I -B tools/check_adoption.py ../policy ../standard ../engine against clean pinned checkouts. The script checks the original-baseline configuration without credentials. New indexes can reuse it with their own governance.json, equivalent checkout steps, the unmodified rendered SCES template and repository-specific manifest. Verify publication, tag object, effective protections and actual PR and default branch runs separately. Stop for a shared decision on any baseline difference. Use the organization's adoption automation for successor plans. This script grants no authority.

## Scientific record controls

Use movement-performance only for directly scoped observations, clearly attributed reports or transparent derivations. Record population, effector, posture, task, device, exposure, outcome, error and all other material conditions. Targeted review is mandatory. Require a fresh independent Codex execution with its own capture evidence, explicit adverse cases and assessment of each dependency. Never infer independence from two files or a repeated execution ID. Keep unsupported evidence out of selection. Never promote synthetic fixtures.
