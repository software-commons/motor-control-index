# MCI-01 independent coverage review

Codex GPT-6, execution 01a2bfb0-1920-7881-b5c6-75f6ff64b042. Coverage assessment began 2026-12-29T02:50:24Z, after a separate assessment of six individual M1–M3 claims in this thread. This review tests the sufficiency of the 15 proposed reports for the six registered questions. It does not independently qualify new findings. Context records below are challenge evidence only.

## Screening audit

I recomputed each pass using the saved NCBI responses, verified response hashes against the request log, applied the inclusive cutoff to ESummary sortpubdate, sorted newest first with ascending numeric PMID ties and took up to ten unique records. All 19 screened lists matched. The 18 planned passes and one documented keyboard supplement give 129 slots, 118 distinct records and 11 repeated slots. All screened IDs link back to their passes. Another 18 records appear only as targeted challenges. The 136 dispositions comprise 100 exclusions, 21 context records and 15 inclusions. Six inclusions came from the bounded passes and nine from targeted checks. I reviewed excluded titles and selected borderline abstracts, without independently duplicating every exclusion decision.

The numbers below count unique screened records and inclusions from the passes alone. Each area remains insufficient for the entire registered contrast. This is a judgment about these inputs, not a finding of absent effects or absent literature.

| Area | Screened | Included from passes | Included from targeted checks |
|---|---:|---:|---:|
| M1 | 26 | 0 | 2 |
| M2 | 14 | 2 | 0 |
| M3 | 11 | 1 | 1 |
| M4 | 27 | 1 | 2 |
| M5 | 12 | 1 | 3 |
| M6 | 28 | 1 | 1 |

## Challenge by question

**M1 · Seated reach and loading.** The nine-person force study (1859256) identifies a shoulder-height target 45 degrees right of midline and force timing relative to arm motion. The harness study (11486120) jointly restrains shoulder girdle and trunk and reports joint excursion. Neither contrast isolates anatomical shoulder limitation across seated adults with and without that limitation under matched supports. Do not merge participants, coordinate systems, force components or timing. A range change supplies no allowable load. In a further check, 1631202 reports ambiguous interpretation of early forces and often later postural than deltoid activation. This challenges a physiological reading of the timing. No pass inclusion independently fills this row.

**M2 · Preparation and coordination.** The same-start and same-target comparisons (17343946) and sound-triggered response contrasts (33026906) do not separate sensory detection from response selection or compare left- and right-dominant adults under controlled feedback. In 9497145 amplitude interference depends on preparation time in a synchronized reversal task. In 29666884 adding grasp changes the preparation comparison. The M1 exclusion 41366447 actually manipulates feedback, but its post-training position and symmetry measures cannot resolve onset order. PMID 34449841 includes bimanual responses and proactive slowing, so its exclusion should specify the stop-signal manipulation and lack of the required feedback or dominance comparison. No general sequencing rule or neural pathway measurement follows.

**M3 · Finger independence and ABA.** PMC9356123.1 body paragraphs 21, 45 and 65–66 (zero-based body paragraph order) use reference finger assignments and discuss variable actual mappings. Even matching an ABA letter pattern would leave the digits pressing the two A keys uncertain. One needs actual assignments for both alternatives, intervening digit, hand, comparable grip, key spacing and travel, practice, timing and errors. In 9340078 experiment 2 the hand difference depends on movement directions. In 25542201 Methods and Results an assisted virtual keypad and glove are compared with occupational therapy after stroke. The independence index was measured in only four keypad and five comparison participants. Improvement reported within the keypad subset cannot establish between-group superiority, ordinary keyboard independence or a particular fingering. The 15-second repetition measure (37574743) also cannot rank fingers. Reversal by practice, limited mobility, one versus two hands and novice versus experienced performance under fixed geometry remain open.

**M4 · Target acquisition.** The pointing phase before a click or drag (11539107), corrective phase of mouse motion (17126941) and standing toe movements (17273871) have distinct endpoints. PMID 18828047 reports different patterns for gain, individual performance and submovements. PMID 28802437 changes cursor freezing and reports worse drag-and-drop performance for one increase. In 42159597 cognitive covariates complicate touchscreen comparisons. A Parkinson's sample does not supply tremor strata. These data cannot estimate width-by-distance effects on complete tap, click or drag through release across mouse and touch users with and without tremor. Miss exclusions, retry costs, endpoint precision and correction counts need compatible denominators.

**M5 · Initiating selection.** The saccade and reach experiment (34320845) times a different action from selecting an interface target. Head-controlled displacement (19841704) leaves selection activation distinct. Reduced neck mobility covaries with selection outcomes in 14582524. Speech task demands affect lip speed and speech rate differently in 25364223. The switch evaluation in 11322157 is a therapist focus group. The two-person gaze plus switch comparison (33780326) times a combined procedure. None isolates onset, movement criterion and selection event for each of gaze, voice, head and limb switch across mobility groups. Detection, dwell, scanning, switch closure, linguistic preparation and recognizer latency cannot be assigned to the same motor interval.

**M6 · Retention and recovery.** PMID 25365477 abstract explicitly describes two days of four-finger force practice, retention at two weeks and no observed transfer to the tested prehensile task. This is substantive evidence for a particular delayed comparison. It warrants a separate scoped record if selected and cannot be classified as missing retention evidence. It does not exclude transfer under other conditions, including the tapping and gait priming in 43197220. Subsequent acquisition after force-defined fatigue (30832766) differs from retention and physical recovery. The review 42480681 describes heterogeneous outcomes across protocols. Matched novice and experienced groups, block-level changes, rest windows, repeated fatigue measures and later retest of the same and different tasks remain unresolved.

## Material follow-up

- Preserve raw publication date precision separately from the sort key. Some publication fields contain only a year or month. A normalized first day is unsafe as an asserted publication day. Keep later issue dates separate from online availability.
- PubMed flagged quoted phrases for finger coupling and assistive input in M3 and M5. Empty passes M2-1 and M3-2 cannot establish absence. The Humans filter still returned off-topic animal records. Broad adaptation terms and a recency limit sharply constrain M6.
- The targeted-challenge label alone does not document a reference trail. Record the seed and route for each addition, including any unsuccessful attempt to find a directly opposing primary report per area. Some checks here differ in intervention or outcome. They limit generalization without directly refuting the source. Document any unresolved access separately. Keep the bounded search distinct from supplementary retrieval.
- Review promotion of 25365477 and 25542201 separately if specific retention or assisted independence is to be indexed. Context status alone supplies no canonical assertion. Check protected adoption independently of the frozen register's historical blocked status.

## Reproducible inspection details

Input SHA-256 digests at review time

- search.json b64e8c0c1697a8fd75a986a983c4ce5192d14ce8f3cba265cbebda7275e46fbd
- candidates.json 9738f919f4e801dd24008562bf6819dd1fafb20a52a50e676b2f6b7e0012cd26
- scope.md 6d2bb8ba6650f30b2f741f8bce997d924611b618ddc6251822379c522e28aed4
- brief.md db53e3e4fa25b1b511cf8d6b18289546b241a067873c0694fc7b1101cc5f23a2

Direct inspection used NCBI EFetch XML. Receipt identifiers are the execution above, acquisition times, database IDs and response digests. No article text is redistributed.

- 2026-12-29T02:51:07Z [PMC9356123.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9356123/), PMID 35930064, db=pmc id=9356123, XML SHA-256 2a69746c6988138a5c53deb22478ac67a27c12ff184621f56dc96b51edb0b13c.
- 2026-12-29T02:51:09Z db=pubmed, all 136 PMID keys in candidates.json file order, comma joined, XML SHA-256 dc2c10d709478a121be2cc58973001f495c28f409476395bfc039eb6783e9538. All IDs returned. Every recorded abstract digest matched. For [25542201](https://pubmed.ncbi.nlm.nih.gov/25542201/) abstract SHA-256 5b4ebb2691e6a6530bc887b952c6f4b7239033f28fbd360aad514111ab6f3b39 and for [25365477](https://pubmed.ncbi.nlm.nih.gov/25365477/) c155e5bf1622f51a73e7455b654129b57c267ebed6cc1e87ad91f09ff4dddf17. Digests use UTF-8 itertext of Article/Abstract/AbstractText nodes joined by LF without an added final newline.
- Prior challenge in this execution, 2026-12-29T02:47:20Z db=pubmed id=24963941,21687986,27085840,26089311,27371918,1631202,23825395, XML SHA-256 6b88b6365510809afe4ced031886acdc46a743bb8c0cef9f9b3e9ef021cb97b8. See [1631202](https://pubmed.ncbi.nlm.nih.gov/1631202/) for the M1 challenge.
Review completed 2026-12-29T02:52:42Z.
