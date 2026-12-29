# MCI-01 screening, provenance and challenge log

[Original register](scope.md) and [keyboard supplement](MCI-01.md) were frozen before retrieval at 3653f2b3670e693e184887a207f03aeacc9a494c and 4de50ad respectively. The former's blocked state describes the starting checkpoint. Adoption landed at 09c6d08f4cc7defffaf43e54a8316e94d806a2d6 after separate technical review, with [SCES](https://github.com/software-commons/motor-control-index/actions/runs/52434471275) and [domain](https://github.com/software-commons/motor-control-index/actions/runs/52434470830) checks verified on main.

## Selection

See [search log](search.json) for exact ESearch expressions, warnings, result pages, retrieval times and response hashes. ESummary returned publication strings with varying precision. Each date_keys value preserves the normalized sort key followed by the original publication string. Use the first for selection only. Exclude sort dates past 2026-12-28, retain other records in descending date then ascending numeric PMID order. Inspect ten per pass or all if fewer. ESearch returned some 2027 issue dates despite the publication filter. M6-0 required three extra pages. A temporary HTTP 429 was resolved by slowing requests and reusing completed pages. M3 and M5 warnings and empty passes are retrieval limits, not evidence of absence.

The 19 passes produced 129 screening slots and 118 unique records. The [candidate log](candidates.json) adds 18 targeted challenges, with 15 selected reports, 21 contextual records and 100 exclusions across the combined set. Resolve numeric keys at https://pubmed.ncbi.nlm.nih.gov/ followed by the PMID and a slash. Screen titles first, then abstracts for plausible contrasts. Prioritize directly inspectable methods and reports isolating one registered action contrast. Context covers alternate manipulations and related work without an admitted claim. No extrapolation from metadata. For 34449841 specifically, stop-signal inhibition does not resolve sensory feedback or dominance during cued preparation. See [independent assessment](coverage-review.md) for disagreements and remaining uncertainty. Its search hash predates adding date_keys. Remove only date_keys and serialize as SCES canonical JSON to replay it.

### Supplementary routes

These were separate PubMed site searches through web search, followed by direct NCBI retrieval. The seeds are the registered contrasts. The extra reports challenge generalization beyond the first ten records. They are not part of the recency sample.

| Seed | Search terms | PMID or PMC |
|---|---|---|
| M1 | seated reaching trunk restraint stroke shoulder elbow trunk support reach kinematics | 11486120, 1859256 |
| M3 | typing successive same finger keystrokes interkeystroke interval skilled typing two finger coordination letter pairs keyboard | 9340078 |
| M3 | interkeystroke interval typing same finger different finger keystroke transitions QWERTY typists keystrokes bigrams, PMC | PMC9356123.1 |
| M4 | computer mouse target width dragging pointing motor impairment speed accuracy errors | 17126941, 18828047 |
| M4 | dragging clicking pointing mouse target size adult drag drop movement time | 11539107, 28802437, 6698142 |
| M5 | assistive switch scanning head movement dysarthria cerebral palsy speech articulation selection time | 33780326, 11322157 |
| M5 | speech dysarthria articulatory kinematics adults cerebral palsy tongue lip control | 25364223, 28494172 |
| M5 | head pointing cursor head mouse disability target acquisition adults | 19841704, 14582524 |
| M6 | fatigue impairs motor skill learning retention practice finger force rest day | 30832766, 42480681, 25365477 |

The [reference audit](references.json) records indexed bibliographies and the additional opposed-result checks. These are checks on the 15 attributions, separate from the candidate denominator. M1 and M2 had no indexed reference PMIDs on the selected records, so use the independent reviewers' leads. No exact reversal of the same reported contrast was established. Differences of population, event or mechanism prevent stronger conclusions. The available papers do not complete the broader contrasts. The independent coverage review explains each insufficiency without treating it as evidence that an effect is absent.

## Receipts and use

NCBI EFetch XML, database pubmed. For the abstract fingerprint, concatenate itertext within each Article/Abstract/AbstractText and join nodes with one LF, UTF-8 with no added terminator. For the CC BY 4.0 [Pinet et al. text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9356123/) use db=pmc, id=9356123, retmode=xml. Join itertext of zero-based .//body//p elements 16, 18, 20, 21, 22, 27, 28, 31 and 45 by LF. The PMC browser route presented a challenge and Europe PMC timed out. NCBI EFetch succeeded. Raw response digests in captures refer to transport batches. Recheck individual extracted text against captured_sha256 before relying on an edition. No complete article, participant data or abstract text redistributed. Findings are paraphrases.

Research and independent verification are separate Codex executions in the same model family. Agreement verifies attribution only. It is neither independent replication of participant data nor a public release review. The six-month review window is a local conservative refresh interval for corrections and changed indexed versions. Trigger earlier review on any changed source or material counterexample. The study branch preserves failed checks and access limitations separately from missing scientific evidence.
