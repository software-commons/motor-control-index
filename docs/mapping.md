# Study interpretation 0.3.0

This policy maps eligible claims to searchable descriptors. Follow each fact's evidence array to the provisional claim revision and this mapping. The primary locator and citation refer to the reported result. Method fields have their own locator, citation and due date. Inspect the original conditions, limitations and reuse terms. Null means unavailable for this use. It does not assert absence in nature or even in the full paper.

## Mapping audit

- Preserve study, area, task, population, outcome and specified error labels. Device is a search label for apparatus, interface, recording method or stimulus. Effector can describe a response class. Neither identifies hardware geometry or actual finger trajectories. Suppress unspecified terms and the mouse-based hand inference. Posture can include restraint conditions. Compare seated and standing only.
- Preserve scope exposure as protocol context, including cues, trial counts and near/far contrasts. Only the 15-second trial in finger-repetition supplies an explicit duration here. Route the toe target bounds to geometry and floor position to frame. For reach-preparation retain shoulder height and angle relative to body midline. These describe target placement, never keyboard geometry.
- Sequence labels describe successive keys, click versus drag, instructed alternation or tapping before walking. They never identify actual digits. Leave objective empty unless explicitly mapped to copying a word. Proficiency groups are analysis groups, never practice histories.
- [Typing](../sces/records/claim/typing-transition--1.json) uses [French AZERTY](https://pmc.ncbi.nlm.nih.gov/articles/PMC9356123/) for coding. See materials controls 2–3, Table 3 and Figure 6. Search with the four retrieval labels in README, then apply classification to each returned ID. Only typing-transition matches French-AZERTY-reference. Leave layout, pitch, travel, geometry, digit_sequence, grip and practice unknown even on self-comparison.
- [Alternation](../sces/records/claim/alternation-method--1.json) supplements one report. Instructions describe B and M with index and middle fingers. No sensors identify the executed sequence here. Keep the printed formula and unit separate. Never use the repetition outcome for speed.

## Decisions

The raw reader requires string inputs. Missing arguments and nonstrings are input errors. Only retrieval uses * as a wildcard. The wrapper additionally reports an omitted proposal, blank or trimmed case-insensitive unknown as unresolved with the requested field in missing. In both paths a missing proposal can never establish agreement or difference.

For applicable, an unsupported condition returns unsupported. The reader checks the requested fact first. A null names the unavailable field in unknown. Check trace evidence for conflicting or withdrawn states, which block use even with a populated value. For a known descriptor, exact matching gives same. Only opposite seated and standing positions yield different. Every other proposal, including whitespace and unknown, reads a null policy field unresolved_proposal. No parsing of free text, aliases, dimensions or units. For compare, equal is literal descriptor equality. False alone establishes no physical contrast. A null identifies each missing side in unknown. Unqualified results confer no certification.

## Evidence lifecycle

Verify the complete byte set, then select by exact identity and latest continuous replacement chain. Omit pending, invalidated, superseded or disputed findings and unavailable sources. Never fall back to a previous positive. This draft supports one direct source per claim. An updated claim revision requires reviewed remapping before projection. Missing required evidence blocks validation. Run pinned SCES and compare every eligible revision to the projected bindings. Neither local selection nor the development reader certifies evidence. Replay previous editions from their own Git trees.

The wrapper rejects a blank condition or a missing proposal paired with an unsupported condition as an input error.
