---
baseline_schema: "3.1.0"
pack: "baselinedocs"
document: "roadmap"
status: "active"
updated: "2026-12-06"
code_ref: "uncommitted"
---

# Family Design Roadmap

Reasoning for every row below lives in `baselinedocs.hallucination.md` under the entry named in its Basis column. Do not restate it here.

**Provenance, and a limit on how this document may be read.** This pack was adopted from `DESIGN.md`, which is a decision log and records no execution history for the family design: no phases, no dates, no checkpoints. The area rows below are therefore a status view built by verifying each design claim against the working tree at `0cb913f`. They are not a recorded sequence, and nobody should read them as one. BLD-P1 is the only real phase in this pack, because it is the only work this pack watched happen.

## Design area status

Verified against the repository, not against `DESIGN.md`.

| Area | Basis | Status | Evidence |
|---|---|---|---|
| Trigger architecture | BLD-D1, BLD-D38, BLD-D39 | implemented | `agents/openai.yaml` sets `allow_implicit_invocation: false` in exactly the user entrypoints; every other skill sets `true`. Pinned by `tests/test_skill_metadata.py` |
| Pack schema 2.0 | BLD-D2 | implemented | `contract/pack-contract.md` defines 3 required and 2 conditional documents; the `status` enum holds `draft`, `active`, `blocked`, `complete` |
| Frontmatter semantics | BLD-D3 | implemented | contract states `updated` as the edit date and `code_ref` as the inspected code state, with `uncommitted` and `unknown` as valid values |
| Checkpoint contents | BLD-D4 | implemented | `baselinedocs-run/references/execution-contract.md`, `Phase checkpoint`, lists outcome, evidence, changed files, unresolved risk, next phase, and routes reasoning to `hallucination` |
| Run and save boundary | BLD-D5 | implemented | `README.md` trap table states it; `run` checkpoints each phase |
| Hook infers nothing | BLD-D6, BLD-D37 | retired | Hook adapter retired and removed in BLD-P8. Checkpoint execution handled in-thread by `run` |
| Rule placement | BLD-D7 | implemented | byte-identical packaged `pack-contract.md` and `report-style.md` copies, `baselinedocs-load` exempt from the latter, each with a gate sentence in its `SKILL.md`. Pinned by `tests/test_references.py` |
| Workflow sequence written down | BLD-D8 | implemented | `README.md` Mermaid flowchart plus the branch table |
| README leads with the workflow | BLD-D9, BLD-D50 | implemented | `README.md` order is problem image, Install, Daily Guide card, pack image, Workflow (image, branch table, trap table), Scenarios, Skills; the workflow is an image, not Mermaid; no per-skill install command for the family present |
| Onboard scope gate | BLD-D10 | implemented | `baselinedocs-onboard/SKILL.md` steps 4 and 5, and its first two Reading Rules |
| Initiative routing | BLD-D11, BLD-D12, BLD-D13 | implemented | `onboard` steps 2 and 3; `Never write the index` in step 2 |
| Dependency edges and coupling | BLD-D14, BLD-D15, BLD-D16 | implemented | `onboard` Reading Rules, four consecutive rules covering edges, collected references, unresolved references, and the index-status contradiction |
| Output leads with state | BLD-D17, BLD-D34, BLD-D51 | implemented, amended | `baselinedocs-onboard/SKILL.md` `Output`: six sections, `Needs you now` first, progress as chips, bar, strip and board |
| Source material excluded | BLD-D18 | implemented | `onboard` Reading Rules, retained-source-material rule keyed on absent baseline frontmatter |
| Resume family dissolved | BLD-D19, BLD-D20 | implemented | no `resume-*` folder on disk; `baselinedocs-brief` present and set to `false` |
| Evidence retention | BLD-D21, BLD-D29 | implemented | `contract/pack-contract.md`, `Evidence density`, carries both lists, the resolved-mistake distinction, and the external-log permission. Packaged copies re-synced |
| `useguide` role | BLD-D22, BLD-D29 | implemented | contract, `Conditional documents`, carries the criterion, the five valid forms, and the wiki routing rule |
| Execution policy gate | BLD-D23 | implemented | `execution-contract.md`, `Selection gate`. Pinned by `tests/test_run_policy.py` |
| Multi-pack routing | BLD-D24 | implemented | contract, `Multi-pack initiatives`; and `docs/baseline/baseline-gateway.index.md` now exercises it |
| Report structure | BLD-D31, BLD-D32, BLD-D33, BLD-D34, BLD-D35 | implemented | `contract/report-style.md` carries the layout rules plus the four-column exception; packaged copies `cmp` clean; `baselinedocs-onboard/SKILL.md` `Output` is five flat sections, `Read record` removed |
| Decision entry register | BLD-D36, BLD-D69 | implemented, evidence-only `Rejected` and optional `What breaks` added by BLD-D69 | `contract/pack-contract.md`, `Register`, a standalone section after `Required documents`, states the compact form for a decision's parts and the loss-verification step; packaged copies `cmp` clean |
| Installation profiles | BLD-Q1 | deferred | no platform mechanism exists to build against |
| Organization-wide hook rollout | BLD-Q2, BLD-D37 | closed | Hook mechanism removed from repository in BLD-P8; rollout no longer applicable |
| Silent loader entrypoint | BLD-D39 | implemented | `baselinedocs-load` implemented as a silent pack loader with single-word confirmation output; exempt from `report-style.md` in `tests/test_references.py` |
| Rule recall after compaction | BLD-D40, BLD-D61 | implemented in `baseline-core` | `baselinedocs-recall` merged into `baseline-core` by BLD-P31; the loader sentences are pinned by `CORE_LOADER_SENTENCES` in `tests/test_references.py` |
| Test harness | BLD-D41 | implemented, CI unobserved | `tests/helpers.py`, `pytest.ini`, `tests/test_conventions.py`, `tests/test_packs.py`; `.gitattributes`; `.github/workflows/tests.yml` has not run on GitHub |
| Mandatory entry index and heading format | BLD-D42 | implemented | `contract/pack-contract.md`, `Entry index`; 14 packaged copies `cmp` clean; `tests/test_packs.py` has no threshold and fails a `hallucination` with no index |
| Guide to the skills | BLD-D43 | implemented, selection unobserved | `baselinedocs-help/` with `references/guide.md`; `tests/test_references.py` `test_help_guide_names_every_skill` |
| ADR from a closed decision | BLD-D44 | implemented, selection unobserved | `baselinedocs-adr/` with the unmodified AWS `references/template.md` and `process.md`; checksums in BLD-D44 |
| Mechanical structure check | BLD-D46, BLD-D47 | implemented, CI matrix unobserved | `contract/bldh.sh` with byte-identical `scripts/bldh.sh` copies; commands `outline`, `find`, `next-id`, `close-plan`, `check`; gates pinned by `TOOL_SKILLS` in `tests/test_references.py`; `tests/test_bldh.py` builds one case per rule |
| Closed question keeps its number | BLD-D47 | implemented | contract `Entry index` states the `Closes` line; `close-plan` and WARN `identifier-gap` in the tool; `sync-decisions` and `save` run `close-plan`, pinned by `test_skills_that_close_questions_run_close_plan` |
| Release version in the frontmatter | BLD-D45, BLD-Q6 | implemented, workflow unobserved | top-level `version:` in every `SKILL.md`; `scripts/stamp_version.py`; `tests/test_version.py`; `.github/workflows/release.yml` has not run on GitHub |
| Commit skills | BLD-D48, BLD-D53 | moved to the `commit-composer` repository | no `commit-*` folder, contract file or test remains here; the history of those paths lives in the new repository |
| Installed-skill upgrade | BLD-D49 | implemented, upgrade path unobserved | `baselinedocs-self-upgrade/` with `scripts/upgradekit.sh`; `tests/test_upgradekit.py` holds one case per rule; `OWN_SCRIPTS` in `tests/test_conventions.py`; `compare` run against this machine's 190 installs |
| Onboard report as visuals | BLD-D51 | implemented, host render unobserved | `baselinedocs-onboard/SKILL.md`: no file record, no `Unresolved references` section, one `Not read:` line in `Caveats`, fixed chip table, HTML page with Mermaid only on request |
| README illustrations | BLD-D50 | implemented, GitHub render unobserved | 34 WebP under `assets/` (17 light, 17 dark) rendered from `assets/source/*.html` with `shared.css`, `shared.js`, `finish.py`; `README.md` selects them with `<picture>`; `tests/test_readme_assets.py` pins one `data-skill` chip per skill in `family-map.html` |
| `bldh.sh` on role-named files | BLD-D56 | implemented, CI matrix unobserved | `baseline-core/scripts/bldh.sh` `bare_baseline` and the `filename-mismatch` WARN; three cases in `tests/test_bldh.py`, which fail against the previous tool |
| Callout group across repositories | BLD-D57 | implemented, selection unobserved | `baselinedocs-callout/SKILL.md`, `A group across two repositories` and retiring step 3 |
| Work ticket line | BLD-D58 | implemented, no pack carries one yet | `baseline-core/references/pack-contract.md` `Work tickets`; `ticketok` and `ticketline` in `bldh.sh`; two cases in `tests/test_bldh.py` |
| Co-work mode and schema 3.0 | BLD-D59, BLD-D60, BLD-D71 | in progress | BLD-P26 to BLD-P29 complete; BLD-P30 field test done, reinstall, Atlantic cleanup and a pack upgrade wait on the user |
| Core skills load their rules, `recall` merged | BLD-D61, SC-D23 | implemented, selection unobserved | `baseline-core` and `baseline-academic-core` set `true`; `CORE_SKILLS` in `tests/test_skill_metadata.py`, `CORE_LOADER_SENTENCES` in `tests/test_references.py`; no `baselinedocs-recall` folder |
| Pack format migration and semver schema | BLD-D70 | implemented, no host run | `baselinedocs-migrate/SKILL.md`; `baseline-core/references/pack-revisions.md`; `SCHEMA` and `schema-newer` in `bldh.sh`; `test_current_schema_revision_agrees_everywhere`; see BLD-P34 |
| Smart loading across indexes, entry scope | BLD-D65 | implemented, selection unobserved | `baselinedocs-load/SKILL.md` direct and smart modes with the manifest; `baselinedocs-onboard/SKILL.md` task routing, several indexes, entry scope; see BLD-P32 |

## BLD-P1: adopt `DESIGN.md` into this pack

Acceptance criteria:

- every section of `DESIGN.md` maps to a named destination, including the sections that map to the existing `skill-consolidation` pack rather than to a new file
- nothing `skill-consolidation` already owns is restated here
- `DESIGN.md` is unchanged, byte for byte
- `uvx pytest tests/ -q` stays green, including `test_no_typographic_dashes`, which globs this pack

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 24 passed, 63 subtests passed |
| Source | `DESIGN.md`, 495 lines, 60,743 bytes, unchanged at this phase. `git status` reported it clean |
| Files created | 5: 4 pack documents and the initiative index |
| Source sections mapped | 22 of 22 |
| Sections deferred to `skill-consolidation` rather than restated | 7 |
| Entries written here | 30: BLD-D1 to BLD-D26, BLD-Q1 to BLD-Q4 |
| Entry index | required and present. 30 entries, above the 20-entry threshold |
| Content dropped | none |

Changes:

| File | Change |
|---|---|
| `docs/baseline/baselinedocs/baselinedocs.introduction.md` | new. Scope, the out-of-scope table naming each other owner, verified current truth, target, constraints, platform basis |
| `docs/baseline/baselinedocs/baselinedocs.roadmap.md` | new. This document |
| `docs/baseline/baselinedocs/baselinedocs.hallucination.md` | new. 30 entries with an entry index |
| `docs/baseline/baselinedocs/baselinedocs.sourcecode.md` | new. Instruction surfaces, checkpoint hook execution flow, execution policy, pack layout |
| `docs/baseline/baseline-gateway.index.md` | new. Routes the two packs, carries the dependency edge and the cross-pack checkpoint |
| `DESIGN.md` | untouched. Retention was not authorized either way, so the source is retained as it stands |

### Coverage ledger

Every section of `DESIGN.md` at `0cb913f`, with its destination. A destination naming `skill-consolidation` means the information is already recorded there in fuller form and was deliberately not copied.

| Source section | Lines | Destination |
|---|---|---|
| Decision Summary | 3-38 | split by row. Rows about the family design became entries BLD-D1 to BLD-D26 here; rows about the consolidation are already `skill-consolidation` SC-D1 to SC-D21. The table's own function is served by the entry index in each `hallucination` |
| Trigger Architecture | 40-51 | BLD-D1. Mechanics in `baselinedocs.sourcecode.md`, `Instruction surfaces`; counts in `baselinedocs.introduction.md`, `Current truth` |
| Pack Schema | 53-68 | BLD-D2 |
| Frontmatter Semantics | 70-74 | BLD-D3 |
| Checkpoint Model | 76-92 | BLD-D4, BLD-D5, BLD-D6. Execution flow in `baselinedocs.sourcecode.md`, `Checkpoint hook` |
| Rule Placement | 94-124 | BLD-D7, and the surface table in `baselinedocs.sourcecode.md`. The criterion for which skill ships which asset is `skill-consolidation` SC-D16 and SC-D17, cited and not restated |
| Report Style As A Shipped Asset | 126-136 | `skill-consolidation` SC-D17 |
| Hard-Wrapped Paragraphs | 138-146 | `skill-consolidation` SC-D18 |
| Entry Index | 148-164 | `skill-consolidation` SC-D19 |
| Misfiled Content | 166-178 | `skill-consolidation` SC-D20 |
| Workflow Sequence | 180-195 | BLD-D8 |
| README Shape | 197-205 | BLD-D9 |
| Onboard Scope Gate | 207-237 | BLD-D10, BLD-D11, BLD-D12, BLD-D13, BLD-D14, BLD-D15, BLD-D16, BLD-D17, BLD-D18 |
| Resume Family Dissolved | 239-272 | BLD-D19, BLD-D20 |
| Skill Consolidation, all subsections | 274-379 | `skill-consolidation` SC-D1 to SC-D14 and SC-D21, and its roadmap SC-P1 to SC-P14 |
| Detect And Repair | 381-430 | `skill-consolidation` SC-D12, and `skill-consolidation.sourcecode.md`, `The sync and audit skills` |
| Evidence Retention | 432-451 | BLD-D21, and the shipping gap as BLD-Q3 |
| Useguide Role | 453-463 | BLD-D22, and the shipping gap as BLD-Q3 |
| Loop Engineering | 465-469 | BLD-D23. Policy tables in `baselinedocs.sourcecode.md`, `Execution policy` |
| Multi-Pack Routing | 471-480 | BLD-D24. Layout in `baselinedocs.sourcecode.md`, `Pack layout on disk`; instantiated by `docs/baseline/baseline-gateway.index.md` |
| Deferred Work | 482-487 | BLD-Q1, BLD-Q2, and BLD-D26. The closing line that nothing about the skill family remains deferred is carried by the Risks table below |
| Research Basis | 489-495 | `baselinedocs.introduction.md`, `Platform basis`. All five links preserved |

Two entries here are not in the source. BLD-Q3 and BLD-Q4 were found during this adoption and are marked as such in their own text, so a later reader does not attribute them to `DESIGN.md`.

### Finding: seven sections were already owned, and copying them would have been the easy mistake

`DESIGN.md` reads as one document, so the obvious adoption is one pack holding all of it. Seven of its twenty-two sections are already recorded in `skill-consolidation` in fuller form, with rejected alternatives and measured numbers this file only summarizes. Copying them would have produced two descriptions of the same twenty-one decisions with nothing pinning them together, which is the drift the family's own rule-placement decision exists to prevent, reproduced inside the documentation about it.

The check that caught it was reading the existing pack in full first, all 1,254 lines, before deciding the layout. Reading it by headings would have shown a pack named for consolidation and would not have shown that it already owns the report-style, hard-wrap, entry-index, and misfiled-content decisions, none of which is about consolidating a skill.

## BLD-P2: close the coverage gaps a planned deletion exposes

Opened when BLD-D27 settled that `DESIGN.md` is deleted rather than retained. A ledger row routing a section to another pack was sufficient while the source stayed on disk; it is not sufficient once the source goes. BLD-D28 carries the reasoning.

Acceptance criteria:

- every fact in the seven sections BLD-P1 routed to `skill-consolidation` is present in the pack that owns it, checked at fact granularity rather than section granularity
- each addition lands in the entry whose subject already covers it, with no new entry and no new document
- `DESIGN.md` still unchanged, byte for byte
- `uvx pytest tests/ -q` stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 24 passed, 63 subtests passed |
| Method | every numeric token and every capitalised term in the 225 deferred lines of `DESIGN.md`, checked for presence across `skill-consolidation` |
| Facts checked | all tokens in the seven deferred sections |
| Gaps found | 2 |
| Gaps closed | 2 |
| Entries or documents added | none. Both facts belonged inside an entry that already existed |
| `DESIGN.md` | unchanged. `git status` reports it clean |

| Gap | Where it belonged | Source |
|---|---|---|
| Terraform separating `plan` from `apply` as the same shape of argument for keeping a detect skill apart from a repair skill | `skill-consolidation` SC-D12, its rejected one-skill-per-comparison-scope alternative | `DESIGN.md:424` |
| the entry index breaking even at about five percent of entries deferred, and its projected saving near 35,000 tokens per load on a 342 KB journal | `skill-consolidation` SC-D19, `Why conditional rather than mandatory` | `DESIGN.md:152` |

Changes:

| File | Change |
|---|---|
| `skill-consolidation.hallucination.md` | two facts added to SC-D12 and SC-D19; frontmatter `updated` to 2026-08-28 and `code_ref` to `0cb913f`, the state inspected |
| `baselinedocs.hallucination.md` | BLD-D27 records the replacement decision and its prerequisites; BLD-D28 records the ledger-versus-coverage lesson; two index rows added |

`skill-consolidation`'s roadmap still states that its phases SC-P9 through SC-P14 are uncommitted, and that is left alone here. It is a pack that has fallen behind the code, which `baselinedocs-sync-codebase` owns, and repairing it in passing would mix an unrelated correction into a coverage phase.

## BLD-P3: close both open questions and finish the handover

Three deliverables, joined because all three were unblocked by the same round of user decisions. Reasoning is in BLD-D29 and BLD-D30; the `AGENTS.md` work is the last prerequisite BLD-D27 listed.

Acceptance criteria:

- `contract/pack-contract.md` carries the retention standard and the `useguide` definition in full, and all 11 packaged copies are byte-identical to it
- the contract's section structure is verified by reading the whole file, not the diff
- no identifier anywhere in `docs/baseline/` is written without its pack prefix, and no cross-pack reference points at a heading that does not exist
- no file outside `docs/baseline/` names `DESIGN.md`
- `uvx pytest tests/ -q` stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 24 passed, 63 subtests passed |
| `contract/pack-contract.md` | 108 lines to 129 |
| Packaged contract copies | 11, re-synced, `cmp` clean against canonical |
| Contract structure | all 12 headings present and all 5 role bullets under the correct heading, checked by listing each bullet with the heading above it rather than by eye |
| Identifiers renamed | 34 in this pack, 43 in `skill-consolidation`, and every reference to them |
| Unprefixed identifiers left | 0 in both packs |
| Dangling cross-pack references | 0. Every `SC-` reference in this pack resolves to a heading in `skill-consolidation` |
| `DESIGN.md` references outside `docs/baseline/` | 0 |
| `DESIGN.md` | still unchanged, byte for byte |

Changes:

| File | Change |
|---|---|
| `contract/pack-contract.md` | `Evidence density` gains the keep and discard lists, the resolved-mistake distinction, and the external-log permission; `Conditional documents` gains the `useguide` definition, its five valid forms, and the wiki routing rule |
| `<skill>/references/pack-contract.md` | all 11 copies re-synced |
| `baselinedocs.hallucination.md` | BLD-D29 and BLD-D30 added; BLD-D21 and BLD-D22 reduced to reasoning now that the contract carries the rule; BLD-Q3 and BLD-Q4 closed and their analysis carried into the decisions; every identifier prefixed |
| `skill-consolidation.hallucination.md` | every identifier prefixed; SC-Q6 records which of its clauses BLD-D30 settled and which stay open |
| `skill-consolidation.roadmap.md`, `skill-consolidation.sourcecode.md`, `skill-consolidation.introduction.md` | every identifier prefixed |
| `AGENTS.md` | four references to `DESIGN.md` rewired to the packs: the ships table, the rule against citing a non-shipping file to justify a cut, `Where reasoning goes` with a pack-ownership table, and the merge pointer under `Conventions` |
| `baseline-gateway.index.md` | identifier rule, dependency edge, and cross-pack checkpoint updated |

### Finding: the contract edit was verified by reading the whole file, and that is why it can be trusted

`skill-consolidation` SC-D21 records an earlier contract edit that destroyed the `## Conditional documents` heading, passed `cmp` across all 11 copies, and kept the suite green, because every check available measures whether the copies agree rather than whether the source is still correct. This phase touched the same two regions of the same file. The structure check above is that lesson applied rather than restated: the heading list and the bullet-to-heading mapping were both produced mechanically after the edit, before the copies were made.

### Finding: closing BLD-Q3 moved a rule, so a duplicate had to be removed in a fixed order

BLD-D21 and BLD-D22 each carried the full text of a rule the contract only summarized. Once the contract carried it, those two entries held a second copy, and a second copy of a rule is the thing this repository spends the most effort removing. The order was forced: widen the contract, re-copy to all 11, verify, then trim the pack entries. Trimming first would have dropped the rule for as long as it took to notice, which is the sequencing `skill-consolidation` SC-D10 already records. What is left in BLD-D21 and BLD-D22 is reasoning, which the contract deliberately does not carry.

## BLD-P4: delete the source

The last step of the adoption, kept as its own phase because it is the one act in this sequence the repository cannot undo by editing a file. BLD-D27 carries the decision and the prerequisites it had to clear.

Acceptance criteria:

- the full-file coverage check runs once more, over all 22 sections rather than the 7 BLD-P2 checked, and every apparent gap is either closed or shown to be a formatting difference
- `DESIGN.md` is recoverable from Git history after the deletion, and the exact command is recorded
- no file outside `docs/baseline/` names `DESIGN.md`
- `uvx pytest tests/ -q` stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 24 passed, 63 subtests passed |
| Coverage check scope | every numeric token and every capitalised term in all 495 lines, against both packs |
| Apparent gaps | 5 |
| Real gaps | 0. All five were false positives, listed below |
| Recovery command | `git show 0cb913f:DESIGN.md`, verified to return 495 lines before the deletion |
| `DESIGN.md` references outside `docs/baseline/` | 0 |
| File state | deleted from the working tree. `git status` reports ` D DESIGN.md` |

The five apparent gaps, each checked rather than waved through:

| Flagged | Verdict |
|---|---|
| `2415` and `3460` | present as `2,415` and `3,460` in BLD-D18. The source wrote them without thousands separators; this pack writes them with. Same fact |
| `Concern` | a column header in the source's decision-summary table, not a fact |
| `Consequences` | a section heading in the source's detect-and-repair section. Its content is in `skill-consolidation` SC-D12 and `skill-consolidation.sourcecode.md` |
| `Inconsistent` | the label on a decision-summary row. The decision on that row, adding schema, status, date, and code provenance frontmatter, is BLD-D2 and BLD-D3 |

Changes:

| File | Change |
|---|---|
| `DESIGN.md` | deleted |
| `baselinedocs.introduction.md` | the source row now records the deletion and the recovery command; `DESIGN.md` removed from the does-not-ship constraint, since it no longer exists to not ship |
| `baselinedocs.roadmap.md` | this phase; next action; the line-count figure corrected from 496 to the 495 Git reports |
| `baselinedocs.hallucination.md` | BLD-D27 records the deletion as done |
| `baseline-gateway.index.md` | cross-pack checkpoint updated |

### Finding: the line count in BLD-P1 was wrong by one, and only the deletion exposed it

BLD-P1 recorded the source as 496 lines. `git show 0cb913f:DESIGN.md | wc -l` returns 495. The figure came from a reader that numbers a trailing blank line; `wc -l` counts newline characters. One line is not a consequential error, but the way it survived is: it was written into a checkpoint, carried into the introduction, and read back twice without being questioned, because a number in a table looks like a measurement whether or not anything measured it. Corrected in both places to the figure a command returns.

## BLD-P5: give `report-style.md` the shape of a report, and reinstall

Opened 2026-08-29 by a user review of a real `onboard` run in an unrelated repository. Four of the findings were layout, one reversed a shipped rule, and one proposed removing the load manifest. BLD-D31, BLD-D32, and BLD-D33 carry the reasoning; the reinstall is the next action BLD-P3 left standing, and it is in this phase because a rule that does not reach a machine changes nothing on it.

Acceptance criteria:

- `contract/report-style.md` carries the layout rules and all 14 packaged copies are byte-identical to it
- a general rule lives in `report-style.md` and a report's own section names live in that skill's `SKILL.md`, with neither restating the other
- the load manifest is compressed rather than removed, and still reports lines read
- all four host skill directories match this repository, contract and report style included
- `uvx pytest tests/ -q` stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 24 passed, 63 subtests passed |
| `contract/report-style.md` | 25 lines to 41. 4 rules to 8 |
| Packaged report-style copies | 14, re-synced, `cmp` clean against canonical |
| Contract copies | 11, untouched. No contract edit in this phase |
| Host directories updated | 4: `.claude`, `.agents`, `.kilocode`, `.kiro`. Each holds 15 skills, 11 contract copies, 14 report-style copies |
| Installed state verified | every skill folder diffed against this repository. The only difference is a gitignored `scripts/__pycache__` in `setup-hooks` that the installer does not copy |
| Entries written | 3: BLD-D31, BLD-D32, BLD-D33 |

Changes:

| File | Change |
|---|---|
| `contract/report-style.md` | 4 rules added: gloss a quotation, structure a report rather than narrate it, a three-column table budget, and state the default answer set when asking. The next-action rule rewritten from verbatim quotation to structure-preserving restructure |
| `<skill>/references/report-style.md` | all 14 copies re-synced |
| `baselinedocs-onboard/SKILL.md` | `Output` rewritten into two named parts with a section per document role and a compressed manifest; step 11 rewired to point at `Output` instead of restating it; step 9 now requires a reference be said in the agent's own words before it is quoted |
| `AGENTS.md` | `Report style` now states that the asset governs report shape as well as element naming |
| `baselinedocs.hallucination.md` | BLD-D31, BLD-D32, BLD-D33 added; 3 index rows; entry count 32 to 35 |
| `baselinedocs.roadmap.md` | this phase, the design area row, the installed-skills risk row, and the next action |
| `baseline-gateway.index.md` | cross-pack checkpoint updated now that the reinstall is done |

### Finding: the reviewed report was produced with no report-style rules at all

The run under review came from an installed `baselinedocs-onboard` whose folder held no `report-style.md`, and a `pack-contract.md` at 82 lines against this repository's 129. So every formatting quality the reviewer praised was emergent model behavior with nothing behind it, and every formatting defect broke no rule. That is why the reinstall belongs in the same phase as the rule: without it the next run on this machine would have reproduced both, and the fix would have looked ineffective rather than undelivered.

### Finding: three of the six layout complaints were one defect

The load manifest, the unresolved-reference list, and one of the two phase tables all degraded into vertical dumps of field names. All three were tables with more columns than the terminal could render; a two-column table in the same report rendered correctly. The reviewer described the symptom as a wall of text and proposed deleting the manifest. Diagnosing the mechanism is what turned one of those three into a column budget rather than a deletion, and BLD-D33 records why the deletion would have cost a guarantee rather than a table.

### Finding: the installer splits neither `--skill` nor `--agent` on commas

A comma-separated list is treated as one literal name. `-s a,b,c` reports `No matching skills found` and prints the available list, which reads like a discovery failure rather than a syntax error, and `-a` fails the same way with `Invalid agents`. Repeating the flag works: `-a claude-code -a universal -a kilo -a kiro-cli`. Recorded because the first attempt appeared to succeed at a glance, exited non-zero without anything obviously wrong in the visible output, and left all four hosts unchanged. Any later reinstall loops one skill per invocation with the agent flag repeated.

## BLD-P6: narrow `onboard`'s report to pack status only, and extend the table-width exception

Opened 2026-09-04 when this session's own `baselinedocs-onboard` run against this repository's two packs, exactly the exercise BLD-P5's next action called for, returned a report the user judged too wall-of-text and too heavy on bookkeeping. BLD-D34 and BLD-D35 carry the reasoning; BLD-Q5 opens on the gap the change leaves behind.

Acceptance criteria:

- `baselinedocs-onboard/SKILL.md`'s `Output` section reports pack state only, in five named sections, with no `Read record` half
- `contract/report-style.md` states the four-column exception in the section it qualifies, and all 14 packaged copies are byte-identical to it
- both gate sentences, for `pack-contract.md` and for `report-style.md`, survive unchanged in `baselinedocs-onboard/SKILL.md`
- `uvx pytest tests/ -q` stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 24 passed, 63 subtests passed |
| `contract/report-style.md` | 41 lines to 43. 1 exception added to the existing table-width rule |
| Packaged report-style copies | 14, re-synced, `cmp` clean against canonical |
| `baselinedocs-onboard/SKILL.md` | 79 lines to 69. `Output` from two parts, 6 plus 5 items, to 5 flat sections |
| Workflow steps removed | 1: the placement check, since nothing reports its result now |
| Contract copies | 11, untouched. No contract edit in this phase |
| Host directories updated | 0. Reinstall not carried out in this phase |
| Entries written | 3: BLD-D34, BLD-D35, BLD-Q5 |
| Commit | `0d30867`, present on disk with the 16-file change already staged and committed under that hash. No `git commit` was invoked in this session; the commit's origin was not investigated here and was flagged to the user instead |

Changes:

| File | Change |
|---|---|
| `contract/report-style.md` | `Keep a table inside the terminal's width` gains the four-column exception |
| `<skill>/references/report-style.md` | all 14 copies re-synced |
| `baselinedocs-onboard/SKILL.md` | opening paragraph, steps 7 and 8, and one Reading Rules bullet trimmed of promises `Read record` no longer keeps; step 10 (placement check) deleted and the rest renumbered; `Output` rewritten into 5 flat sections |
| `baselinedocs.hallucination.md` | BLD-D34, BLD-D35, BLD-Q5 added; BLD-D33's index status marked reversed by BLD-D34; entry count 35 to 38 |
| `baselinedocs.roadmap.md` | this phase, the design area row, the installed-skills risk row, and the next action |

### Finding: the checkpoint BLD-P5 left standing returned the opposite verdict from what it was written expecting

BLD-P5's next action asked for the report shape to be exercised on a real pack and reported on. It was, this session, against this repository's own two-pack initiative, and the report it produced was the one BLD-P5 itself had just finished making readable: headed sections, budgeted tables, a restructured next action. The verdict was not that the shape held; it was that the shape it replaced, `I. Pack status` plus `II. Read record`, was still too much report for what the user wanted, independent of whether each part inside it was well formatted. A layout fix and a scope fix are different corrections, and BLD-P5 only made the first one available to notice.

## BLD-P7: state a compact register for `hallucination` entries in the contract

Opened 2026-09-04, in the same onboard session as BLD-P6, when the user named the pain point directly: this pack's own entries burn context on every `onboard` because they are written as narrative prose rather than for the agent that reads them. The user pointed at two candidates already present on this machine, the `deprose` skill and the `.agents/skills/caveman*` family, and asked which fit. BLD-D36 carries the reasoning and the rejection.

Acceptance criteria:

- `contract/pack-contract.md` states the compact register for a decision entry's four required parts, and all 11 packaged copies are byte-identical to it
- the rule changes wording only; the four required parts `Required documents` already mandates are not reduced
- the change is scoped to future entries; no existing entry in either pack is rewritten in this phase
- `uvx pytest tests/ -q` stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 24 passed, 63 subtests passed |
| `contract/pack-contract.md` | 129 lines to 140. New `Register` section added directly after `Required documents`, not folded into `Evidence density`: the compact four-part form plus the loss-verification step. Two standalone narrative-incident paragraphs, in `Before writing` and `Boundary with code`, compressed into a trailing clause on the directive each one justified; verified by grep that every term either named survived the compression |
| Packaged contract copies | 11, re-synced, `cmp` clean against canonical |
| Report-style copies | 14, untouched. No `report-style.md` edit in this phase |
| Host directories updated | 0. Reinstall not carried out in this phase |
| Entries written | 1: BLD-D36 |
| Commit | `5bb5e7f`, present on disk with this phase's 14-file change already staged and committed under that hash. No `git commit` was invoked in this session; the commit's origin was not investigated here and is flagged to the user instead |

Changes:

| File | Change |
|---|---|
| `contract/pack-contract.md` | new `Register` section, after `Required documents`: the compact four-part form, the cut-on-sight list, and the loss-verification sentence. `Before writing` and `Boundary with code` each lose one standalone narrative-incident paragraph, folded into the directive above it as a trailing clause |
| `<skill>/references/pack-contract.md` | all 11 copies re-synced |
| `baselinedocs.hallucination.md` | BLD-D36 added; 1 index row; entry count 38 to 39 |
| `baselinedocs.roadmap.md` | this phase, the design area row, the risk row, and the next action |

### Finding: compressing two narrative anecdotes does not reopen BLD-D29

BLD-D29 rejected shipping only the two sentences an agent cannot derive and kept the contract's reasoning in full, on the ground that "derivable" is the writer's judgement, not the agent's. This phase's anecdote compression is a narrower operation: each incident's fact set survives, moved from a standalone paragraph into a trailing clause on the directive it justifies, and checked afterward by grep for every term the original named. Nothing was judged derivable and cut; the words describing it were shortened. BLD-D29's own boundary, keep the reasoning, not necessarily its longest phrasing, was never in question.

### Finding: two commits landed on this repository between this session's own `onboard` read and this phase, from the same user, under identifiers this phase could have collided with

This session's `onboard` read `baselinedocs.hallucination.md` at 35 decision entries, `BLD-D33` newest. Before this phase started editing, commits `0d30867` and `0d1cc02` had already landed on `main`, adding `BLD-D34`, `BLD-D35`, `BLD-Q5`, and this roadmap's own `BLD-P6`, none of it visible to the session that read the pack minutes earlier. Re-reading both files immediately before writing was what caught it; writing from the onboard read alone would have produced a second `BLD-D34` naming an unrelated decision, the exact silent-collision failure `BLD-D30` names as the reason every identifier carries a pack prefix, reproduced one level down inside a single pack's own counter instead of across packs.

## BLD-P8: remove hook mechanism and setup-hooks skill

Opened 2026-09-11 when the user requested complete removal of hooks from the family. BLD-D37 carries the reasoning and rejected alternatives.

Acceptance criteria:

- `baselinedocs-setup-hooks/`, `hooks/`, and `HOOKS.md` removed from the repository
- `tests/test_checkpoint.py` and `tests/test_install_hooks.py` removed; remaining test suite passes cleanly
- `contract/pack-contract.md` updated to remove "hooks" from line 36 and all 11 packaged copies re-synced
- `tests/test_skill_metadata.py` updated to 6 user entrypoints; `tests/test_references.py` updated to empty exemption
- Host installations in `.gemini`, `.agents`, and `.claude` cleaned up
- `uvx pytest tests/ -q` stays green, including `test_no_typographic_dashes`

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 12 passed, 40 subtests passed |
| Hook files removed | `baselinedocs-setup-hooks/` (5 files), `hooks/` (5 files), `HOOKS.md` |
| Test files removed | 2: `tests/test_checkpoint.py`, `tests/test_install_hooks.py` |
| Contract copies | 11, re-synced, `cmp` clean against canonical |
| Host directories cleaned | 3: `.gemini`, `.agents`, `.claude` |
| Entries written | 1: BLD-D37; BLD-D6 retired; BLD-Q2 closed |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `contract/pack-contract.md` | line 36 removes "hooks" from the downstream tools sentence |
| `<skill>/references/pack-contract.md` | all 11 copies re-synced |
| `tests/test_skill_metadata.py` | `baselinedocs-setup-hooks` removed from `ENTRYPOINTS` |
| `tests/test_references.py` | `REPORT_STYLE_EXEMPT` set to empty |
| `AGENTS.md` | `HOOKS.md` and `hooks/` removed from untracked list; report-style exemption note removed |
| `baselinedocs.introduction.md` | counts updated to 14 skills and 6 entrypoints; hooks removed from scope and truth |
| `baselinedocs.sourcecode.md` | `Checkpoint hook` replaced with `Checkpoint model` |
| `baselinedocs.hallucination.md` | BLD-D37 added; BLD-D6 marked retired; BLD-Q2 closed |
| `baselinedocs.roadmap.md` | this phase, design area status, and risks updated |

## BLD-P9: implement baselinedocs-load silent pack loader

Opened 2026-09-16 when the user requested a silent onboard variant that loads a pack into working context with zero conversational explanation, responding strictly with a single confirmation word. BLD-D39 carries the reasoning and rejected alternatives.

Acceptance criteria:

- `baselinedocs-load` created as a user entrypoint with `allow_implicit_invocation: false`
- `baselinedocs-load/references/pack-contract.md` carries a byte-identical copy of `contract/pack-contract.md`
- `tests/test_references.py` exempts `baselinedocs-load` from `report-style.md` and gates on `LOAD_GATE`
- `tests/test_skill_metadata.py` adds `baselinedocs-load` to `ENTRYPOINTS`
- `uvx pytest tests/ -q` stays green, including `test_no_typographic_dashes`

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 12 passed, 45 subtests passed |
| Files created | `baselinedocs-load/SKILL.md`, `baselinedocs-load/agents/openai.yaml`, `baselinedocs-load/references/pack-contract.md` |
| Contract copies | 13, re-synced, `cmp` clean against canonical |
| Exemptions | `baselinedocs-load` in `REPORT_STYLE_EXEMPT` |
| Entries written | 1: BLD-D39 |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `baselinedocs-load/SKILL.md` | new skill instructions with `LOAD_GATE` and single-word confirmation output |
| `baselinedocs-load/agents/openai.yaml` | user entrypoint metadata with `allow_implicit_invocation: false` |
| `baselinedocs-load/references/pack-contract.md` | byte-identical copy of canonical contract |
| `tests/test_references.py` | `REPORT_STYLE_EXEMPT` gains `baselinedocs-load`; `LOAD_GATE` and `LOADER_SKILLS` defined |
| `tests/test_skill_metadata.py` | `ENTRYPOINTS` gains `baselinedocs-load` |
| `baselinedocs.introduction.md` | counts updated to 16 skills and 8 entrypoints |
| `baselinedocs.hallucination.md` | BLD-D39 added; 1 index row |
| `baselinedocs.roadmap.md` | this phase, design area status, and next action updated |

## BLD-P10: add `baselinedocs-recall` to re-read the rules after a compaction

Opened 2026-10-02 when the user reported that agents forget `pack-contract.md` and `report-style.md` after a context compaction. BLD-D40 carries the reasoning and rejected alternatives.

Acceptance criteria:

- `baselinedocs-recall` created as a lifecycle skill with `allow_implicit_invocation: true` and display name `Baseline Docs: Recall`
- both packaged copies byte-identical to `contract/`
- `tests/test_references.py` pins both recall gate wordings and asserts the write gate is absent
- `uvx pytest tests/ -q` stays green, including `test_no_typographic_dashes`

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | 12 passed, 49 subtests passed |
| Files created | `baselinedocs-recall/SKILL.md`, `agents/openai.yaml`, `references/pack-contract.md`, `references/report-style.md` |
| Copies | 14 contract, 16 report style, `cmp` clean |
| Entries written | 1: BLD-D40; `skill-consolidation` SC-D16 amended |
| Live compaction behavior | not observed. Selection after a real `/compact` is untested |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `baselinedocs-recall/` | new skill folder |
| `tests/test_references.py` | `RECALL_SKILLS`, `RECALL_CONTRACT_GATE`, `RECALL_REPORT_GATE`, per-skill report gate lookup |
| `AGENTS.md` | recall criterion under `The pack contract`; display-name exception under `Conventions` |
| `baselinedocs.hallucination.md` | BLD-D40 added; 1 index row |
| `skill-consolidation.hallucination.md` | SC-D16 amendment line and index status |
| `baselinedocs.introduction.md`, `baselinedocs.sourcecode.md` | counts; compaction note under `Instruction surfaces` |
| `baselinedocs.roadmap.md` | this phase, design area row, risk, next action |

## BLD-P11: harden the test harness

Opened 2026-10-02 when the user asked for best-practice improvements to `tests/`. BLD-D41 carries the reasoning and rejected alternatives.

Acceptance criteria:

- every per-skill check is its own parametrized case, and an unclassified skill fails with a message naming the set to update
- `SKILL.md` frontmatter, `agents/openai.yaml`, and pack frontmatter are parsed, not pattern-matched
- the sibling-dependency ban, folder shape, entry-index agreement, identifier prefix and resolution rules each fail on a deliberately broken input
- the stale index count was caught by a test before it was fixed
- the suite is green under `core.autocrlf=true` and `false`
- no shipped skill file changes

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` green. The pass count is not recorded |
| Mutation checks | 9 broken inputs, each reverted: unclassified skill, commented-out policy key, `../` path, `Read` of a sibling, one byte in a packaged contract, dropped index row, hard-wrapped paragraph, en dash in `openai.yaml`, bare and dangling identifier. Each failed with the skill, file, or entry named; the hard-wrap case warned |
| Drift caught before fixing | the entry-index prose stated 42 entries against 43 headings; fixed by removing the number |
| Line endings | clones of the tree under `core.autocrlf=true` and `false` both held LF and passed |
| GitHub Actions | written, not run. `actions/checkout@v4` and `astral-sh/setup-uv@v6` were not verified against the marketplace and are not pinned to a commit |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `tests/helpers.py`, `pytest.ini`, `.gitattributes`, `.github/workflows/tests.yml` | new |
| `tests/test_conventions.py`, `tests/test_packs.py` | new. Dash scan moved here and widened to every text suffix Git lists |
| `tests/test_references.py`, `tests/test_skill_metadata.py`, `tests/test_run_policy.py` | rewritten as parametrized pytest functions; metadata tests parse YAML |
| `AGENTS.md`, `baselinedocs.introduction.md` | test command, dash-test scope |
| `skill-consolidation.introduction.md`, `skill-consolidation.sourcecode.md`, `skill-consolidation.roadmap.md` | synced to the code by `baselinedocs-sync-codebase`: counts replaced by names or dated baselines, the classification, copy tables, pointer graph, and test surface rewritten, stale install and commit claims corrected, the `onboard` placement claim pointed at BLD-D34 |
| `baselinedocs.introduction.md`, `baselinedocs.roadmap.md` | counts removed from current-truth tables and the next action |
| `baselinedocs.hallucination.md` | BLD-D41 added; 1 index row; stated entry count removed |

## BLD-P12: make the entry index and entry headings mandatory

Opened 2026-10-05 by the user. BLD-D42 carries the reasoning.

Acceptance criteria:

- `contract/pack-contract.md` requires an index and a heading per entry from the first entry, states the heading format, and gives the retrofit to the editing skill
- all 14 packaged contract copies are byte-identical to it
- `tests/test_packs.py` has no size threshold and fails a `hallucination` with no `## Entry index`
- the suite stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` green. The pass count is not recorded |
| Contract headings | 12 listed after the edit, none lost |
| Contract copies | 14, re-synced, `cmp` clean against canonical |
| Mutation check | renaming `## Entry index` in `skill-consolidation.hallucination.md` failed the index test, then reverted |
| Retrofit in this repository | none needed. Both journals already carry headings and an index |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `contract/pack-contract.md` | `Entry index` loses the threshold, gains the heading format paragraph and the retrofit rule |
| `<skill>/references/pack-contract.md` | all 14 copies re-synced |
| `tests/test_packs.py` | `INDEX_MAX_BYTES`, `INDEX_MAX_ENTRIES` and the early return removed |
| `baselinedocs.hallucination.md` | BLD-D42 added; index row; header line |
| `skill-consolidation.hallucination.md`, `skill-consolidation.introduction.md` | SC-D19 marked partly reversed, SC-Q6 row and entry note the heading format, threshold mention in the introduction corrected |

The threshold figures in `skill-consolidation.roadmap.md` and in BLD-P1 and BLD-P2 above are history of earlier phases and were left as they are.

## BLD-P13: add `baselinedocs-help`

Opened 2026-10-05. BLD-D43 carries the reasoning.

Acceptance criteria:

- `baselinedocs-help` is a user entrypoint with `allow_implicit_invocation: false`, ships `report-style.md` and its own guide, and ships no `pack-contract.md`
- the guide has a row for every skill, enforced by a test
- the suite stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | green. The pass count is not recorded |
| Files created | `baselinedocs-help/SKILL.md`, `agents/openai.yaml`, `references/guide.md`, `references/report-style.md` |
| Mutation check | removing `baselinedocs-recall` from the guide failed `test_help_guide_names_every_skill`, then reverted |
| Selection by a host | not observed |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `baselinedocs-help/` | new skill folder |
| `tests/test_skill_metadata.py` | `ENTRYPOINTS` gains `baselinedocs-help` |
| `tests/test_references.py` | `test_help_guide_names_every_skill` |
| `README.md` | entrypoint table gains `help`, `adr`, and the missing `load`; heading and lead-in made count-free |
| `baselinedocs.introduction.md`, `baselinedocs.hallucination.md` | entrypoint list; BLD-D43 and its index row |

README still names `setup-hooks` and `HOOKS.md`, which no longer exist. It is outside this phase and left for the user to decide.

## BLD-P14: add `baselinedocs-adr`

Opened 2026-10-05. BLD-D44 carries the reasoning.

Acceptance criteria:

- `baselinedocs-adr` is a user entrypoint with `allow_implicit_invocation: false`, ships `report-style.md`, and ships no `pack-contract.md`
- `references/template.md` and `references/process.md` are byte-identical to the aws-adr originals
- the suite stays green

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | green. The pass count is not recorded |
| Template copies | `template.md` and `process.md`, `cmp` clean against `~/.agents/skills/aws-adr/references/`, checksums in BLD-D44 |
| Mutation check | renaming `## Compliance` in the copied template failed the heading test, then restored from the original |
| Dash test | the verbatim copy contains no en or em dash and passes `test_no_typographic_dashes` |
| Selection by a host | not observed. The skill has not been run against a real pack entry |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `baselinedocs-adr/` | new skill folder |
| `tests/test_skill_metadata.py` | `ENTRYPOINTS` gains `baselinedocs-adr` |
| `tests/test_references.py` | `test_adr_template_carries_the_aws_headings_and_no_pack_pointer` |
| `baselinedocs.hallucination.md` | BLD-D44 and its index row |

The plan named a second test, that `SKILL.md` carries no path into a pack. It was not written: `SKILL.md` has to name `docs/baseline` in order to forbid it, so the test would fail on the rule it checks. The template copy is tested instead.

## BLD-P15: research a skill version in the frontmatter

Opened 2026-10-05. Research only. BLD-Q6 carries the findings, the recommended mechanism, and the rejected options. No frontmatter key, script, or test was added.

### Checkpoint: complete

| Item | Result |
|---|---|
| Deliverable | BLD-Q6 and its index row |
| Verified first-hand | repository state only: no hook, no `.pre-commit-config.yaml`, CI read-only |
| Not verified first-hand | the Agent Skills specification and the installer's update mechanism, read through web search summaries |
| Open | closed in BLD-P16: the user chose a release-time stamp and the top-level `version:` key |

## BLD-P16: stamp one release version into every `SKILL.md`

Opened and closed 2026-10-05. Settles BLD-Q6 as BLD-D45: a pushed `vMAJOR.MINOR.PATCH` tag makes a workflow stamp the version into every skill on `main`.

### Checkpoint: complete, workflow unobserved

| Item | Result |
|---|---|
| Stamp script | `scripts/stamp_version.py`, stdlib: replaces or inserts `version: "X.Y.Z"` as the last frontmatter line, keeps line endings, idempotent, rejects a tag that is not semver |
| Initial value | every skill carries `version: "0.0.0"` until the first tag |
| Test | `tests/test_version.py`: a semver string per skill, one shared value, stamp insert, replace, CRLF, and rejection cases; a mutation to one skill failed it as intended |
| Workflow | `.github/workflows/release.yml`, `contents: write`, on tag `v[0-9]+.[0-9]+.[0-9]+`; stamps `main`, runs the suite, pushes one commit |
| Suite | full suite green |
| Not observed | the workflow has never run: the push to `main` by the bot, the pytest step on a stamped tree, and the action tags are unverified |
| Not verified first-hand | the Agent Skills specification and any installer's treatment of a top-level `version:` |

## BLD-P17: add `bldh.sh`, a mechanical structure check

Opened and closed 2026-10-05. Records BLD-D46 after five mistakes in an operate session elsewhere, each one scan away from being caught.

### Checkpoint: complete, CI matrix unobserved

| Item | Result |
|---|---|
| Tool | `contract/bldh.sh`: `outline`, `find`, `next-id`, `check`; POSIX sh and awk, read-only, git read-only |
| Copies | `scripts/bldh.sh` in every pack-writing skill, `baselinedocs-onboard`, `baselinedocs-audit-claims`, `baselinedocs-audit-drift` |
| Contract | `Editing a pack` added; packaged copies re-synced |
| Gates | writer gate and report gate in each `SKILL.md`, pinned; `baselinedocs-save` workflow gains a check step |
| Test | `tests/test_bldh.py`: clean pack, CRLF pack, one case per FAIL and WARN rule, the duplicate open-question identifier reproduced, `next-id` counting a closed question cited only in prose, dogfood `check docs/baseline` with no FAIL |
| Dogfood | `next-id docs/baseline/baselinedocs D` returned BLD-D46 before this entry was written, and the next number after it |
| Suite | full suite green on Windows with Git for Windows sh and gawk |
| Not observed | mawk on Ubuntu and BWK awk on macOS: `.github/workflows/tests.yml` now runs all three OS and has not run |

## BLD-P18: act on the Atlantic use report of `bldh.sh`

Opened and closed 2026-10-07. Records BLD-D47 after a use report from another repository listed ten defects and frictions; the work ran in three steps, committed as `3766111` and `54522ef`.

### Checkpoint: complete, CI matrix unobserved

| Item | Result |
|---|---|
| Tool | `next-id` on an empty pack, `check .` from inside a pack, `directory-mismatch` as WARN, bold-label lines not counted as a hard wrap, `close-plan`, `identifier-gap` |
| Contract | `Entry index` gains the level-3 decision rule and the `Closes` rule; 14 packaged copies re-synced |
| Gates | 14 `SKILL.md` files call `<skill-dir>/scripts/bldh.sh`; `sync-decisions` and `save` gain the `close-plan` instruction; pinned in `tests/test_references.py` |
| Test | `tests/test_bldh.py` gains empty pack, folder title, `check .`, bold labels, `Closes` reservation, `identifier-gap` and `close-plan`; 360 passed on Windows with Git for Windows sh and gawk |
| Dogfood | `check docs/baseline` printed 0 FAIL before this phase's pack edits |
| Not done | `code_ref` naming the inspected repository, BLD-Q7; heading and index examples in the contract were not added |
| Not observed | mawk and BWK awk; any host other than Claude Code supplying the skill folder for `<skill-dir>`; a real `close-plan` run in the field |

## BLD-P19: add `commit-composer` and `commit-composer-max`

Opened and closed 2026-10-07. BLD-D48 carries the reasoning, the rejected options, and what the first runs changed.

Acceptance criteria:

- both skills are user entrypoints outside the `baselinedocs-*` naming, each shipping byte-identical copies of the two canonical files and no pack contract, report style, or `bldh.sh`
- the kit lists units, emits a patch for a subset that `git apply --cached --unidiff-zero` accepts, scans the staged diff without printing a value, and lints a message
- a subset patch places a pure insertion correctly when an earlier hunk is skipped
- the suite stays green, `test_no_typographic_dashes` included

### Checkpoint: complete, host selection unobserved

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` green. The pass count is not recorded |
| Mutation checks | reusing the full-diff new-side start failed 3 tests, among them the pure-insertion case; dropping only the accumulated offset failed none, which showed the first mutation was aimed at the wrong line and led to the second |
| Subagent runs | one per skill on a scratch repo with one pack, two projects and a file holding a fix and a feature: 4 commits each in the right groups, tree clean afterward, no trailer, `lint` and `scan` clean |
| Friction fixed | project rule for a pack that claims no path, an `OK` line on a pass, the HEAD id beside the tree id, no commit cited by position, temp files outside the repository, a table of commit types |
| Installer | `npx skills add . --list` found both skills beside the family |
| Not observed | a host selecting either skill from a user request; mawk and BWK awk; `.github/workflows/tests.yml` on three operating systems; a run on a repository with several packs |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `contract/commit-convention.md`, `contract/commitkit.sh` | new canonical files |
| `commit-composer/`, `commit-composer-max/` | new skill folders, each with `SKILL.md`, `agents/openai.yaml`, `references/commit-convention.md`, `scripts/commitkit.sh` |
| `tests/test_commit_skills.py`, `tests/test_commitkit.py`, `tests/helpers.py` | new tests; `commit_skill_dirs()` |
| `AGENTS.md` | new section `The commit skills` |
| `README.md` | new section `Commit Skills` |
| `baselinedocs.hallucination.md`, `baselinedocs.introduction.md` | BLD-D48 and its index row; one current-truth row |

## BLD-P20: add `baselinedocs-self-upgrade`

Opened and closed 2026-10-09. BLD-D49 carries the reasoning, the rejected options, and what was measured on this machine.

Acceptance criteria:

- a user entrypoint named `baselinedocs-self-upgrade` upgrades the installed skills and never a pack, shipping `report-style.md`, no `pack-contract.md`, and no `bldh.sh`
- `upgradekit.sh` lists every installed `baselinedocs-*` skill under a home directory at both depths, reads the version from the frontmatter only, compares numerically, never writes, and exits 1 only when a skill is behind or unparsable
- the skill asks for confirmation before any write and never writes through a link or junction
- the suite stays green, `test_no_typographic_dashes` included

### Checkpoint: complete, upgrade path unobserved

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` green after the last edit to the skill and tests. The pass count is not recorded |
| Real run | `inventory` and `compare` against this machine: 190 installs; `compare 3.1.0` marked the 17 `.gemini/config/skills` copies unparsable (no `version:`) and exited 1; `compare 9.9.9` marked all 190 behind |
| Found by the run | three agent folders (`.config/devin`, `.config/goose`, `.gemini/skills`) that no list written beforehand held; a version-less real copy that `npx` cannot reach |
| Not observed | `npx skills update -g -y` and the clone fallback against a real install; a host selecting the skill from a plain request; mawk and BWK awk; `.github/workflows/tests.yml` on three operating systems; a symbolic link row (the test skips on this host) |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `baselinedocs-self-upgrade/` | new skill: `SKILL.md`, `agents/openai.yaml`, `references/report-style.md`, `scripts/upgradekit.sh` |
| `tests/test_upgradekit.py`, `tests/test_conventions.py`, `tests/test_skill_metadata.py` | new test file; `OWN_SCRIPTS` allow-list; `ENTRYPOINTS` entry |
| `baselinedocs-help/references/guide.md`, `README.md`, `AGENTS.md` | a guide row and a trap; a table row, a note and the scripts line; new section `The self-upgrade skill` |
| `baselinedocs.hallucination.md`, `baselinedocs.introduction.md`, `baseline-gateway.index.md` | BLD-D49 and its index row; one current-truth row; the checkpoint cell |

## BLD-P21: redesign the README around rendered illustrations

Opened and closed 2026-10-10 by the user's request to improve how a visitor reads `README.md`. BLD-D50 carries the reasoning, the rejected options, and the accepted costs.

Acceptance criteria:

- `README.md` is restructured so the problem, the pack, the workflow, and five scenarios are each a picture, with the existing text kept or relocated and none dropped
- every new image ships as a light and a dark WebP, selected by `<picture>`, each under about 300 KB, with `alt` text carrying the content
- every image is rendered from an HTML source under `assets/source/` whose header states the procedure
- `banner.png` and `assets/source/banner.html` unchanged
- the suite stays green, `test_no_typographic_dashes` and the identifier-resolution test in `tests/test_packs.py` included

### Checkpoint: complete, GitHub render unobserved

| Item | Result |
|---|---|
| Images | 17 illustrations, 34 WebP, 3.7 MB in total, lossless, none above 300 KB |
| Viewed after rendering | problem, workflow, pack-anatomy, family-map, multi-pack and daily-guide-card in both themes; scenario-start and scenario-pressure in light, scenario-initiative, scenario-adopt and scenario-adr in one theme each; nav-guide dark. Not viewed: the other scenario variants and the other 11 navigation buttons, rendered from the same sources and tokens |
| Layout fixes found by viewing | workflow: the new-thread box touched the adr box; scenario-pressure: the brief card text overflowed its card; each strip had spare height |
| Test added | `tests/test_readme_assets.py`: one `data-skill` case per `baselinedocs-*` skill |
| Failure found by the suite | `tests/test_packs.py` failed twice: the `alt` text of `pack-anatomy` cited an example identifier that names no heading. Removed from the README |
| Suite | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` green after the last edit to the pack documents. The pass count is not recorded. `bldh.sh check docs/baseline`: 0 FAIL |
| Not observed | `<picture>` dark selection and WebP rendering on github.com, the navigation anchors, and any viewer other than github.com |
| Commit | uncommitted. The new files appeared staged (`git status` showed `A`) although this session ran no `git add`; the cause was not investigated |

Changes:

| File | Change |
|---|---|
| `README.md` | rewritten: 17 images, `<details>` for the agent-selected table, the commit table and the directory layout, a `Reference` group; the trap table and one sentence naming branches A and B repaired |
| `assets/source/` | new: `shared.css`, `shared.js`, `finish.py`, `nav.html`, `problem.html`, `daily-guide-card.html`, `pack-anatomy.html`, `workflow.html`, `scenarios.html`, `family-map.html`, `multi-pack.html` |
| `assets/*.webp` | new: 34 files |
| `tests/test_readme_assets.py` | new |
| `baselinedocs.hallucination.md` | BLD-D50 and its index row; BLD-D9 row and an amendment line |
| `baselinedocs.introduction.md`, `baselinedocs.roadmap.md` | one current-truth row; one design-area row; this phase and the next action |

## BLD-P22: redraw the `onboard` report as visuals

Opened and closed 2026-10-18 by the user's requirement for `baselinedocs-onboard`. BLD-D51 carries the reasoning, the rejected options, and the accepted costs.

Acceptance criteria:

- `Output` has no file record and no `Unresolved references` section, and the references are still noted and surfaced as one line
- what waits on the user is the first thing shown, then progress, then the project introduction
- progress is counts of recorded statuses only, with a fixed chip table
- `Next actions` keeps every instruction of the pack's recorded next action
- the suite stays green, `test_no_typographic_dashes` included

### Checkpoint: complete, host render unobserved

| Item | Result |
|---|---|
| Verification gate | see the Suite row |
| Files changed | `baselinedocs-onboard/SKILL.md`; this pack |
| Suite | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` and `bldh.sh check docs/baseline`, run after the last edit |
| Not observed | terminal width of the chips and box characters on a host other than this one; the HTML page; selection by a host |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `baselinedocs-onboard/SKILL.md` | `Output` rewritten to six sections; steps 4, 9 and 10 and four Reading Rules reworded; version line untouched |
| `baselinedocs.hallucination.md` | BLD-D51 and its index row; amendment lines under BLD-D15, BLD-D17 and BLD-D34; three index statuses |
| `baselinedocs.roadmap.md`, `baselinedocs.introduction.md` | this phase; a design-area row; one current-truth row |

## BLD-P23: move the commit skills to their own repository

Opened and closed 2026-10-20 by the user's decision. BLD-D53 carries the reasoning and the rejected options.

Acceptance criteria:

- no commit skill, canonical asset or test remains here, and no file outside `docs/baseline/` names them
- the new repository holds the history of the moved paths and a green suite
- the suite here stays green, `test_no_typographic_dashes` and the identifier-resolution test included

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` here and in the new repository, run after the last edit |
| Images | `assets/family-map.webp` and `assets/family-map-dark.webp` re-shot from `assets/source/family-map.html` at 2400x1300 and viewed in both themes; the right-hand column ends higher than the left |
| Commit | uncommitted, in both repositories |

Changes:

| File | Change |
|---|---|
| `commit-composer/`, `commit-composer-max/`, `contract/commit-*`, `tests/test_commit*.py` | removed |
| `tests/helpers.py`, `AGENTS.md`, `README.md`, `assets/source/family-map.html`, `docs/onboarding/baselinedocs-daily-workflow.html` | commit-skill content removed |
| `baselinedocs.hallucination.md`, `baselinedocs.introduction.md`, `baselinedocs.roadmap.md` | BLD-D53 and its row; BLD-D48 row and a moved line; one current-truth row; one design-area row; this phase |

## BLD-P24: act on a use report of the callout skill and `bldh.sh`

Opened and closed 2026-10-28. BLD-D56 and BLD-D57 carry the reasoning and the rejected options.

Acceptance criteria:

- `check`, `next-id`, `find` and `close-plan` list a pack whose files are named `introduction.md`, `roadmap.md` and so on, and report `filename-mismatch` as a WARN
- a bare-named file without `baseline_schema` is not treated as a pack document
- `baselinedocs-callout` states how a group reaches a pack in another repository, and retiring it removes the back-pointer
- the suite stays green, `test_no_typographic_dashes` included

### Checkpoint: complete, CI matrix unobserved

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` and `bldh.sh check docs/baseline`, run after the last edit |
| Mutation check | the three new cases failed against the previous `bldh.sh`, then the new file was restored |
| Not observed | mawk and BWK awk on `bare_baseline`; a host selecting the callout skill for a cross-repository group; the back-pointer written in a real second repository |
| Commit | uncommitted |

Changes:

| File | Change |
|---|---|
| `baseline-core/scripts/bldh.sh` | `bare_baseline`, bare names in `list_files`, `fdoc` from a bare name, `filename-mismatch` WARN for a bare name |
| `tests/test_bldh.py` | `write_bare_pack`, three cases, `edit` accepts an empty pack name |
| `baselinedocs-callout/SKILL.md` | new section `A group across two repositories`; retiring step 3 |
| `baselinedocs.hallucination.md`, `baselinedocs.roadmap.md` | BLD-D56, BLD-D57 and their rows; amendment lines under BLD-D38 and BLD-D46; this phase and two design-area rows |

## BLD-P25: let a pack element name its work ticket

Opened and closed 2026-10-29. BLD-D58 carries the reasoning and the rejected options.

Acceptance criteria:

- the contract defines one tracker-neutral ticket line, its task suffix and its inheritance, and keeps tickets out of frontmatter
- `check` accepts `[key](url)` and bare keys, WARNs on any other form, and a key shaped like a pack identifier on that line moves neither `next-id` nor `unresolved-citation`
- the skills that write, report or anonymize a pack say what they do with the line
- the suite stays green, `test_no_typographic_dashes` included

### Checkpoint: complete, no real pack carries a ticket line yet

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` and `bldh.sh check docs/baseline`, run after the last edit |
| Mutation check | with the `**Ticket:**` branch disabled both new cases failed, then the tool was restored and the suite passed: 513 passed, 2 skipped |
| Field check | a ticket line added to a copy of a real role-named pack raised no new WARN |
| Not observed | mawk and BWK awk on `ticketline`; a host writing or reporting the line |

Changes:

| File | Change |
|---|---|
| `baseline-core/references/pack-contract.md` | new section `Work tickets` |
| `baseline-core/references/report-style.md` | a ticket key is glossed with its subject; its URL goes under the table |
| `baseline-core/scripts/bldh.sh` | `ticketok`, `ticketline`, `ticket-format` WARN, identifier matching skipped on the line |
| `tests/test_bldh.py` | `ticket-format` WARN case; a valid line with a key shaped like a pack identifier |
| `baselinedocs-init`, `-save`, `-run`, `-brief`, `-onboard`, `-callout` `SKILL.md` | write, carry or report the line |
| `baseline-academic-core/references/academic-contract.md` | ticket lines dropped from a shared lesson |
| `baselinedocs-help/references/guide.md` | one sentence on the line |
| `baselinedocs.hallucination.md`, `baselinedocs.roadmap.md` | BLD-D58 and its row; this phase and one design-area row |

## BLD-P26: cowork contract and schema 3.0

Status: complete. BLD-D59 and BLD-D60 carry the reasoning.

Acceptance criteria:

- `baseline-core/references/cowork-contract.md` holds roles, write regions by document role, bounded identifier ranges, entry placement, the `**Ticket:**` then `**Owner:**` label block, the write gate, the journal form, the reader rule, and the git rules
- `pack-contract.md` shows `baseline_schema: "3.0"`, the `cowork` document value, and one gate sentence naming `cowork-contract.md`
- both files' heading lists are produced after the edit and none is lost

### Checkpoint: complete

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 513 passed, 2 skipped |
| Headings | 14 in `pack-contract.md`, none lost; 10 in `cowork-contract.md`, listed after the edit |
| Changed files | `baseline-core/references/cowork-contract.md` (new, 114 lines); `baseline-core/references/pack-contract.md` (schema `3.0`, `cowork` document value, a `2.0` upgrade paragraph, one conditional-document bullet carrying the gate sentence) |
| Design change | a phase's ranges are one per author for every kind, not separate decision and question ranges; the phase-owner table of the source skill is dropped because `**Owner:**` under the phase heading is the single record |
| Unresolved risk | `bldh.sh` still FAILs `baseline_schema` other than `2.0` until BLD-P27, so a pack written from the new contract template fails `check` meanwhile |

## BLD-P27: `bldh.sh` understands co-work

Status: complete.

Acceptance criteria:

- `2.0` draws WARN `schema-outdated`, `3.0` passes, `document: cowork` and the config and journal filenames are accepted
- `## Open questions - <Name>` and `## Closed decisions - <Name>` match by prefix; `next-id <dir> <KIND> --author <handle>` allocates inside the author's range; `identifier-gap` skips gaps between ranges
- FAIL on overlapping ranges, an identifier outside every range, a handle equal to a document name; WARN on a phase without `**Owner:**`; a reminder line on a co-worked pack
- one case per rule in `tests/test_bldh.py`, each failing against the previous tool

### Checkpoint: complete, mawk and BWK awk unobserved

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 534 passed, 2 skipped |
| Mutation check | with the previous `bldh.sh` restored, 17 of the 22 selected cases failed; the other 5 assert a refusal or FAIL the previous tool also gives |
| Changed files | `baseline-core/scripts/bldh.sh`; `tests/test_bldh.py` (21 new cases, helper packs now schema `3.0`) |
| New rules | FAIL `range-format`, `range-unknown-author`, `range-missing`, `range-overlap`, `owner-count`, `identifier-out-of-range`, `cowork-handle`, `duplicate-author`; WARN `schema-outdated` (once per pack), `phase-without-owner`, `owner-not-author`, `journal-unknown-author`; `NOTE` line per co-worked pack, not counted as a finding |
| Behaviour | `next-id --author <handle>` allocates inside that author's range; a bare `next-id` on a co-worked pack exits 2; `identifier-gap` is computed per range; `## Open questions - <Name>` is the open-questions group |
| Not observed | mawk and BWK awk; the awk program contains a single-quote rule (no apostrophe inside it), which broke the first run |
| Unresolved risk | the repository's own packs are `2.0` and draw `schema-outdated`; upgrading them waits on the user's consent |

## BLD-P28: the `baselinedocs-cowork` skill

Status: complete.

Acceptance criteria:

- `SKILL.md` covers enable, assign, fold, disable, chosen from pack state and the request; `agents/openai.yaml` sets `allow_implicit_invocation: false`
- `references/config-template.md` and `references/journal-template.md`; gates for `<core-dir>`, both contracts, report style and `bldh.sh`
- the test sets name the skill and the suite is green

### Checkpoint: complete, no host has selected the skill

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 554 passed, 2 skipped |
| Changed files | `baselinedocs-cowork/` (`SKILL.md`, `agents/openai.yaml`, `references/config-template.md`, `references/journal-template.md`); `tests/test_references.py` (`WRITER_SKILLS`, `CORE_ASSETS`, a co-work gate test); `tests/test_skill_metadata.py` (`ENTRYPOINTS`); `AGENTS.md` (writer count 11 to 12) |
| Moved up from BLD-P29 | a row in `baselinedocs-help/references/guide.md`, a row in the `README.md` entrypoint table and a `data-skill` chip in `assets/source/family-map.html`, because `test_help_guide_names_every_skill` and `test_family_map_names_every_skill` fail without them |
| Design | one entrypoint with four modes, `enable`, `assign`, `fold`, `disable`, chosen from pack state and the request; enabling a `2.0` pack asks whether its documents move to `3.0`, and declining leaves only the new cowork files on `3.0` |
| Not observed | a host selecting the skill; a real enable on a pack |

## BLD-P29: wire co-work into the family

Status: complete.

Acceptance criteria:

- `save` writes a co-author's journal, `run` checks the phase owner, `onboard` reports ownership, `load` reads the config, `recall` re-reads `cowork-contract.md`
- `academic-contract.md` drops handles and emails from a shared lesson
- `AGENTS.md` shared-core section names `cowork-contract.md`; `README.md` prose and the `family-map` alt text name the skill; `family-map` re-shot in both themes (the guide row, the README table row and the chip landed in BLD-P28)
- the suite is green

### Checkpoint: complete, host render of the README unobserved

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 554 passed, 2 skipped |
| Skills wired | `save` writes the co-author journal and allocates with `--author`; `run` executes only a phase the current author owns; `onboard` reports the author's phases, range and pending folds; `load` resolves the author silently; `recall` re-reads `cowork-contract.md` when the interrupted pack is co-worked. `brief` is not wired: it reads no journal and carries no contract gate, so the contract's reader rule now names `load` and `onboard` only |
| Other writers | no per-skill edit: the conditional-document bullet in `pack-contract.md`, which every writer reads, sends them to the co-work contract |
| Docs | `AGENTS.md` shared-core section names `cowork-contract.md` as a conditionally read asset; `academic-contract.md` drops handles, emails, owner lines and ranges from a lesson; `README.md` alt text and a `cowork` bullet |
| Images | `family-map.webp` and `family-map-dark.webp` re-shot from `assets/source/family-map.html` with headless Chrome, finished with `finish.py`, viewed in both themes. The item height went from 650 to 700 CSS px (image 2400x1400) because the added row overflowed it; the files are 311 KB and 325 KB, a little above the 300 KB aim |
| Not observed | the `<picture>` selection on github.com; a host running any wired skill on a co-worked pack |

## BLD-P30: field test and cleanup

Status: field test complete; three criteria wait on the user.

Acceptance criteria:

- two clones with two git emails write one scratch pack in parallel and push to one branch; merges without conflict and `check` FAIL and WARN counts recorded
- one `2.0` pack upgraded to `3.0` after the user's consent
- the family reinstalled, the Atlantic copy deleted, the Terraform slice rule written into the Atlantic pack
- BLD-Q8 answered before the release (BLD-D71, `v4.0.0`)

### Checkpoint: field test complete, three criteria wait on the user

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q` and `bldh.sh check docs/baseline`, run after the last edit |
| Field test, plain | two clones, `alice@example.com` and `bob@example.com`, one local bare remote, one branch: each added a decision, a question, a phase line and a journal entry in their own regions; `git pull --rebase` merged with no conflict; `check` 0 FAIL, 0 WARN on both sides and after the merge; `next-id --author` gave decision number 4 to the owner and 201 to the co-author |
| Field test, adjacent | owner and co-author appended index rows after the same last row: rebase stopped on a conflict at the index tail while `check` printed 0 FAIL on the conflicted file |
| Fixes from the test | a co-author's index rows live in their own table under `### <Name>` inside `## Entry index` (`cowork-contract.md`, `baselinedocs-cowork` enable step 7); `check` FAILs `merge-conflict-marker`; two cases in `tests/test_bldh.py`; the adjacent scenario then merged clean |
| Revision of BLD-P27 | the conflict-marker rule and the per-author table case belong to the tool phase and are recorded here because the field test found them |
| Not observed | a hosted remote and two machines; mawk and BWK awk; a host running `baselinedocs-cowork` on a real pack |
| Not done, needs the user | a `2.0` pack upgraded to `3.0` (the user decides which and when); the family reinstalled on this machine (it rewrites every agent's skills, this session's own among them); the Atlantic copy deleted and the Terraform slice rule written into an Atlantic pack (that repository's pack, ticket line and commit rules apply; the copy goes only after the reinstall) |
| Open | none. BLD-Q8 closed by BLD-D71: release `v4.0.0` |

## BLD-P31: core skills load their rules, `recall` merged into `baseline-core`

Status: complete. BLD-D61 and `skill-consolidation` SC-D23 carry the reasoning.

Acceptance criteria:

- `baseline-core/SKILL.md` reads `references/pack-contract.md` and `references/report-style.md` in full, `references/cowork-contract.md` on a co-worked pack, gives the absolute path of `scripts/bldh.sh` with the `check` and `next-id` rule for the session, names an interrupted skill after a compaction, replies "Sẵn sàng." / "Ready."; selected inside a running skill, that skill continues; its description carries the load and recall vocabulary
- `baseline-academic-core/SKILL.md` does the same with `references/academic-contract.md` plus the two `baseline-core` files through `<core-dir>`
- both `agents/openai.yaml` set `allow_implicit_invocation: true` and display names `Baseline Docs: Core` and `Baseline Docs: Academic Core`
- `baselinedocs-recall/` deleted; no file outside the packs names it except as history
- `tests/test_skill_metadata.py` and `tests/test_references.py` pin the loader sentences and the new policy; `RECALL_SKILLS` gone
- `AGENTS.md`, `README.md`, `baselinedocs-help/references/guide.md`, `assets/source/family-map.html` with both images re-shot, `index.html` and `docs/onboarding/baselinedocs-daily-workflow.html` name `baseline-core` where they named `recall`
- `introduction` and `sourcecode` of this pack and of `skill-consolidation` stop listing `recall` as a current skill
- the suite is green and `bldh.sh check docs/baseline` prints no FAIL

### Checkpoint: complete, no host has selected either loader

| Item | Result |
|---|---|
| Verification gate | `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 541 passed, 2 skipped; `bldh.sh check docs/baseline`: 0 FAIL |
| Skills | `baseline-core/SKILL.md` and `baseline-academic-core/SKILL.md` rewritten as loaders; both `agents/openai.yaml` set `true` and drop `Internal`; `baselinedocs-recall/` deleted |
| Tests | `test_core_skills_are_selectable_rule_loaders` replaces `test_core_skills_are_not_workflows`; `test_core_skills_load_their_rules_in_full` pins the loader sentences; `RECALL_SKILLS`, both recall gates and `DISPLAY_NAME_EXCEPTIONS` removed |
| Docs | `AGENTS.md` shared-core, pack-contract, academic-core and conventions sections; `README.md` table row, prose and image alt text; `guide.md` two rows; `index.html` and the onboarding page name `baseline-core` where they named `recall` |
| Images | `family-map` chip `recall` replaced by `baseline-core`, group renamed `Knowledge and rules`; both themes re-shot with headless Chrome through Playwright at CSS scale (2400x1400), finished with `finish.py`, viewed; 220 KB and 215 KB |
| Packs | `introduction` of this pack: entrypoints row gains `cowork` and `academic-compose`, schema row says `3.0`, both core rows name the loader; `sourcecode` of both packs and `introduction` of `skill-consolidation` stop listing `recall` as current |
| Not observed | a host selecting `baseline-core` or `baseline-academic-core` on its own; a machine upgraded in place, where the old `baselinedocs-recall` folder stays (BLD-D61 accepted cost) |
| Unresolved risk | `skill-consolidation.sourcecode.md` still describes per-skill contract copies, removed by BLD-D54 before this phase; a `sync-codebase` run owns that drift |

## BLD-P32: smart loading across indexes, entry scope for an oversized journal

Status: complete. BLD-D65 carries the reasoning.

Acceptance criteria:

- `baselinedocs-load/SKILL.md` separates direct mode (named packs, one-word reply) from smart mode (smartloading or dynamic loading said, or only index files given), accepts several indexes including ones in other repositories, routes on a quoted index sentence tied to the task, and prints the manifest table after the word in smart mode only; its description carries the smartloading vocabulary and stays within 1024 characters
- `baselinedocs-onboard/SKILL.md` takes the same task routing, several indexes and entry scope, and its `Not read:` caveat names unloaded packs and unpicked journal entries
- both skills state the size-gate narrowing order and the entry-scope rule: index in full, entries picked by row, amended or reversed entries added, each picked entry read whole, located with `bldh.sh outline`
- neither shipped `SKILL.md` names a decision identifier or a pack path of this repository
- `LOAD_GATE`, `READ_GATE` and `CORE_SENTENCE` still hold; the suite is green and `bldh.sh check docs/baseline` prints no FAIL

Evidence, 2026-11-06: `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 460 passed, 2 skipped; `bldh.sh check docs/baseline`: 0 FAIL, 10 WARN, none from this phase. Not observed: a host selecting smart mode on a real pair of indexes.

## BLD-P33: `Rejected` and `What breaks` written from the thread's evidence only

Status: complete. BLD-D69 carries the reasoning.

Acceptance criteria:

- `pack-contract.md` requires only Decision and Why; a `Rejected` line only for an alternative the thread held, none otherwise; `the user chose <X>` when no reason was given; `What breaks` dropped when it restates the Decision or Why (BLD-D69)
- existing entries unchanged
- the suite is green and `bldh.sh check docs/baseline` prints no FAIL

Evidence, 2026-12-06: `baseline-core/references/pack-contract.md` `Required documents` and `Register` edited; `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 462 passed, 2 skipped; `bldh.sh check docs/baseline --quiet-known`: 0 FAIL, 10 WARN, none from this phase. Not observed: a writer skill run under the new rule.

## BLD-P34: `baselinedocs-migrate` and the semver schema revision

Status: complete. BLD-D70 carries the reasoning.

Acceptance criteria:

- `baselinedocs-migrate/SKILL.md` reads the catalogue, plans by feature, applies `apply` rows and approved `ask` rows only after approval, never a `keep` row, and bumps `baseline_schema` last
- `baseline-core/references/pack-revisions.md` lists every revision with detector, kind and migration; current `3.1.0`
- `bldh.sh` compares `baseline_schema` by semver; one test pins the five places that state the current revision
- `AGENTS.md` states the bump levels; `WRITER_SKILLS`, the writer count, the help guide, the README and `family-map.html` name the skill

Evidence, 2026-12-06: `uvx --from "pytest>=8,<10" --with pyyaml pytest tests/ -q`: 483 passed, 2 skipped; the pin test failed when one cowork template was set to `3.0.0`, then passed restored; `bldh.sh check docs/baseline --quiet-known`: 0 FAIL, 10 WARN, none from this phase. `family-map` re-shot in both themes with headless Chrome through Playwright and finished with `finish.py`, viewed: the item grew from 700 to 740 CSS px (2400x1480) and the name column from 150 to 190 px so `academic-compose` no longer wraps; 228 KB and 227 KB. Not observed: a host running the skill on a real pack; this repository's `2.0` packs are its first candidates.

## Risks

| Risk | Detail |
|---|---|
| `AGENTS.md` points four times at a file that is being retired | BLD-D27 made this pack canonical and scheduled `DESIGN.md` for deletion, so `AGENTS.md` is already wrong where it tells a contributor to record decisions in `DESIGN.md`. The file is still on disk, so nothing is broken yet, but a contributor reading `AGENTS.md` today would write a new decision into the file being deleted. The rewire is the next action below |
| `skill-consolidation` records its own state as uncommitted | Closed in BLD-P11. Its roadmap stated that SC-P9 through SC-P14 were uncommitted; they are committed at `959617b`, `b857216`, and `0cb913f`. `baselinedocs-sync-codebase` repaired that pack's roadmap, introduction, and sourcecode against the code, since it owns a pack that has fallen behind it |
| Installed skills are behind this repository | Widened again 2026-09-11 by BLD-P8, 2026-09-16 by BLD-P9, 2026-10-02 by BLD-P10, 2026-10-05 by BLD-P12, BLD-P13, and BLD-P14, 2026-10-07 by BLD-P18 and BLD-P19, and 2026-10-09 by BLD-P20, on top of the gap BLD-P7 reopened. An installed skill reads its own packaged copy, so any given machine's global install drifts from this repository from its next edit onward, and whether a particular machine is current is machine-specific state this pack does not track. Reinstalling from this local clone is the standing remedy, not a one-time phase: `npx skills remove -g -s <every skill name>` then `npx skills add . -g -a '*' -s <every skill name>`, run again whenever a machine's copy needs to catch up |
| A reference written before 2026-08-28 names an identifier that no longer exists | BLD-D30 renamed every identifier in both packs to carry a pack prefix. Anything citing a bare `D16` or `P8`, in a commit message or an earlier thread, now resolves to nothing. That is the intended failure mode, chosen over a bare number that resolves silently to the wrong entry, but it is a real cost to anyone holding an old reference |
| Nothing about the skill family itself is deferred | The rename sweep and the finished-pack marker were closed rather than postponed, in `skill-consolidation` SC-D13 and SC-D14. The only deferred item in this pack, BLD-Q1, is blocked on a platform capability |

## Next action

On any machine whose global install has not picked up BLD-P6's through BLD-P14's changes, reinstall the family from a local clone of this repository, the same mechanical step BLD-P3 and BLD-P5 both closed out with: the widened `contract/report-style.md` and its re-synced packaged copies, the rewritten `baselinedocs-onboard/SKILL.md`, the widened `contract/pack-contract.md` and its re-synced packaged copies, the removal of `baselinedocs-setup-hooks`, the addition of `baselinedocs-load`, `baselinedocs-recall`, `baselinedocs-help`, and `baselinedocs-adr`, and the contract's mandatory entry index (BLD-P12). After that, check BLD-P10's open item: run `/compact` mid pack work and confirm the agent selects `baseline-core`, which absorbed `baselinedocs-recall` in BLD-P31, before its next pack write. This is per-machine state, not a repository-wide fact this pack tracks, so no phase records when a given machine last ran it.

After BLD-P11, push and confirm the first GitHub Actions run is green: the workflow has never run, and its two action tags are unverified and not pinned to a commit.

Separately, and explicitly deferred by the user rather than scheduled: rewriting `baselinedocs.hallucination.md`'s and `skill-consolidation.hallucination.md`'s existing entries under BLD-D36's compact register is its own piece of work, not a follow-on to this phase.

One open question is new: BLD-Q5 asks who, if anyone, now checks a pack for misfiled content, since `onboard`'s placement check was deleted along with the output section that reported it. Nothing else in the pack is waiting on a user decision.

One older open question remains in this pack: BLD-Q1 waits on a portable hidden-skill mechanism that no installer provides. `skill-consolidation` still carries SC-Q6, SC-Q7, and SC-Q8, and SC-Q6 is the one this pack touched: BLD-D30 settled its uniqueness clause and left the rest of it open.

BLD-Q6 is closed by BLD-D45 and no longer waits on the user. To cut the first release, push the commit to `main`, then push the tag, for example `v1.0.0`, and `git pull` once the workflow's `release: vX.Y.Z` commit lands, since local `main` is then behind. Confirm the first `release.yml` run succeeded: it has never run, and its bot push to `main` is unobserved.

BLD-P17 added `bldh.sh`: push and confirm the three-OS test matrix is green, since mawk and BWK awk have not run it. Reinstall the family on any machine that should pick up the tool and the new contract section.

BLD-P18 changed the tool, the contract and 14 gate sentences: reinstall again, because an installed skill still calls `sh scripts/bldh.sh` and carries the old tool. BLD-Q7 (`code_ref` naming the inspected repository) waits on the user and needs its own schema decision. Nothing else in BLD-P18 waits on the user.

BLD-P19 added the commit skills and BLD-P23 moved them to the `commit-composer` repository, which now owns their open items. Nothing in BLD-P23 waits on a user decision.

BLD-P21 rebuilt the README around images. After the user pushes, open the repository page on github.com in the light and the dark theme and confirm: `<picture>` picks the matching WebP, the navigation buttons jump to their sections, the Daily Guide card opens the guide, and the text in each image is readable at desktop and phone width. Whenever a skill is added or renamed, add its chip to `assets/source/family-map.html`, then re-shoot `family-map` in both themes by the procedure in that file's header. Nothing in BLD-P21 waits on a user decision.

BLD-P22 redrew the `onboard` report. Run `baselinedocs-onboard` on a real pack in the terminal you use and confirm the chips, the bar and the card line up; if a character is cut or misaligned, the chip table is the thing to change. Reinstall the family on any machine that should pick it up. Nothing in BLD-P22 waits on a user decision.

BLD-P24 changed `baseline-core/scripts/bldh.sh` and `baselinedocs-callout`: reinstall on any machine that should pick them up, then run `check` on `atlantic-ingress` and `solace-broker-core` to confirm the WARN replaces `no baseline documents`. Nothing in BLD-P24 waits on a user decision.

BLD-P25 added the work ticket line. Reinstall on any machine that should pick it up, then add a `**Ticket:**` line to a real pack phase and run `check` on it. Nothing in BLD-P25 waits on a user decision.

Co-work mode, recorded 2026-10-31: BLD-P26 to BLD-P29 are complete and the BLD-P30 field test is done; what remains of BLD-P30 waits on the user: reinstall the family on this machine, upgrade a chosen `2.0` pack to `3.0`, delete the Atlantic copy of the skill after the reinstall and write its Terraform slice rule into an Atlantic pack in order under continuous approval with a commit per phase, the user's choice for this run. The release is `v4.0.0` (BLD-D71), cut with `scripts/release.py v4.0.0`.

Core loaders, recorded 2026-11-02: BLD-P31 is complete. After the reinstall, start a free-form pack session and confirm the agent selects `baseline-core` on its own, reads the files in full and gives the `bldh.sh` path; on a machine upgraded in place, remove the leftover `baselinedocs-recall` folder by hand. It ships in the same release as co-work, so BLD-D71 names it.

Smart loading, recorded 2026-11-06: BLD-P32 changed `baselinedocs-load` and `baselinedocs-onboard`. After the reinstall, give `load` only two initiative index files and a task, and confirm the manifest lists every pack of both indexes with its quoted evidence; then name an oversized `hallucination` to confirm entry scope reads whole entries. It ships in the release BLD-D71 names. Nothing in BLD-P32 waits on a user decision.

BLD-P20 added `baselinedocs-self-upgrade`. The first real use is its test: run it on a machine with a stale install, confirm `npx skills update -g -y` refreshes the linked folders, and confirm the clone fallback replaces a real copy such as `~/.gemini/config/skills` without touching a junction. Nothing in BLD-P20 waits on a user decision.
