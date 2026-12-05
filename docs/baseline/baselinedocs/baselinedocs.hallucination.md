---
baseline_schema: "2.0"
pack: "baselinedocs"
document: "hallucination"
status: "active"
updated: "2026-12-06"
code_ref: "uncommitted"
---

# Family Design: Decisions and Open Questions

## Entry index

One row per entry. A row states what the entry is about and nothing more: never its reasoning, never the justification behind its outcome, never a summary that could be mistaken for the entry. An answer that turns on an entry whose full text was not read is unbacked, and must be reported that way rather than derived from a row.

Required by `contract/pack-contract.md` from the first entry. BLD-D42 records the decision.

Every identifier in this initiative carries its pack's prefix: `BLD-` here, `ACA-` in `academy`, and `SC-` for the deleted `skill-consolidation` pack. It is written that way everywhere, inside the pack as well as across packs, so a reference is unambiguous wherever it is read and greppable across the whole repository. BLD-D30 records the decision.

| Entry | About | Status | Related |
|---|---|---|---|
| BLD-D1 | which skills a host may fire on its own, and how the rest stay deliberate | current | BLD-D9, BLD-Q1 |
| BLD-D2 | the move from a fixed five-document pack to three core plus two conditional | current | BLD-D22, BLD-D25 |
| BLD-D3 | what `code_ref` records, and what it cannot record | current | BLD-D18 |
| BLD-D4 | what a phase checkpoint contains and which document holds it | current | BLD-D5, BLD-D21 |
| BLD-D5 | the boundary between what `run` checkpoints and what `save` writes | current | BLD-D4, BLD-D8 |
| BLD-D6 | how much the checkpoint hook is allowed to work out for itself | retired, superseded by BLD-D37 | BLD-D4, BLD-D26, BLD-D37 |
| BLD-D7 | which instruction surface carries a rule's pointer and which carries its content | current | BLD-D2, BLD-D21 |
| BLD-D8 | writing the family's intended order down, and where `save` sits in it | current | BLD-D5, BLD-D9, BLD-D19 |
| BLD-D9 | what the README leads with | current, Mermaid format of the flowchart replaced by BLD-D50 | BLD-D1, BLD-D8, BLD-D50 |
| BLD-D10 | how `onboard` avoids reading half a pack and believing it read all of it | current | BLD-D11, BLD-D17 |
| BLD-D11 | what `onboard` loads when the target is an initiative rather than one pack | current | BLD-D10, BLD-D12, BLD-D24 |
| BLD-D12 | when `onboard` may skip asking which sub-pack to load | current, evidence rule amended by BLD-D65 | BLD-D11, BLD-D65 |
| BLD-D13 | what `onboard` does when an initiative has sub-packs and no index | current | BLD-D11, BLD-D24 |
| BLD-D14 | what a dependency edge tells a reader, and what it does not | current | BLD-D11, BLD-D24 |
| BLD-D15 | what `onboard` does about a loaded pack leaning on one that was not loaded | current, report form amended by BLD-D51 | BLD-D10, BLD-D13, BLD-D51 |
| BLD-D16 | what happens when the index and a pack disagree about status | current | BLD-D24 |
| BLD-D17 | what `onboard` reports first | current, section order amended by BLD-D51 | BLD-D10, BLD-D51 |
| BLD-D18 | whether the source document an adopted pack came from is loaded with the pack | current | BLD-D3, BLD-D10 |
| BLD-D19 | dissolving the `resume-*` family, and what replaced `resume-continue` | current | BLD-D8, BLD-D20 |
| BLD-D20 | deleting the last three `resume-*` skills with nothing in their place | current | BLD-D19 |
| BLD-D21 | which evidence an active document keeps and which it drops | current | BLD-D4, BLD-D29 |
| BLD-D22 | what `useguide` means and when the file is omitted | current | BLD-D2, BLD-D25, BLD-D29 |
| BLD-D23 | whether `run` may choose an approval or commit policy in silence | current | BLD-D4 |
| BLD-D24 | what an initiative index holds and what it must not hold | current | BLD-D11, BLD-D13, BLD-D16 |
| BLD-D25 | why this pack has no `useguide` | current | BLD-D22, BLD-D9 |
| BLD-D26 | writing a checkpoint from a transcript or from repository-wide candidates | current, rejected and still rejected | BLD-D6 |
| BLD-D27 | what happens to `DESIGN.md` now that this pack exists | current, carried out. The file is deleted | BLD-D7, BLD-D28 |
| BLD-D28 | a coverage ledger routed seven sections to another pack without checking that pack carried them | current, repaired | BLD-D27, BLD-D7 |
| BLD-D29 | whether the contract carries the retention and `useguide` detail in full or in summary, closing BLD-Q3 | current | BLD-D21, BLD-D22, BLD-D7 |
| BLD-D30 | how an identifier is named once an initiative holds more than one pack, closing BLD-Q4 | current | BLD-D24, BLD-D27 |
| BLD-D31 | what `report-style.md` governs beyond the naming of an element | current | BLD-D7, BLD-D17 |
| BLD-D32 | whether a next action is quoted verbatim or restructured for reading | current, reverses the rule as shipped | BLD-D31, BLD-D17 |
| BLD-D33 | whether `onboard`'s load manifest is removed or compressed | reversed by BLD-D34 | BLD-D10, BLD-D17, BLD-D31 |
| BLD-D34 | dropping `onboard`'s `Read record` half entirely, reversing BLD-D33 | current, five sections replaced by BLD-D51 | BLD-D33, BLD-D17, BLD-D10, BLD-D51 |
| BLD-D35 | a stated four-column exception in `report-style.md`, extending BLD-D31 | current | BLD-D31, BLD-D34 |
| BLD-D36 | `hallucination` entries are written in a compact agent-directed register, not narrative prose | current | BLD-D7, BLD-D21 |
| BLD-D37 | removing the automated checkpoint hook mechanism and setup-hooks skill | current | BLD-D6, BLD-Q2, BLD-D4 |
| BLD-D38 | `baselinedocs-callout` as a seventh user entrypoint owning temporary routing groups | current, amended by BLD-D57 | BLD-D1, BLD-D16, BLD-D31, BLD-D57 |
| BLD-D39 | silent pack loading with single-word confirmation output | current, one-word output limited to direct mode by BLD-D65 | BLD-D1, BLD-D10, BLD-D34, BLD-D65 |
| BLD-D40 | `baselinedocs-recall` re-reading the rule files after a context compaction | skill merged into `baseline-core` by BLD-D61, mechanism kept | BLD-D1, BLD-D7, BLD-D37, BLD-D39, BLD-D61 |
| BLD-D41 | how the test suite is structured and which documented rules it enforces | current | BLD-D1, BLD-D7, BLD-D30 |
| BLD-D42 | the entry index and entry headings are mandatory from the first entry, and the contract owns the heading format | current, reverses the conditional clause of SC-D19 | BLD-D30, BLD-D36, SC-D19, SC-Q6 |
| BLD-D43 | `baselinedocs-help` as a user entrypoint carrying its own guide to the skills and the workflow | current | BLD-D1, BLD-D8, BLD-D9 |
| BLD-D44 | `baselinedocs-adr` drafting a standalone ADR from one closed entry, using an unmodified AWS template | current | BLD-D1, BLD-D7 |
| BLD-D45 | a release tag stamping one family-wide `version:` into every `SKILL.md` on `main` | current, stamping step amended by BLD-D52 | BLD-D37, BLD-D41, BLD-D52, BLD-Q6 |
| BLD-D46 | `bldh.sh`, a mechanical structure check every writer runs before reporting a write | current, amended by BLD-D47 and BLD-D56 | BLD-D7, BLD-D41, BLD-D42, BLD-D47, BLD-D56, BLD-Q5 |
| BLD-D47 | how a closed question keeps its number, and the BaselineDocs Harness changes a field report drove | current, amends BLD-D46 | BLD-D46, BLD-D42, BLD-D30, BLD-D7, BLD-Q7 |
| BLD-D48 | `commit-composer` and `commit-composer-max` committing a working tree at hunk level through a shared convention and a read-only kit | moved out of this repository by BLD-D53, which reverses its rejected separate-repository option | BLD-D1, BLD-D7, BLD-D39, BLD-D46, BLD-D53 |
| BLD-D49 | `baselinedocs-self-upgrade` upgrading the installed skills in every agent through a read-only scan and a confirmed overwrite | current | BLD-D1, BLD-D45, BLD-D46, BLD-D48 |
| BLD-D50 | README illustrations rendered from HTML sources as light and dark WebP pairs, and Mermaid leaving the README | current, amends BLD-D9 | BLD-D9, BLD-D41, BLD-D43, BLD-D45 |
| BLD-D51 | `onboard` reporting progress and what waits on the user as visuals, and dropping the file record and the unresolved-reference section | current, amends BLD-D34, BLD-D17 and BLD-D15 | BLD-D15, BLD-D17, BLD-D31, BLD-D34, BLD-D35 |
| BLD-D52 | a release script run on the maintainer's machine stamping and tagging in one commit, and the release workflow only verifying | current, amends BLD-D45 | BLD-D45, BLD-D49 |
| BLD-D53 | the commit skills leaving this repository for their own, with the history of their paths | current, reverses the rejected separate-repository option of BLD-D48 | BLD-D48, BLD-D45, BLD-D49 |
| BLD-D54 | the contract, report style and `bldh.sh` moving into one `baseline-core` skill that every other skill requires, instead of byte-identical copies | current, amends BLD-D7 and `skill-consolidation` SC-D16 and SC-D17; not-a-workflow clause amended by BLD-D61 | BLD-D7, BLD-D49, BLD-D52, BLD-D61 |
| BLD-D55 | `baseline-academic-core` as a second shared core, read only by the `baselinedocs-academic-*` skills | current, adds a second exception beside BLD-D54; not-a-workflow clause amended by BLD-D61 | BLD-D54, BLD-D61 |
| BLD-D56 | `bldh.sh` reading a pack document by its `document` field when the filename has no pack prefix, with a bare filename a WARN | current, amends BLD-D46 | BLD-D46, BLD-D47 |
| BLD-D57 | a callout group whose labels point at a pack in another repository, and the back-pointer written there | current, amends BLD-D38 | BLD-D38 |
| BLD-D58 | a pack element naming its external work ticket with a `**Ticket:**` line, not a frontmatter field | current | BLD-D45, BLD-D46, BLD-Q7 |
| BLD-D59 | adopting the Atlantic co-work skill as `baselinedocs-cowork`, its rules in a separate `cowork-contract.md` in `baseline-core` | current, planned in BLD-P26 to BLD-P30 | BLD-D38, BLD-D39, BLD-D40, BLD-D47, BLD-D53, BLD-D54, BLD-D58, BLD-D60, SC-D1 |
| BLD-D60 | `baseline_schema` 3.0 adding the `cowork` document, a 2.0 pack warned and upgraded only on the user's consent | current, numbering and upgrade path amended by BLD-D70 | BLD-D2, BLD-D42, BLD-D59, BLD-D70, BLD-Q7, BLD-Q8 |
| BLD-D61 | `baselinedocs-recall` merging into `baseline-core`, and both core skills loading their rules when an agent or a user selects them | current, planned in BLD-P31 | BLD-D1, BLD-D40, BLD-D54, BLD-D55, BLD-D59, SC-D1, SC-D23 |
| BLD-D62 | the two-condition test that decides whether two skills merge | current | BLD-D61 |
| BLD-D63 | which skills read the contract: writing, a full read, or loading the rules | current | BLD-D40, BLD-D54, BLD-D61, BLD-D64 |
| BLD-D64 | report style as its own asset, separate from the contract | current | BLD-D54, BLD-D63 |
| BLD-D65 | `load` and `onboard` routing by task across several indexes, and entry scope for an oversized journal | current, planned in BLD-P32 | BLD-D10, BLD-D11, BLD-D12, BLD-D14, BLD-D39, BLD-D42, BLD-D57 |
| BLD-D66 | who closes a decision, and the source tag on its Why and rejected alternatives | current | BLD-D42, BLD-D54, BLD-D63 |
| BLD-D67 | `bldh.sh check --quiet-known` hiding the two WARN rules a settled pack keeps | current | BLD-D66 |
| BLD-D68 | a closed decision changed by direct in-place edit when the user orders it, instead of an overriding entry | current | BLD-D66 |
| BLD-D69 | `Rejected` and `What breaks` recorded only from evidence in the thread, never to fill a field | current | BLD-D36, BLD-D66 |
| BLD-D70 | `baselinedocs-migrate` and `baseline_schema` as a semver format revision bumped by every format change | current | BLD-D42, BLD-D45, BLD-D60, BLD-D62, BLD-D66, BLD-D69, BLD-Q8, BLD-Q9 |
| BLD-D71 | the family release number that ships co-work, schema 3.x and `baselinedocs-migrate` | current, release not yet cut | BLD-D45, BLD-D52, BLD-D60, BLD-D70, BLD-Q8 |
| BLD-Q1 | hiding internal helpers at package level rather than by naming convention | open, deferred on a missing platform feature | BLD-D1 |
| BLD-Q2 | installing checkpoint hooks across more than one repository | closed, hook mechanism removed | BLD-D6, BLD-D37 |
| BLD-Q5 | who, if anyone, owns misfiled-content detection now that `onboard` no longer checks it | open, structural half covered by BLD-D46 | BLD-D34, BLD-D46 |
| BLD-Q6 | a skill version in the frontmatter, bumped automatically, to recognize an outdated install | closed by BLD-D45 | BLD-D37, BLD-D41, BLD-D45 |
| BLD-Q7 | how `code_ref` names the repository inspected when the code lives in a submodule | open, deferred as its own schema decision | BLD-D3, BLD-D45, BLD-D47 |

## BLD-D1: six entrypoints stay deliberate, and the rest stay agent-selectable

**Decided.** Six user entrypoints, `init`, `adopt`, `save`, `run`, `onboard`, and `brief`, plus the one-time `setup-hooks` utility, set `allow_implicit_invocation: false` in `agents/openai.yaml`. The eight lifecycle skills keep it enabled. Alongside that, lifecycle skills prefix their UI name with `Baseline Docs Internal:`, their descriptions state the automatic trigger context, and the README teaches the entrypoints and never the lifecycle skills.

**Why.** An entrypoint is a decision the user makes: loading a pack, running a roadmap, writing state down. A lifecycle skill is a repair the agent should be able to reach for when it notices the condition. Firing an entrypoint implicitly spends the user's context on their behalf; requiring an explicit call for a lifecycle skill means the repair happens only when a user already knows the skill exists.

**What breaks if ignored.** Without the split, either every skill fires on its own, so `onboard` can consume a context window unasked, or none does, so the sync and audit skills become dead weight that only an expert invokes.

**This is progressive disclosure, not a hidden registry.** `allow_implicit_invocation` is a Codex field. It is not portable, it does not remove a skill from every picker, and on other hosts `description` is the real selection surface. The naming prefix and the README's silence are what carry the intent elsewhere. Claiming that every host can maintain two physically separate skill registries would be false, so the design does not claim it.

**Rejected: rely on the policy field alone.** It would have been one field and no convention. Rejected because on a non-Codex host the field is inert, and an entrypoint would then be indistinguishable from a helper at exactly the surface that selects it.

## BLD-D2: the pack is three core documents plus two conditional

**Decided.** Schema `2.0` replaces the fixed five-file contract with `introduction`, `roadmap`, and `hallucination` as core, and `sourcecode` and `useguide` as conditional. The transition is additive: existing five-file packs stay valid, and no skill deletes an existing conditional document merely because a new pack would not create one.

**Why.** Three of the five files answered a question every pack has. The other two answered questions some packs do not have, and a mandatory file with no content to put in it gets filled with `not applicable` filler, which costs a read on every load and tells the reader nothing.

**What breaks if ignored.** Made mandatory, the two conditional files become filler. Made freely deletable, a lifecycle skill prunes a `sourcecode` a later phase needed, and the information is gone rather than relocated.

**Rejected: keep the fixed five.** Simpler to describe and impossible to get wrong. Rejected because the filler cost is paid by every reader of every pack, forever, while the ambiguity cost of a conditional file is paid once by the author.

## BLD-D3: `code_ref` is code provenance, not the document's commit

**Decided.** `updated` records the date the document was last edited. `code_ref` records the state of the code that was actually inspected while writing it, expressed as a commit, `uncommitted`, or `unknown`.

**Why.** A document cannot carry its own Git commit hash, because writing the hash into the file changes the file and therefore changes the commit. The field a reader actually needs is different anyway: not when the document was written, but what the writer was looking at.

**What breaks if ignored.** A drift audit that reads `code_ref` as a document version compares the wrong two things. Treating a newer repository commit as automatic proof of drift is the other half of the same error: the commit may not have touched anything the document describes, so the audit must compare the scoped changes against the claim body before declaring drift. A newer commit is a signal, not a verdict.

**Rejected: record nothing and compare dates.** An `updated` date tells a reader when someone typed, which correlates with code state only by accident.

## BLD-D4: a phase checkpoint holds outcome, not reasoning

**Decided.** A semantic checkpoint lives in `roadmap` and contains the phase outcome and status, the final evidence, the affected files, the open risk, and the exact next action. It does not contain a defect's cause or a rejected alternative; those live in `hallucination`, and the checkpoint links to them rather than repeating them.

**Why.** The two documents have different lifetimes. An outcome is superseded by the next phase; a reason is not, and a reason repeated in both places has to be corrected twice on every later change.

**What breaks if ignored.** The roadmap grows into a narrative, and the same reasoning drifts between two documents until they disagree about why something was done.

## BLD-D5: `run` writes its own checkpoint, so `save` is not the step after `run`

**Decided.** `baselinedocs-run` writes the phase checkpoint itself after every phase. `baselinedocs-save` owns what a checkpoint does not: a decision that closed, a question that opened, a scope that moved.

**Why.** Everything a phase checkpoint holds lives in `roadmap`, and `run` already puts it there. Stated the other way round: after a clean run the roadmap is current and the other two core documents may not be, and closing that gap is the whole job of a save that follows a run.

**What breaks if ignored.** Calling `save` the step after `run` teaches the user that a run leaves the pack incomplete, so they either run a redundant save that finds nothing to write, or they skip save entirely on the phases where a decision actually closed.

## BLD-D6: the checkpoint hook infers nothing about the repository

**Decided.** The command adapter performs no roadmap discovery, no Git inspection, no timestamp comparison, and no semantic completion check. On the first Stop event of a turn it returns a fixed prompt to the same thread. The agent identifies a pack only from that thread and makes no change when the pack is absent, ambiguous, or already current. Each host's stop-loop field prevents a second continuation.

**Why.** A hook sees a repository, not a conversation. It cannot tell which pack owns the work, and a shared working tree may hold changes from other threads, so any ownership it inferred would be a guess applied automatically. Putting the judgment in a prompt returned to the thread moves the decision to the only place that holds the context needed to make it.

**What breaks if ignored.** A hook that guesses writes a checkpoint into somebody else's pack, or attributes another thread's changes to this one, and it does so silently on every turn.

**Accepted cost.** At most one extra continuation per turn, spent to avoid global roadmap guesses and shared runtime markers. Parallel threads keep separate conversation context, and the prompt warns explicitly that the working tree does not.

**Rejected: detect the active roadmap in the hook and check whether it is current.** The obvious design, and the one the adapter is written to make impossible. Rejected because ownership is not derivable from repository state, and a wrong automatic write is more expensive than a prompt that turns out to be unnecessary.

## BLD-D7: the pointer lives in `SKILL.md`, the content lives in one file

**Decided.** A rule a running agent must obey is stated in exactly one file. The sentence sending the agent to read that file is restated in every `SKILL.md` that needs it, and is the only thing restated.

**Why.** The surfaces do not offer the same guarantee, as `baselinedocs.sourcecode.md` sets out: `description` is always in context, a `SKILL.md` body loads whenever the skill runs, and a `references/*.md` file loads only if the body says to read it and the agent complies. So the gate requiring the contract to be read cannot itself live in the contract, because an agent that skipped the file never reaches the sentence telling it not to skip the file.

**What breaks if ignored.** Two copies of a rule disagree from the day they are written, and a test comparing copies of the same block cannot see it. That is not hypothetical: an earlier revision embedded the document role list into every pack-writing `SKILL.md` as well as into the contract, and the two descriptions of `hallucination` disagreed immediately.

**Rejected: embed the role list in every `SKILL.md` as well.** The arrangement above, and the reason it failed is above.

**Rejected: keep the role list inline and strip roles out of the contract.** The mirror image, and it does not separate cleanly. The contract still has to name the five documents to give their filenames and inclusion criteria, so both files would keep discussing the same five things, divided only by a line between "what it holds" and "when to create it" that is too fine to survive editing.

**Who ships which asset is a different question.** It is decided in `skill-consolidation` SC-D16 for the contract and SC-D17 for report style, on a criterion this entry does not restate.

## BLD-D8: the intended sequence is written down, and `save` comes before any branch

**Decided.** The family has one intended order, and it is recorded rather than left implicit. Its load-bearing step is `baselinedocs-save` before any context branch.

**Why the sequence is written at all.** Every skill was individually correct while the order connecting them lived only in its author's head. Walking that order through out loud surfaced four defects at once: `brief` placed at a node it is built to refuse, `save` described as the step after `run` when run already checkpoints, one entry door named out of three, and no return edge closing the loop. None was a skill defect. An unwritten sequence cannot be checked against anything, which is the reason to write it down even though every part of it was already true.

**Why `save` is the load-bearing step.** Both branches lose the thread. Staying keeps a lossy summary of it and leaving keeps none, so the pack is the only thing that survives either. Saving first is what makes a lost context ordinary rather than an incident.

**The two branches are not equivalent, and the difference is a count of sources.**

| Branch | Sources of truth afterwards | Consequence |
|---|---|---|
| Stay in the thread, then host `/compact` | two: the pack, and a compaction summary that can disagree with it | the disagreement has to be managed, which is what `brief` reports |
| New thread, then `onboard` | one: the pack | nothing can disagree, at the cost of re-reading |

A new thread is the default once the pack is current, which after a save it is. Staying is for the case where the thread still holds something that could not be written down, a half-formed approach or a debugging session in flight.

**Where `brief` sits.** Before the expensive choice, not in place of it. It is a diagnostic: it reports whether the pack has fallen behind the thread, which is what tells the user to carry on, to run `save`, or to pay for a full `onboard`. Using it as the recovery step itself is the error BLD-D9 records, and it is the error the skill's own first rule refuses.

**What breaks if ignored.** Branching before saving loses whatever the thread held and the pack did not, and no later skill can recover it, because the only copy was the conversation.

## BLD-D9: the README leads with the ordered workflow

**Decided.** `README.md` opens with the workflow as a Mermaid flowchart, followed by a branch comparison table and a trap table. The entrypoint table comes after it. Per-skill install commands were removed.

**Why.** The entrypoint table answers "I want X, which skill do I call", which is the question a reader has once they already know the shape of the work. It cannot answer "X is finished, what now", because a table carries no ordering and no branch. The flowchart is used because the two branch points are the whole content and any linear format buries them, and the two tables under it are used because branch against branch is a comparison and the traps are a lookup, and a reader should not have to extract either from prose.

**What breaks if ignored, and it already did.** The author of this family placed `brief` at the node meaning "make sure no detail was forgotten after a compaction", which is the one thing brief is built to refuse, its first rule being to state that it is not a load. A structure that lets its own author put a skill in the wrong place will not teach anyone else the right one.

**Why the install commands went.** The skills route to each other by name, so a partial install turns a pointer into a dead end that surfaces only after the user has already asked for something. This is a teaching decision, not an enforcement one: `npx skills add --skill <name>` still works and is merely no longer advertised.

**Amended by BLD-D50.** The workflow is a rendered image, not a Mermaid flowchart. The order, the branch table, and the trap table are unchanged.

## BLD-D10: `onboard` enumerates before it reads, and narrows in the open

**Decided.** `onboard` promises a complete read of the selected scope. It enumerates the files and reports line counts before reading, states what the scope excludes, and when it cannot say with confidence that the scope fits, it stops, presents the total, proposes a narrower scope, and waits.

**Why the gate is worded on the agent's own uncertainty.** An agent cannot measure its share of a context window, so a threshold phrased that way is settled by guess. "Can you state with confidence that this fits" is a question it can answer, and it resolves toward asking.

**What breaks if ignored.** Silent truncation is the designed-out failure. An agent that read half a pack and believes it is loaded gives confidently wrong answers, which is worse than an agent that knows it has read nothing.

**Rejected: a percentage-of-context threshold.** Precise-sounding and unmeasurable from inside the agent, so in practice it becomes a guess wearing a number.

## BLD-D11: an initiative routes before it loads, and one pack is the default scope

**Decided.** An index is routing metadata. `onboard` reads the index, stops, and selects one sub-pack. It does not treat the index as a manifest of everything to pull in, and one domain pack is the default scope.

**Why.** Loading a whole initiative by default would spend exactly the context an index exists to conserve, and it would trip the size gate on nearly every real initiative, which turns the gate into noise the agent learns to talk past.

**What breaks if ignored.** The index becomes a table of contents for a load nobody asked for, and the size gate stops meaning anything because it fires every time.

## BLD-D12: the routing question is skipped only on evidence

**Decided.** When the index marks exactly one sub-pack in progress, `onboard` loads that pack and names the evidence that selected it. Two candidates, or none, means asking.

**Why.** Asking the user to repeat what the index already states wastes a turn, and naming the evidence leaves the user able to redirect. But "which pack looks most important" is not evidence; it is the guess this rule exists to block.

**What breaks if ignored.** An agent that selects on judgement loads the wrong pack and reports it as routed, so the user finds out only when an answer comes back about the wrong domain.

## BLD-D13: `onboard` reconstructs a missing index but never writes one

**Decided.** When an initiative has several sub-packs and no index, `onboard` builds the routing view in memory from each sub-pack's frontmatter and next action, reports the missing index, and names `baselinedocs-maintain-split` as the skill that creates one. It does not create it.

**Why.** A pack set grows by hand faster than anyone runs a split, so this state is normal rather than broken. But `onboard` writes nothing, and an index composed by a reader would record links and statuses it inferred rather than the dependency edges and cross-pack checkpoint only an author can supply. Those two fields are reported missing rather than guessed, because inferring order from directory names or an import graph produces an ordering that looks authoritative and is not.

**What breaks if ignored.** A reader-written index is indistinguishable from an author-written one, so the next reader trusts inferred edges as declared ones.

**A consequence worth stating.** The index is itself a document with its own frontmatter, so it takes its own manifest row, and an initiative has several next actions, one per pack in scope plus the index's cross-pack checkpoint. That is why the output is plural.

## BLD-D14: a dependency edge is status, not reading order

**Decided.** A dependency edge records why a pack is blocked. It does not assert that one pack's documents cannot be understood before another's. `onboard` reports the edges and reads in no particular order.

**Why.** Ordering reads by dependency gains nothing once one domain pack is the default scope, and it implies a comprehension dependency between packs that the contract never claims.

**What breaks if ignored.** A reader who treats edges as reading order pulls in an upstream pack it was never asked to load, which is the scope expansion BLD-D11 exists to prevent, arriving through a different door.

**Rejected: order the reads by dependency.** Considered and dropped for the two reasons above.

## BLD-D15: cross-pack coupling is resolved by evidence, not by policy

**Decided.** `onboard` collects the references the text actually makes, quotes each with its source, and offers to load what they name. It does not auto-load, and it does not refuse to look.

**Why both fixed policies were rejected.** Loading one pack risks answering from a neighbour that was never read. Loading every neighbour spends the context an index exists to conserve. Both decide before reading, while the question is only answerable during it: a dependency edge can be purely operational with no coupling between the documents at all, and a pack can lean on another it has no edge to, because edges are declared by hand and get forgotten.

**Why this is safe.** The hallucination risk is not the unread pack. It is answering from an unread pack without knowing it went unread. An agent holding an explicit list of what it could not resolve cannot make that mistake silently, which is the same principle the whole skill rests on: knowing you have read nothing is safer than believing you read everything.

**What breaks if ignored.** An answer that turns on an unquoted, unread reference is unbacked and reads exactly like a backed one.

**Rejected: auto-load on a non-empty reference list.** It reinstates the scope expansion the routing default exists to prevent, and the offer costs one turn.

**Amended by BLD-D51.** The references are still noted, but the report shows them as one `Not read:` line in `Caveats`, without a quotation and a location per reference.

## BLD-D16: an index-versus-pack status disagreement is reported, never resolved

**Decided.** Index status is routing metadata that restates a status each pack also owns. When the two disagree, `onboard` reports a contradiction. It does not prefer the index, and it does not prefer the newer `updated` date. `baselinedocs-sync-reconcile` owns the repair.

**Why.** Duplication the contract accepts for routing still drifts, and a reader that silently picks a winner destroys the evidence that the two ever disagreed.

**What breaks if ignored.** The drift is resolved invisibly on every read and never repaired at source, so it recurs indefinitely and nobody sees it.

## BLD-D17: the output leads with pack state, not with the manifest

**Decided.** `onboard` reports what the documents record first: what the project is, its target, phase status, the recorded next action quoted verbatim, open questions, and unresolved references. The load manifest follows as the check on the read.

**Why, from a real run.** The first use returned a correct file-by-file manifest and none of what the reader wanted. The documents onboard had just read exist precisely to carry the state: `introduction` owns scope and target, `roadmap` owns phase status. The skill was reporting metadata about the files instead of the state inside them. A manifest proves the read happened; it is not what anyone loads a pack to find out.

**What this does not turn onboard into.** A brief. `onboard` reports what the documents record from a complete read; `brief` reports position from a deliberately partial one. The rule keeping onboard descriptive is explicit because a skill that has just read everything is well placed to start assessing progress and recommending action, which is a different job on a different reading strategy.

**What breaks if ignored.** The reader gets bookkeeping and has to ask a second question to get the answer they came for, which spends the turn the manifest was supposed to save.

**Amended by BLD-D51.** Pack state still leads, but the first thing shown is what waits on the user, then progress, then the project introduction.

## BLD-D18: retained source material is out of scope by default

**Decided.** Material retained from an adoption is excluded from `onboard`'s default scope and the exclusion is reported. Files without baseline frontmatter identify this material, so no naming convention is needed.

**Why.** `baselinedocs-adopt` promises a pack collectively equivalent in information to its source, so loading both loads the same information twice. It is not a marginal cost: in the first real run, `sources/PROPOSAL.md` was 2,415 of the 3,460 lines read, seventy percent of the budget spent on content the pack already carried.

**Why the exclusion is reported rather than applied quietly.** An unreported exclusion fails the same way a silent truncation does: the user cannot tell what the agent is actually holding.

**What breaks if ignored.** Either the largest file in the pack is read for nothing, or it is skipped without the user knowing the pack had a source at all.

**Related provenance rule.** Provenance is recorded, not adjudicated. `code_ref` may be a commit, `uncommitted`, or `unknown`, and only the first is comparable; even then a moved repository is reported as a signal. An onboard that starts investigating drift stops being a bounded read and turns into `baselinedocs-audit-drift` without its scope limit.

## BLD-D19: the `resume-*` family is dissolved, and `brief` replaced `resume-continue`

**Decided.** `baselinedocs-resume-continue` is deleted and `baselinedocs-brief` takes its place. The audit method was to take each situation the old skill claimed and ask which skill already owned it.

| Situation the old skill claimed | Outcome |
|---|---|
| Returning after weeks | An anti-pattern. The point of a pack is resuming without chat history, so the correct path is a fresh thread and `onboard`. A partial-recovery skill earns its place only if the pack cannot be trusted, which is a different problem |
| Deciding whether the pack has gone stale | Owned twice over: `audit-drift` answers the question, `save` and `sync-codebase` close it. `save` even ends by reporting where work should resume |
| Orienting mid-task | A real need the skill served weakly, now `brief` |
| Recovering after a compaction | Its stated reason to exist, and the case it handled worst |

**Why the compaction case failed, which is what `brief` is built around.** After a compaction the summary in context can hold hours of work that was never written into the pack, so the pack is behind the thread. The old skill read the pack and reported it, never comparing the two, and returned a continuation point stale by exactly the amount of unrecorded work, with nothing marking it as such. It also read selectively with no definition of what it read and no obligation to say what it skipped, so the reader could not tell how much of the pack the brief rested on.

**What `brief` carries that the old skill lacked.** Three rules: state that this is not a load, report what was read against what was skipped, and compare the thread against the pack and report the delta. The last is the job nothing else in the family does. Writing the delta down stays with `save`; brief only surfaces it, because a skill that detected a gap and closed it in the same breath would be writing to a pack it only partially read.

**What breaks if ignored.** A recovery skill that does not compare thread against pack hands back a stale continuation point that looks current, which is the single most expensive wrong answer this family can give.

**Rejected: make `onboard` the successor.** It is explicit-only by policy, so on Codex nothing would fire after a compaction, which is exactly when the user is least likely to remember to invoke anything. More fundamentally, onboard is bound to report the state the documents record and forbidden to assess it, so after a compaction it would load a stale picture completely and confidently, arriving at onboard's own designed-out failure through a different door.

**Rejected: keep the old skill alongside the new one.** Two skills answering "where are we" from overlapping reads is how an agent picks the wrong one, and the old skill's weaknesses are not additive with the new one's guarantees.

**Accepted cost.** `brief` is a user entrypoint, so it sets `allow_implicit_invocation: false` like the others. On Codex that costs the automatic firing the compaction case wants. The field is Codex-only and on other hosts `description` still reaches the skill without it being typed, so the cost is bounded to one host and is the price of keeping the entrypoint classification meaningful.

## BLD-D20: the last three `resume-*` skills are deleted with no replacement

**Decided.** `resume-snapshot`, `resume-next-step`, and `resume-handoff` are deleted. Nothing takes their place.

| Skill | Why it went |
|---|---|
| `resume-snapshot` | `maintain-compact` covers it and covers it better. Same trigger, a long noisy chat-driven pack; same steps, distill what is true now and drop attempt-by-attempt narration; and compact carries a pass-or-revert gate that snapshot never had. Snapshot also never said where the snapshot goes, while carrying a contract gate that only makes sense for a skill writing pack files, so what it produced was never settled |
| `resume-next-step` | `brief` reports the recorded next action verbatim. What next-step added was permission to substitute its own judgment for what the pack records, with no way to know the recorded action was stale and no obligation to say it had substituted, which is the failure brief's delta rule exists to prevent. It was also the least guarded skill in the repository, with no contradiction handling, no read-against-skipped disclosure, and no statement that it is not a load, while producing the most command-shaped output of any of them |
| `resume-handoff` | A pack that needs a separate handoff artifact is a pack failing at its stated purpose. Baseline Docs exists so another conversation or agent can resume without chat history, so the pack is the handoff and a fresh thread with `onboard` is how it gets read |

**What breaks if ignored.** Each retained skill is a description competing for selection against a neighbour that answers the same question better, which is what the fragmentation problem is made of.

**Rejected: keep `resume-handoff` for the reader who will not run an agent at all.** The only skill in the family whose output was meant to leave the thread, which is a real distinction. Rejected because the only rule it carried that an agent would not have followed anyway was a single line about linking wiki guidance rather than copying it, and a skill that exists to carry one line still spends a whole description competing for selection.

**What remains is one owner per question.** `brief` answers where the work stands, `onboard` loads the pack, `save` writes the delta down, and `maintain-compact` cleans the pack up.

## BLD-D21: what an active document keeps as evidence, and what it drops

**Decided.** The standard itself lives in `contract/pack-contract.md` under `Evidence density`: a keep list, a discard list, the distinction between a resolved mistake and a routine failed attempt, and the permission to link an external log rather than paste it. BLD-D29 put it there. This entry holds the reasoning and deliberately carries no second copy of the rule.

**Why two lists rather than one instruction.** "Record what matters" is not a test an agent can fail, so it authorizes whatever the agent already wanted to do. Two lists make the boundary something a reader can point at, and the cases on each side were drawn from real packs rather than invented.

**Why the lesson entry is on the keep list.** It is the one item whose value survives its own resolution. Everything else on the keep list is kept because it is still live; a lesson entry is kept precisely because it is finished, since what it prevents is the same mistake being made again by someone who cannot see it was already made once.

**Why the external-log permission is stated at all, rather than left implied.** A rule made only of prohibitions gets read as a prohibition on everything nearby. Without the permission, an agent facing a large log has two visible options, paste it or drop it, and both are wrong. Naming the third option is what makes it reachable.

**What breaks if ignored.** Read one way the pack becomes a command transcript nobody can resume from. Read the other way it loses the record of why a design changed, and the change gets undone by someone who cannot see what it cost to arrive at.

## BLD-D22: `useguide` means a consumer contract

**Decided.** The definition, its five valid forms, and the rule sending a cross-task procedure to the wiki live in `contract/pack-contract.md` under `Conditional documents`. BLD-D29 put them there. This entry holds the reasoning and carries no second copy of the rule.

**Why the file needs a definition rather than a name.** `useguide` reads like "documentation about using this", which is true of half a pack. Without a stated meaning it becomes a second `sourcecode` written for nobody, or the place content lands when the author is unsure where else it goes. Naming a consumer is what makes the inclusion test answerable: either something outside the pack depends on the behavior or nothing does.

**Why the wiki rule sits beside it rather than somewhere else.** The two are the same question asked twice. A procedure that applies across tasks passes the "someone outside depends on this" test, so a reader applying the inclusion criterion alone would put it in `useguide` and be wrong. The wiki rule is what stops that, and it only works if it is read at the same moment as the criterion it corrects.

**What breaks if ignored.** A `useguide` with no consumer is filler by another name, which is exactly the cost BLD-D2 removed by making the file conditional. A reusable procedure buried in a task-specific pack is worse than filler: it is written, correct, and unreachable from the next task that needs it.

## BLD-D23: `run` has no silent execution-policy defaults

**Decided.** Before implementation, `baselinedocs-run` asks for any missing `approval_policy` and `commit_policy`. Selecting `per-phase` in the user's reply is explicit commit authorization for that run, and for that run only. Policy is never inferred from an earlier turn.

**Why.** Both policies control something the user cannot undo cheaply. A silent default on `approval_policy` means an agent runs a whole roadmap unattended when the user expected to review each phase; a silent default on `commit_policy` means commits appear in the user's history that they never authorized.

**What breaks if ignored.** An unauthorized commit is the failure with no cheap reversal, and it is the one a default would produce most quietly.

**Related rule on post-initial feedback.** Feedback after initial completion is assigned to the phase whose acceptance criteria it refines, reopening that phase if needed. A new phase requires a new outcome, dependency, release gate, deployable unit, or independently reviewable body of work. Without that test every correction becomes a phase, and the roadmap turns into a change log.

## BLD-D24: an initiative index is routing metadata and nothing else

**Decided.** For work spanning dependent domains, every domain pack stays first-class and the initiative gains an index holding direct child links, domain scope, dependency edges, and the current cross-pack checkpoint. It is not a general introduction or roadmap that duplicates child content.

**Why.** Keeping every sub-pack directly queryable is what makes the initiative navigable at all. An index that summarized child content would become a fourth core document per initiative, and the summary would drift from the pack it summarizes.

**What breaks if ignored.** A general parent pack hides its children, so a reader loads the parent, gets a summary, and never reaches the pack that holds the detail. That is the failure this shape exists to prevent.

## BLD-D25: this pack carries no `useguide`

**Decided.** `baselinedocs` ships `introduction`, `roadmap`, `hallucination`, and `sourcecode`. No `useguide`.

**Why.** The consumer of this family is a user of the skills, and `README.md` is already the surface written for them, with the workflow, the entrypoint table, the pack contract summary, and the hook instructions. A `useguide` here would restate the README in a file that ships nowhere and that no installed agent can open.

**What breaks if ignored.** Two descriptions of the same workflow, one of which is never read, so the unread one drifts and the next author corrects the wrong copy.

## BLD-D26: no blind semantic writing from a transcript or repository-wide candidates

**Decided.** An agent may checkpoint only a pack unambiguously established in its current thread. Writing a checkpoint by scanning the repository for roadmap candidates, or by reconstructing state from a transcript, stays rejected.

**Why.** It is the same argument as BLD-D6 applied to the agent rather than to the hook. Repository state does not identify ownership, and a shared working tree may hold another thread's changes.

**What breaks if ignored.** The write lands in a pack that did not ask for it, attributing work to the wrong initiative, and the error is invisible until someone reads that pack expecting their own state.

## BLD-D27: this pack replaces `DESIGN.md`, which is deleted once the handover is complete

**Decided, and carried out.** `baselinedocs` and `skill-consolidation` together are the canonical record of the family design. `DESIGN.md` was superseded and then deleted, in BLD-P4 on 2026-08-28, rather than kept as a second view. A design decision is written into a pack. The file remains recoverable at `git show 0cb913f:DESIGN.md`, which is the safety net that made an irreversible-looking act reversible in practice, and it is not a reason to relax the coverage check that preceded it: a file recoverable only by someone who knows it existed is not a source anyone will find.

**Why.** Keeping both would create two decision logs for one design, and nothing could pin them to each other: they are different texts by design, so no byte-comparison applies, which is the same unverifiable duplication the entry-index rule accepts only because a row is a locator rather than a source. This repository's own standard, that a rule is stated in exactly one place, is BLD-D7 applied to instructions; applying it to design rationale is the same argument one level up.

**What breaks if ignored.** The next design change is written into one of the two and not the other, and there is no test, no gate, and no reader who sees both in the same pass. The copies then disagree about why a rule exists, which is worse than either copy alone, because a reader who finds the disagreement cannot tell which side is current.

**What had to be true before the file was deleted.** All four, and none was optional. All four are met, and the deletion landed in BLD-P4 on 2026-08-28.

| Prerequisite | State |
|---|---|
| every fact in `DESIGN.md` is reachable in a pack | done in BLD-P2. Verified fact by fact, not assumed from the ledger. BLD-D28 records what that check found |
| `AGENTS.md` stops naming `DESIGN.md` as the place to record a decision | done in BLD-P3. The ships table, the rule against citing a non-shipping file to justify cutting a `SKILL.md`, and `Where reasoning goes` now name `docs/baseline/` and say which pack owns what |
| the `Skill Consolidation` pointer resolves to the pack instead | done in BLD-P3. `AGENTS.md` sends a contributor to `skill-consolidation.hallucination.md` SC-D1, which holds the merge test and both rejected alternatives in fuller form than the section it replaced |
| no other file in the repository depends on it | done. No file outside `docs/baseline/` names `DESIGN.md`, and the references inside `docs/baseline/` are adoption provenance, which stays correct after the file is gone |

**Why the file is not deleted in the same breath as the decision.** Deleting it now would leave `AGENTS.md` pointing four times at a file that does not exist, which is a worse state than the duplication being removed. The order is: close the coverage gaps, rewire `AGENTS.md`, then delete.

**Rejected: keep `DESIGN.md` canonical and treat this pack as a read-optimized view.** It costs no `AGENTS.md` edit and it is the cheapest option today. Rejected because every future design change then has to be written twice, and nothing detects the occasion when it is not.

**Rejected: keep both and record which one wins on a disagreement.** Honest, and it removes the ambiguity without removing the duplication. Rejected because a tie-break rule is only consulted by a reader who already noticed the disagreement, and the expensive case is the reader who does not.

## BLD-D28: a coverage ledger routed seven sections to another pack without checking that pack carried them

**What was believed.** The adoption's coverage ledger routed seven of `DESIGN.md`'s twenty-two sections to `skill-consolidation` rather than restating them here, on the grounds that the other pack already recorded those decisions in fuller form. The ledger was written from a full read of both documents, and the routing was correct at section granularity.

**What disproved it.** The decision to delete `DESIGN.md` raised the standard from "the other pack covers this subject" to "the other pack carries every fact". Checking fact by fact found two that no pack held: the argument that Terraform separating `plan` from `apply` is the same shape of argument for keeping the detect skill separate from the repair skill, and the entry index's break-even point of about five percent of entries deferred together with its projected saving of near 35,000 tokens per load on a 342 KB journal.

**Why it looked reasonable.** Both packs discuss the same decisions, and `skill-consolidation`'s versions are longer, carry measured numbers, and record rejected alternatives that `DESIGN.md` only summarizes. A longer treatment of the same subject reads as a superset, and for five of the seven sections it was one. It is not one by construction: a summary written later can carry a supporting argument the earlier full version never had.

**The fix.** Both facts were added to the entries that own them, `skill-consolidation` SC-D12 for the Terraform comparison and SC-D19 for the break-even arithmetic. The check itself is now the first prerequisite in BLD-D27, because a ledger row is a routing claim and a routing claim is not evidence of coverage.

**The class, which outlives this incident.** It is the same shape as the failure SC-D21 in `skill-consolidation` records about the contract heading: every available signal agreed, and none of them measured the thing that mattered. There the signals compared copies and could not see a defect in what they agreed about. Here the ledger compared subjects and could not see a fact missing inside a subject both packs discuss. A mapping is not a comparison, and a coverage claim that has not been checked at the granularity of the thing being lost is an assertion, not a result.

**What breaks if this entry is dropped.** The next adoption that routes a section to an existing pack writes the ledger row and stops there, and the deletion that follows it takes the unchecked facts with it. That deletion is unrecoverable in a way a wrong ledger row is not.

## BLD-D29: the contract absorbs the retention and `useguide` detail in full, closing BLD-Q3

**Decided.** `contract/pack-contract.md` carries the whole retention standard and the whole `useguide` definition, not a summary of either. Added: the keep list of five items and the discard list of four, the sentence separating a resolved mistake from a routine failed attempt, the permission to link an external raw log rather than paste it, the five valid `useguide` forms, and the rule sending a cross-task procedure to `docs/wiki/<topic>.md`. All 11 packaged copies were re-synced. BLD-D21 and BLD-D22 were then reduced to reasoning, so each rule is stated once.

**Why.** The detail existed only in files that do not ship. An agent writing a pack reads its own `references/pack-contract.md` and cannot open `DESIGN.md`, this pack, or `README.md`, so every sentence living outside the contract guided a human and nobody else. Two of those sentences are not derivable from what the contract did say: that an external log may be linked rather than pasted, and that a cross-task procedure goes to the wiki instead of into `useguide`. Both are permissions or routing, and no agent infers a permission from a list of prohibitions.

**What breaks if ignored.** The design and the shipped rule drift, and the drift is invisible because no test compares prose in one file against prose in another. Two concrete failures were already reachable: an agent holding a large log saw only paste-it or drop-it, and an agent holding a reusable procedure had an inclusion criterion that actively pointed it at the wrong file, because a cross-task procedure does satisfy "a consumer outside this pack depends on it".

**Accepted cost, and it is real.** The contract went from 108 lines to 129, and it is loaded on every invocation of 11 skills. That is paid on every run, forever, in exchange for behavior that is correct rather than merely documented somewhere.

**Rejected: ship only the two sentences an agent cannot derive.** The recommendation that was on the table, and cheaper by about 18 lines per run. Rejected by the user in favour of the full text, and the argument against the cheap option is that "derivable" is a judgement made by whoever writes the contract, not by the agent reading it. The keep and discard lists are what make the boundary checkable; an agent asked to derive them derives them differently each time.

**Rejected: leave the contract terse and keep the detail as design rationale.** It holds the per-run cost exactly where it was. Rejected because it holds the failure there too: rationale no agent can open does not change what any agent does.

**The order this had to follow.** Widen the canonical file, re-copy it to all 11 packaged copies, verify byte-identity, and only then remove the duplicate text from BLD-D21 and BLD-D22. Deleting first drops the rule for as long as it takes to notice, which is the sequencing `skill-consolidation` SC-D10 recorded when the same problem arose there.

## BLD-D30: every identifier carries its pack prefix, closing BLD-Q4

**Decided.** Every entry, question, and phase identifier in this initiative is written with its pack's prefix, everywhere: `BLD-` for `baselinedocs`, `SC-` for `skill-consolidation`. The prefix is part of the identifier, not a qualifier added when citing across packs. `BLD-D16` and `SC-D16` are the names themselves, in headings, in entry index rows, in roadmap Basis columns, and in every reference inside or outside the pack.

**Why.** Two packs numbering independently made `D16` name two different entries, and a reader could not see the ambiguity, because `D16` resolves in whichever pack they happen to be reading. That is the expensive kind of ambiguity: not a reference that fails, but one that succeeds and returns the wrong entry.

**What breaks if ignored.** A cross-pack citation silently resolves to the neighbouring pack's entry of the same number. Nothing reports it, no test can see it, and the reader has no signal that they are looking at the wrong text. Adding a third pack multiplies the collisions rather than adding to them.

**What it costs.** Three characters on every identifier, in a repository where identifiers are cited constantly, and a one-time rewrite: 34 identifiers in this pack and 43 in `skill-consolidation`, with every reference to them across nine documents. Any reference written before this decision, in a commit message or an earlier thread, now names an identifier that no longer exists. That is the good failure mode: it fails loudly, which is the property the rejected qualifier convention lacks.

**Rejected: qualify only when citing across packs, as in `skill-consolidation` D16.** The convention this initiative ran on for one day, and it changes no file. Rejected because it fails silently in exactly the case it exists for: an author who forgets the qualifier produces a citation that still resolves, to the wrong entry, and neither the author nor the reader gets a signal. A rule enforced only by memory is not enforced in a repository whose whole premise is that memory is what fails.

**Rejected: one counter running across the whole initiative, so this pack would start at D22.** Unambiguous with no prefix at all, and the shortest identifiers of the three options. Rejected because a pack's numbering would then depend on which other packs exist: adding a pack, or splitting one, forces a renumber somewhere, and a renumbered identifier is the silent-failure case again. Numbers must be a property of the pack that owns them.

**What this settles in `skill-consolidation` SC-Q6, and what it does not.** SC-Q6 asks what the identifier scheme is and whether the contract should own it, and it proposes flat, append-only, per-kind counters unique across the pack. This decision amends one clause of that proposal, replacing "unique across the pack" with "unique across the initiative, by carrying the pack prefix". Everything else in SC-Q6 stays open: the per-kind letters, the ban on encoding hierarchy in a name, the ban on sub-identifiers, and whether the contract should state any of it. `contract/pack-contract.md` is deliberately unchanged by this decision, because the contract owning the scheme is the half SC-Q6 still owns.

## BLD-D31: `report-style.md` gains the shape of a report, not only the naming of its parts

**Decided.** `contract/report-style.md` gains four rules covering how a report is laid out: structure it as headings and bullets rather than narrating it, keep a table inside three columns with long values moved to bullets beneath it, gloss a quotation the way an identifier is glossed, and state the full default answer set when asking so a one-word agreement accepts something stated. The file goes from 25 lines to 41 and is re-copied to all 14 packaged copies. Section names and section order for a particular report stay in that skill's own `SKILL.md`.

**Why.** The file was named for style and carried none. All four of its rules were about naming an element or quoting one, and nothing in it said how a report is laid out, so every skill's output shape was whatever the model produced that run. That is the per-installer inconsistency `skill-consolidation` SC-D17 created this asset to remove, still fully in place in the half of the job the asset never covered.

**Measured, not assumed.** The report the user reviewed on 2026-08-29 was produced by an installed `onboard` whose folder holds no `report-style.md` at all, and a `pack-contract.md` at 82 lines against this repository's 129. Its readability was emergent model behavior with no rule behind it, and nothing would reproduce it on another host.

**What breaks if ignored.** The layout complaint recurs on every host and every model, and there is nothing to point at when it does, because no rule was ever broken.

**The table rule came from a measured failure rather than from taste.** In that run three separate sections degraded into vertical dumps of field names, and all three had one cause: more columns than the terminal could render. The six-column load manifest emitted about 90 lines, two of them rows carrying a pack name and five empty fields. A two-column table in the same report rendered correctly. So the rule is a column budget, because the defect is column count and not table use.

**Rejected: put the section names and their order into `report-style.md` as well.** Where the user first proposed them, and it would put every layout rule in one file. Rejected because those names describe one skill's report and the file ships to 14, so thirteen skills would load a template for output they never produce, on every run. BLD-D7 puts a rule's content in exactly one file; it does not say every rule belongs in the same file.

**Rejected: write nothing and correct the output when it comes out wrong.** Cheapest today, and it changes no shipped file. Rejected because a correction does not survive the thread, and the next run on the next host starts from the same blank.

**Accepted cost.** 16 lines added to a file loaded on every invocation of 14 skills. SC-D17 recorded that the file is deliberately short to keep that per-run cost small, so this is a deliberate exception to its own sizing argument, taken on the grounds BLD-D29 used for the contract: a rule no agent can read changes no agent's behavior.

## BLD-D32: a next action is restructured for reading, not quoted verbatim

**Decided, reversing the rule as shipped.** `report-style.md` required that a next action be quoted and never paraphrased. It now requires that what the next action instructs survive intact, with every instruction, condition, prohibition, name, number, and ordering kept, none added and none softened, while the rendering is free: a heading per pack or phase, one bullet per instruction, the source's own numbering preserved, and no blockquote. The document and phase it came from are named, so the user can check the rendering against the source.

**Why the old rule existed, kept because it is the half that must not be lost.** Paraphrasing a next action silently changes what the user will do, and it is the one field a reader acts on directly rather than reasons about. That risk is real and this decision does not deny it. It moves the protection from the form of the words to the content of the instruction.

**Why it changed.** Verbatim quotation was protecting meaning by freezing layout, and the two are separable. A recorded next action is frequently already a numbered list, and one in the reviewed run was literally three numbered instructions, which the blockquote flattened into a single paragraph. The rule as written therefore produced the exact unreadable output the rest of BLD-D31's rules exist to prevent, and produced it in the field the user most needs to act on.

**What breaks if ignored.** In one direction an instruction is dropped or softened in the retelling, and the user acts on something the pack never said. In the other, the most actionable field in the report is the least readable thing in it. The rule has to bind content and free layout, or it fails on one side or the other.

**Rejected: keep verbatim quotation and accept the readability cost.** The position this repository held until 2026-08-29, and defensible: an exact quotation is trivially auditable, while "the meaning is unchanged" is a judgement. Rejected by the user after reviewing a real report, on the grounds that a next action nobody reads protects nothing. What replaces the lost audit property is the requirement to name the source document and phase, which keeps the rendering checkable against the original at the cost of one lookup.

**Rejected: allow free paraphrase.** The reading of the user's instruction that would have been easiest to implement. Not taken, because it drops the protection above with nothing in its place. The instruction was that the meaning must not change, and that clause is the binding half of this decision.

## BLD-D33: the load manifest is compressed, not removed

**Decided.** `onboard`'s load manifest stays, in a compressed form: one line per pack giving its file count, lines read, and the `status`, `updated`, and `code_ref` its documents share, with the index as its own line and a total. A document is broken out separately only where its provenance differs from the rest of its pack.

**Why.** Removal was proposed because the manifest rendered as about 90 lines of vertical field dump. That is the table-width defect BLD-D31 fixes, not a defect in the manifest. What the manifest carries is BLD-D10's guarantee made checkable: the promise is that the reader either knows what the agent holds or knows it holds nothing, and the line counts are the only evidence the user has for a claim of a complete read. BLD-D17 already ranked the manifest second, behind pack state, precisely because it proves the read rather than reporting it. Removing it deletes the proof and keeps the claim.

**Why compression is the right amount.** The information sits in the variance, not in the rows. In the reviewed run all seven baseline documents shared one `code_ref`, all documents within a pack shared a status and a date, and six fields repeated across eight rows to say three things. Stating the shared values once per pack and breaking out only what differs takes that from about 90 lines to about 5 with nothing lost. It is the same trade `skill-consolidation` SC-D19 made for the entry index: defer what is uniform, surface the exception.

**What breaks if ignored.** `onboard` asserts a complete read and offers nothing to check it against, which is the silent-partial-read failure BLD-D10 was written to design out, reintroduced deliberately in order to fix a rendering problem.

**Rejected: remove the manifest entirely.** The user's first proposal, and its reason was sound, because as rendered it was unreadable bookkeeping. Rejected on the argument above and withdrawn by the user once compression was on the table. Recorded because a later reader looking at a five-line manifest will not see why it cannot become a zero-line one.

**Rejected: one summary line only, with the detail available on request.** Shorter still, and it keeps a total. Rejected because per-pack provenance is what a reader uses to decide how far to trust a document, and folding several packs into one line hides the pack whose `code_ref` differs from the rest, which is the one line worth seeing.

## BLD-D34: the onboard report drops `Read record` entirely, reversing BLD-D33

**Decided, reversing BLD-D33.** `baselinedocs-onboard`'s `Output` section no longer has a `Read record` half. The load manifest, the routing view, dependency edges as a standalone list, placement findings, and the excluded-and-unreadable list are gone from the report, and nothing replaces them, compressed or otherwise. `Output` is now five flat sections, `Doc pack introduction`, `Roadmap and Opens`, `Next actions`, `Cross-pack checkpoint`, `Unresolved references`, with no `I.`/`II.` split above them. `Workflow` step 10, the placement check against the contract, is deleted along with it, since nothing consumed its result once `Placement findings` no longer exists; steps 7 and 8 and one Reading Rules bullet were also trimmed of promises the deleted section no longer keeps. The file goes from 79 lines to 69.

**Why.** A real report against this repository's own two-pack initiative, run this session, read as bookkeeping-heavy: the reader wanted pack state and had to read past routing evidence, a six-field manifest, and an empty placement-findings list to reach it. BLD-D17 already ranked the manifest second for the same reason; this decision goes further and removes the whole half rather than reordering it, on the user's explicit choice after the trade-off was put to them directly.

**What breaks if ignored, stated plainly since none of it was individually re-confirmed.** Four things the family built on purpose stop being reported. The load manifest was BLD-D33's answer to how a reader knows `onboard` did not silently truncate; that proof is gone, though the underlying gate it proved, the size gate in `Workflow` steps 4 through 6 and the first two Reading Rules, is untouched and still runs. The placement check `skill-consolidation` SC-D16 and SC-D20 built into `onboard` specifically because a full read is the qualifying criterion is no longer performed by anything in the family; BLD-Q5 opens on exactly this gap. The exclusion-reporting Reading Rules bullet is gone, so retained source material or an oversized scope can be dropped from a load without the report saying so. Dependency edges no longer get a standalone line; they surface only inside `Cross-pack checkpoint`, and only when a real coupling exists to report.

**Rejected: compress every guarantee into short lines folded inside Pack Status.** The option recommended when this trade-off was put to the user: a one-line proof-of-read per pack, an excluded-material line per pack, placement findings folded into a short bullet list, dependency edges folded into `Cross-pack checkpoint`. Rejected in favor of the simpler report; the user judged the four guarantees above worth losing rather than worth the lines they cost on every run.

**Rejected: keep proof-of-read only, drop the rest.** A narrower middle ground, keeping BLD-D33's core guarantee while still dropping placement findings, dependency edges, and the excluded list. Also rejected, for the same reason: the user chose the fully flat report over any partial retention.

**Amended by BLD-D51.** The five flat sections are replaced by six, drawn as visuals. The loss of the file record stands.

## BLD-D35: `report-style.md` gains a four-column exception for identifier-shaped tables, extending BLD-D31

**Decided.** The `Keep a table inside the terminal's width` rule in `contract/report-style.md` keeps its three-column default and gains one stated exception: four columns are allowed when every column holds a short phrase, a one- or two-word status, or a handful of identifiers, never a full sentence, a quotation, or a path. The file goes from 41 lines to 43 lines. All 14 packaged copies were re-synced.

**Why.** `baselinedocs-onboard`'s new `Roadmap and Opens` table needs four fields in one row: a phase identifier, a short phrase of what the phase did, its status, and the identifiers of any open question tied to it, mirroring the contract's own entry-index shape, identifier and about and status and related, applied to a phase instead of a decision. Forcing that into three columns would either drop the phase identifier or merge two identifiers into one cell, which is the same failure BLD-D31 diagnosed: a value split across a merged cell degrades exactly like a value too wide for its own cell, only the cause is narrower rather than the row being wider than the terminal.

**What breaks if ignored.** Either the phase table loses the identifier a reader needs to cite the phase elsewhere, or two unrelated things share one cell and the report-style rule against presenting an identifier without a gloss is satisfied technically while failing in spirit, since a merged cell reads as one value rather than two.

**Rejected: merge the phase identifier into the content cell.** The option that keeps the existing three-column rule untouched, at the cost of a table cell reading as `` `BLD-P1` adopt DESIGN.md into pack ``. Rejected because it buries the identifier inside a text blob rather than naming it, which is the opposite of `report-style.md`'s own rule to name an element before saying what it is.

**Rejected: split into two three-column tables per pack.** Keeps every table within the existing budget by separating phase-and-status from opens-and-related-phase. Rejected because it separates a phase from the open question it is about, doubles the number of tables per pack, and a reader has to cross-reference two tables to answer one question a single row already answered.

## BLD-D36: `hallucination` entries are written in a compact agent-directed register, not narrative prose

**Decided.** `contract/pack-contract.md` gains a new `Register` section, placed immediately after `Required documents` rather than folded into `Evidence density`, so the rule sits near the top of the file an agent reads top to bottom instead of at the tail of a section already carrying a different rule set. It states the compact form for a decision entry's four required parts: decision as one imperative or declarative sentence; why as a trailing clause after a dash, expanded to a full sentence only when it carries a measurement or mechanism a clause cannot hold, dropped once the harm is self-evident; what breaks if ignored as the concrete failure, not a description of how it would feel; rejected alternative as what it was plus the one reason it lost, not the deliberation that led to trying it. A verification step closes the rule: before shortening an existing entry, every identifier, filename, number, and rejected alternative it named must still be present somewhere in the result. 11 packaged copies re-synced.

**Why.** `hallucination` is read by an agent on every `onboard`, not by a person once, and this pack's own entries are written the other way: rhetorical-question headers, first-person narration of how a passage's wording was arrived at, dated anecdotes beyond the lesson-entry form `Evidence density` already permits. `baselinedocs.hallucination.md` and `skill-consolidation.hallucination.md` together run 982 lines, most of it connective narrative around a four-part shape a compact form carries in far less space.

**What breaks if ignored.** Every future entry keeps paying the cost this decision exists to stop, on every load, forever, and the two-pack line count above is the measurement, not an estimate.

**Rejected: leave the rule inside `Evidence density`.** Where it landed first. Rejected on the user's own review: a rule an agent must weigh for every entry it writes is easy to under-apply once it sits at the tail of a section already about something else, evidence retention rather than wording. A standalone section directly under `Required documents`, the section that first states the four parts this one governs the wording of, reads before the agent's attention has moved on to other rules.

**Rejected: the `caveman` skill family (`.agents/skills/caveman*`).** Considered because it already exists in this environment aiming at the same goal, terse output without losing technical substance. Rejected because the core `caveman` skill's own Boundaries section excludes persisted docs and memory files from compression by design, so it never reaches a pack file, and `caveman-compress`, the one variant that does rewrite files, trims at the word level (articles, filler, hedging) with no directive-versus-narrative classification and no loss-verification step, so it shortens the prose without removing the actual hazard: a narrative aside in present tense read back later as a current fact.

**Not retroactive.** This entry ships the register for entries written from here on. The existing entries in this pack and in `skill-consolidation.hallucination.md` are left as they are; rewriting them under the new register is separate, deliberately deferred work.

## BLD-D37: remove the automated checkpoint hook adapter and setup-hooks skill

**Decided.** Remove the Stop hook adapter in `hooks/` and the one-time administration skill `baselinedocs-setup-hooks`, keeping phase checkpointing purely in-thread within `baselinedocs-run` and manual operator workflow.

**Why.** Platform hook implementations across Codex, Claude Code, and Cursor differ in schema, trust prompts, and lifecycle semantics, and an automated Stop hook prompts on every turn regardless of relevance - moving the decision entirely into the model's active execution loop eliminates hook setup overhead, host-specific config drift, and unneeded turn continuations.

**What breaks if ignored.** Maintaining hook adapters across evolving agent hosts creates recurring configuration drift, host-specific trust barriers, and unwanted prompt continuations that interrupt unrelated work.

**Rejected: keep sample hook templates without the installer skill.** Rejected because orphaned scripts without active maintenance or test coverage drift silently and imply the family still supports platform hook integration.

**Rejected: keep passive hooks for Claude Code only.** Rejected because introducing host-specific asymmetry violates the family principle of portable agent instructions across supported hosts.

## BLD-D38: a seventh user entrypoint owning temporary callout groups

**Decided.** Add `baselinedocs-callout`, a user entrypoint that opens, updates, and retires a named routing table inside an existing pack. A callout group maps short labels onto pack elements that already exist, declares the condition that ends it, and carries no fact of its own.

**Why.** A long thread produces a set of workstreams the user wants to raise again days later, and naming each one costs a paragraph every time it comes up. Nothing in the family covered it: the `hallucination` entry index is permanent and per entry, the multi-pack index is per pack, and `baselinedocs-brief` reports position without leaving anything behind. The gap was filled by hand in a real pack before the skill existed, which is what showed the shape.

**What breaks if ignored.** Every thread restates the same grouping in prose, and each restatement is a fresh chance to group things differently, so two threads name the same slice of work incompatibly and neither is written down.

**Placement is a section in `introduction` above `## Scope`, never a new file.** The contract defines the document set, and a seventh file would be invisible to every skill that reads a pack by role. Above `## Scope` because the group exists to be found before anything else is read.

**A user entrypoint rather than a lifecycle skill.** The agent cannot infer that a user wants a shorthand for their own later use, and retiring a group is the one delete in the family that is not a relocation, so it must never fire implicitly.

**Rejected: a `callout` document type in the contract.** Rejected because the enum reaches every byte-identical packaged copy, and a routing aid that expires is not worth a permanent widening of the pack shape.

**Rejected: folding it into `baselinedocs-save`.** Rejected because `save` writes what a thread established and a callout group asserts nothing, so the two would share a skill while obeying opposite rules about creating content. The skill refuses when a row has no destination and routes to `save` instead.

**Rejected: letting the group carry phase status, so a reader gets the position without opening anything.** Rejected because status lives in `roadmap` and a copy here goes stale the first time a phase moves, with nothing to compare it against.

**Amended by BLD-D57.** A group may point at a pack in another repository; the section is still written in one repository, and the other holds a back-pointer.

## BLD-D39: `baselinedocs-load` as an eighth user entrypoint owning silent context priming

**Decided.** Add `baselinedocs-load`, a user entrypoint that reads a baseline documentation pack into working context silently and responds strictly with a single confirmation word ("Sẵn sàng." / "Ready."). It carries a packaged copy of `contract/pack-contract.md` to understand baseline document roles and schemas, but is exempt from `contract/report-style.md` because it produces no explanatory output.

**Why.** `baselinedocs-onboard` emits a five-section report on every run, which pollutes working context and consumes tokens when an operator only wants the agent primed with pack state before beginning work.

**What breaks if ignored.** Every session where an operator needs pack context forces a lengthy conversational breakdown, burning context window capacity on bookkeeping the operator did not ask to inspect.

**Rejected: add a `--silent` flag to `baselinedocs-onboard`.** Rejected because slash-command parameter handling varies unpredictably across agent hosts, so flags are unreliably parsed compared to dedicated entrypoints.

**Rejected: change `baselinedocs-onboard` default to silent output.** Rejected because operators who want an explicit status briefing and roadmap inspection would lose the established entrypoint behavior.

**Rejected: omit `contract/pack-contract.md` from `baselinedocs-load`.** Rejected because a pack reader must understand document schemas and role boundaries to correctly contextualize the documents it ingests.

**Rejected: ship `contract/report-style.md` to `baselinedocs-load`.** Rejected because the skill produces no conversational report, so shipping and gating on report-style rules wastes tokens on every invocation.

## BLD-D40: `baselinedocs-recall` re-reads the rule files after a context compaction

**Decided.** Add `baselinedocs-recall`, a lifecycle skill (`allow_implicit_invocation: true`) that reads its packaged `pack-contract.md` and `report-style.md` in full, reads no pack document, replies "Sẵn sàng." / "Ready.", and stops. When the interrupted work belonged to another baselinedocs skill, it names that skill to invoke again instead of continuing from the summary. Display name `Baseline Docs: Recall`, without `Internal`, because a user calls it by hand as often as an agent selects it. Ships both assets under a third criterion beside SC-D16's writer and full-reader cases: restoring the rules is its whole job, and it reports no conformance.

**Why.** After a compaction the agent keeps working from a summary that kept that a rule existed, not its wording; the `SKILL.md` body holding the read-every-time gate was compacted with it, so nothing re-fires the gate. The `description` frontmatter is the only instruction surface still in context afterwards, so a skill selected by its description is the only in-family trigger left once BLD-D37 removed hooks.

**What breaks if ignored.** Pack writes after a compaction drift from the contract - content in the wrong document, hard-wrapped paragraphs, narrative register - and reports drop identifier glosses, with no rule visibly broken because the rule is no longer in context.

**Rejected: a PostCompact or SessionStart hook re-injecting the files.** BLD-D37 removed the hook mechanism for host-specific drift and asymmetry.

**Rejected: a re-read line in every `SKILL.md`.** It is compacted with the body it sits in.

**Rejected: fold it into `baselinedocs-load`.** Load reads a whole pack and is explicit-only, so it costs a pack read and never fires on its own.

**Rejected: a user entrypoint.** Fires only when the user remembers, which is the forgetting being fixed.

**Rejected: resume the interrupted work after recalling.** The user chose stop-and-wait, matching `baselinedocs-load`.

## BLD-D41: the test suite runs one case per skill, parses what it checks, and enforces the rules the docs state

**Decided.** Pin pytest with `pytest.ini` and `uvx --from "pytest>=8,<10" --with pyyaml`. Share helpers in `tests/helpers.py`. Parametrize every per-skill check. Parse `SKILL.md` frontmatter, `agents/openai.yaml`, and pack frontmatter with PyYAML. Add tests for the sibling-dependency ban, the skill folder shape, entry-index agreement with entry headings, identifier prefixes and resolution, and a hard-wrap warning. Take the file set from Git, force LF in `.gitattributes`, run the pinned command in GitHub Actions.

**Why.** A loop reported only its first bad skill, a substring match passed a commented-out `allow_implicit_invocation`, the sibling-prerequisite ban in `AGENTS.md` and the prefix rule in BLD-D30 had no check, and the index prose "holds 42" had already drifted from 43 entries.

**What breaks if ignored.** A misclassified skill ships with the wrong invocation policy under a green suite, and an identifier resolves silently to the wrong pack.

**Rejected: assert counts in prose.** Counts are removed from current-truth tables instead, because a count repeated in prose goes stale the next time a skill is added; only the one `The N pack-writing skills` sentence in `AGENTS.md` stays pinned.

**Rejected: line-based YAML parsing with no dependency.** It cannot tell a comment from a key; PyYAML is test-only and ships nowhere.

**Rejected: fail the suite on a hard-wrapped paragraph.** A run of plain lines cannot be told from a deliberate break, so it warns.

**Rejected: walk the disk for files.** A host skills directory or nested worktree in the checkout fails convention tests on text this repo does not author; Git's file set excludes them.

**Accepted gaps.** Bare identifiers quoted as examples in the documents recording the prefix rule are allowed by exact file and identifier (`BARE_EXAMPLES`), and questions closed without a heading of their own are allowed by name (`CLOSED_WITHOUT_HEADING`: `BLD-Q3`, `BLD-Q4`, `SC-Q1` to `SC-Q5`). Both sit in `tests/test_packs.py`; a real bare identifier in one of those files, or a dangling citation of a listed question, passes unseen.

## BLD-D42: the entry index and entry headings are mandatory from the first entry, and the contract owns the heading format

**Decided.** `contract/pack-contract.md` requires every `hallucination` to carry `## Entry index` and one heading per entry from the first entry, with no size threshold, in every pack including existing ones. It also states the heading format `## <PREFIX>-<KIND><N>: <subject>`: kinds `D` and `Q` in a `hallucination`, `P` reserved for roadmap phases, an append-only counter per pack and kind, open questions at level 3 under `## Open questions`. A pack-writing skill that edits a journal lacking either brings it into shape first, in the same pass, moving text verbatim. The 14 packaged copies were re-synced and `tests/test_packs.py` dropped its threshold and now fails a `hallucination` with no index.

**Why.** A threshold fires when a journal is already large, which is when delimiting it costs most - the cost grows with every entry written without a heading. SC-D19 rejected "mandatory" because three real journals would be non-conformant with no owner; the retrofit rule gives them one, the skill that is editing them.

**What breaks if ignored.** Journals stay undelimited until restructuring is expensive, so entries cannot be cited by identifier (SC-Q6) or read selectively (SC-Q7).

**Accepted cost.** A pack with bold-text entries makes the first skill that edits it pay a one-time retrofit, and nothing detects the gap while nothing is editing (BLD-Q5 stays open). The contract is loaded on every run of 14 skills and grew by a few lines.

**Rejected: keep the 40 KB / 20 entry threshold.** Defers the cost to the moment it is largest.

**Rejected: mandatory for new packs only.** Leaves existing journals with no path to conformance and two rules to remember.

**Rejected: mandatory with no retrofit owner.** The SC-D19 alternative as it stood; produces non-conformance nobody is responsible for.

**Settles part of SC-Q6.** The contract now owns the heading format and the identifier kinds. Still open there: the ban on encoding hierarchy in a name, the ban on sub-identifiers, and the rule that only pack-wide identifiers are cited between documents.

## BLD-D43: `baselinedocs-help` is a user entrypoint that carries its own guide

**Decided.** Add `baselinedocs-help`, a user entrypoint (`allow_implicit_invocation: false`, display name `Baseline Docs Help`) that reads its own `references/guide.md` and `report-style.md`, reads no pack, writes nothing, and says which skill fits a situation, what each skill does, and the workflow order. The guide holds the skill tables, the Mermaid workflow, the branch table, and the traps. It ships no `pack-contract.md`. `tests/test_references.py` fails when a skill has no row in the guide.

**Why.** The workflow existed only in `README.md`, which does not ship, so an installed agent could not tell a user which skill comes next - the guide must sit in the skill's own folder.

**What breaks if ignored.** The sequence stays unreachable from an installed copy, and a new skill is invisible to anyone asking what to use.

**Accepted cost.** The skill list and workflow now live in `README.md` and in the guide with no comparison between them, and the Mermaid diagram is untested. One guide row per new skill, enforced by the test.

**Rejected: a lifecycle skill.** It would pull the workflow into context unasked.

**Rejected: read `README.md` at run time.** It does not ship.

**Rejected: ship `pack-contract.md`.** The skill reads no pack, and AGENTS.md forbids a copy in a skill that does not read every document in full.

## BLD-D44: `baselinedocs-adr` turns one closed decision into a standalone ADR from an unmodified AWS template

**Decided.** Add `baselinedocs-adr`, a user entrypoint (`allow_implicit_invocation: false`, display name `Baseline Docs ADR`) that reads one closed decision entry, its section and its index row only, and writes one ADR under `docs/adr/` plus its row in `docs/adr/README.md`. Status is always `Proposed`; the skill never writes `Accepted`. The ADR carries no pointer into the pack. `references/template.md` and `references/process.md` are byte-identical copies of the aws-adr skill's files at `~/.agents/skills/aws-adr/references/`, sha256 `05c23063cbd91c96b229b45ddcbc2821f96e3288cae2063e100a07e9a8533abe` and `28bcb8ba6693f105b082fc7dc664ece771bdd17a21048c34bae602a4f8bce9f0`. The entry-to-section mapping lives in `SKILL.md`. It ships `report-style.md` and no `pack-contract.md`.

**Why.** An ADR is the artifact promoted to a production repository and a pack never is, so a decision that matters outside the repository needs its own standalone file. The template is copied rather than reached by calling `aws-adr` because that skill lives outside this repository and AGENTS.md bans a sibling prerequisite; it is copied unmodified because the user wanted the AWS template, not a derivative.

**What breaks if ignored.** The decision stays in a journal that never leaves the working repository, or an ADR is hand-copied from the entry with a pointer into the pack that resolves to nothing in production.

**Accepted cost.** The copies can drift from upstream and no test compares them, because the source is outside this repository; the checksums above are the check and a re-copy is a plain overwrite. The pack does not record that an ADR exists until `baselinedocs-save` runs.

**Rejected: call `aws-adr` when present.** A sibling prerequisite, absent when this skill is installed alone.

**Rejected: draft ADRs in batch from every closed entry.** Most entries fall below the architectural significance the template's process requires.

**Rejected: ship `pack-contract.md`.** The skill reads one entry, not every document in full, so AGENTS.md forbids the copy.

**Rejected: a condensed or reworded template.** The user asked for the original.

## BLD-D45: a release tag stamps one family-wide `version:` into every `SKILL.md` on `main`

**Decided.** Every `SKILL.md` carries a top-level `version: "MAJOR.MINOR.PATCH"`, one value for the whole family, `0.0.0` until the first release. Pushing a tag `vMAJOR.MINOR.PATCH` runs `.github/workflows/release.yml`: it checks out `main`, runs `scripts/stamp_version.py`, runs the suite, and pushes a commit `release: vX.Y.Z` to `main`. The tag stays on the commit it was cut on. `tests/test_version.py` fails when a skill lacks a semver string or two skills disagree. `baseline_schema` is not stamped: a schema change is a semantic decision (`baselinedocs.introduction.md`, `Constraints`). Only `release.yml` holds `contents: write`; `tests.yml` stays read-only.

**Why.** The need is to know which release a skill belongs to, not to track each skill alone, and the family installs as a unit, so one number per release is enough. The tag is the one step the user already performs. A tag name reaches the workflow's shell only after the trigger pattern limits it to digits and dots, and the script validates it again.

**What breaks if ignored.** A tag pushed with no stamp leaves every skill with an old or absent version and nothing in a skill folder says which release it came from. Editing one `SKILL.md` by hand makes the skills disagree, which the test catches.

**Accepted cost.** A checkout of the tag shows the previous value, since the stamp commit follows the tag; only `main`, which `npx skills add` installs, carries it. After the bot pushes, local `main` is behind and the next push is rejected until `git pull`. A tag cut on a commit that is not on `main` still stamps `main`'s head. The version does not show which skill changed. Nothing checks an installed copy: `npx skills check` cannot see a local-path install (web search summary, not read first-hand), and the user chose to control the version at release only. The top-level `version:` is outside the keys the Agent Skills specification allows at the top level of `SKILL.md` (`metadata.version` is the spec-valid place), so a strict validator may reject it; the user chose it to match their `kai-workflow` skill. The specification and every installer's treatment of an extra key were read only through web search summaries and remain unverified.

**Rejected: bump each skill from its content diff against `HEAD`, with a pytest check.** The need is per release, and the check needs a comparison base in CI with unresolved first-commit and untracked-skill behaviour.

**Rejected: `scripts/check_installed.py` with a `--verify` hash.** It checks machines, and the user wants control at release only.

**Rejected: a git pre-commit hook.** Per-clone setup, rewrites staged files, and BLD-D37 removed hooks for host-specific drift.

**Rejected: a version derived from the tag or the commit count and never written into the frontmatter.** A machine holding only the installed folder cannot read it.

**Rejected: one tag per skill, such as `baselinedocs-adr/v1.2.0`.** Many tags for a need one number meets.

**Rejected: the workflow moves the tag onto the stamp commit.** Rewrites a published tag.

**Rejected: a manually dispatched workflow that stamps, commits and creates the tag.** Gives a tag that matches its tree, but replaces the `git tag` step the user prefers.

**Rejected: `metadata.version`.** Spec-valid and recommended, declined by the user in favour of the top-level key.

**Rejected: a rule in `AGENTS.md` to stamp by hand.** Not automatic; a skipped stamp is seen by nobody.

## BLD-D46: `bldh.sh` checks pack structure mechanically, and every writer runs it before reporting a write

**Decided.** `contract/bldh.sh`, one POSIX sh file with an embedded POSIX awk program, ships byte-identical at `scripts/bldh.sh` in every pack-writing skill, `baselinedocs-onboard`, and both `audit` skills. Commands: `outline` (headings with `file:line`), `find` (every occurrence of one identifier, by kind), `next-id` (highest number among every occurrence, headings and prose citations alike, plus one), `check` (FAIL on structure, WARN on heuristics; exit 1 on any FAIL). Writers gate on running `check` after every write and allocating identifiers with `next-id`; readers and audits gate on running `check` before reporting. Both gate sentences are pinned in `tests/test_references.py`. `contract/pack-contract.md` gains `Editing a pack`, tool-agnostic because `load` and `recall` ship the contract without the script: no edit by line number, identifiers allocated from a scan, git re-run before `code_ref`.

**Why.** An operate session in another repository (pack prefix `TB`) made five mistakes: allocated an open-question identifier that already existed, renamed it with `sed` by line number on a file renumbered mid-session, reported the save done with the duplicate in place, wrote `code_ref: "uncommitted"` after commit `dd28bfb` had landed, and restated two RDS disk increases already held by a decision entry. The cause was state carried in memory, not grep: each fact was one scan away and never re-read. A structural defect reports success when made, so only a mechanical check run after the write catches it.

**What breaks if ignored.** A duplicate identifier makes every citation of it ambiguous and nothing fails; an index row without its entry, or the reverse, survives until a reader trusts it. Reports from `onboard` and the audits rest on a read, not a check.

**Rule split.** FAIL: frontmatter keys and values, filename and folder against `pack` and `document`, missing `## Entry index`, duplicate heading, duplicate index row, row without entry and entry without row, `-Q` heading outside `## Open questions`, `-D` heading outside `hallucination` or under `## Open questions`, `-P` heading outside `roadmap`, bold pseudo-heading, prefix shared by two packs, en or em dash. WARN, read and judged rather than fixed: a question whose index status is not `open` still under `## Open questions` (this pack keeps closed stubs BLD-Q2 and BLD-Q6 on purpose), a citation with no heading and no `clos` on any citing line, `code_ref` against HEAD and against the working tree outside the checked path, one date and quantity appearing in both `roadmap` and `hallucination`, `root cause` or `rejected` in `roadmap` with no `-D` link on the line, possible hard wrap.

**Accepted cost.** Needs `sh` and `awk`; on Windows that is Git for Windows, already required where `code_ref` is read. Without it the gate says the checks were not run. Placement by meaning (reasoning in the wrong document) stays a heuristic; BLD-Q5 keeps that half open. Portability to mawk and BWK awk rests on `.github/workflows/tests.yml` running Ubuntu, macOS, and Windows, which has not run yet.

**Rejected: Python.** Not installed on every machine an installed skill runs on.

**Rejected: PowerShell.** Windows only.

**Rejected: prebuilt Go binaries.** About 2 MB per target, six targets, 14 skills: roughly 140 MB written into git history on every change, and an unsigned executable is blocked where WDAC or AppLocker enforces user-mode code integrity.

**Rejected: one sh and one ps1 implementation.** Two copies of one logic drift.

**Rejected: a harness that keeps line numbers current for editing.** A line number is stale after the first write, whoever reports it; anchoring edits on unique text is the fix, and `outline` serves reading only.

**Amended by BLD-D56.** `check`, `next-id`, `find` and `close-plan` also list a document named for its role alone, when its frontmatter declares `baseline_schema`.

## BLD-D47: a closed question keeps its number through a `Closes` line, and the BaselineDocs Harness gains `close-plan` and `identifier-gap`

**Decided.** The deciding entry states `Closes <PREFIX>-Q<N>.` and lists the question in its Related column; the question's heading and index row are deleted and any reasoning it held moves into the deciding entry. `contract/pack-contract.md`, `Entry index`, states this, and states that a decision entry may sit at level 3 under a group heading such as `## Closed decisions`. `## Entry index` stays the only accepted index name. `bldh.sh` gains `close-plan <dir> <Q-ID> <D-ID>` (read-only, lists the edits) and WARN `identifier-gap` (a number below the highest that appears nowhere). `next-id` with a PREFIX on an empty pack returns `<PREFIX>-<KIND>1`. `check` resolves the folder name from the absolute path, so `check .` works inside a pack. `directory-mismatch` moves from FAIL to WARN. A line opening with a bold label no longer counts toward `possible-hard-wrap`. The gate sentences in 14 `SKILL.md` files call `sh <skill-dir>/scripts/bldh.sh`, `<skill-dir>` being the folder holding that `SKILL.md`; `sync-decisions` and `save` run `close-plan` when a decision closes a question. The tool and contract copies were re-synced.

**Why.** A use report from the Atlantic repository (pack `atlantic-uat-dms`, 2026-10-07, 12 `check` and 8 `next-id` runs) found: a question closed by deleting its heading and row had its number handed out again; three existing packs in folders titled `Atlantic UAT ThingsBoard` and the like drew 21 to 80 FAIL each from a folder rule no document states; `check .` reported a false mismatch; `next-id` printed nothing for a new pack. The reuse is the paradox: an identifier is never reused, so its use needs a durable record, but nothing is deleted (`Disproven claims`) and nothing settled sits under `## Open questions` (`Misfiled content`). `next-id` takes the highest number over every heading, row and citation, so a number survives exactly while one of them does. The deciding entry is the one place that satisfies all three rules. Measured on a scratch pack: with the `Closes` line present `next-id Q` returned the number after the closed question, without it the closed number again. This repository already did it: BLD-Q3, BLD-Q4 and SC-Q1 to SC-Q5 survive only as citations.

**What breaks if ignored.** A reused number makes every earlier chat, commit and report that cites it resolve to a different question, silently. A FAIL that fires on every file of a legacy pack teaches the agent to ignore FAIL, which voids the gate that no write is reported while one is printed.

**Accepted cost.** The guarantee holds only while the `Closes` line survives; an edit that drops it frees the number. `identifier-gap` catches a vanished number below the highest, never the highest itself: no file records it, and git history cannot because a pack closed in the same session was never committed (reasoned, not tested). `close-plan` verifies nothing, the agent makes the edits. A folder named for the wrong pack is a WARN, not a FAIL. The contract gained two paragraphs loaded on every run of 14 skills. `<skill-dir>` is not substituted by any host: Claude Code prints the base directory when it loads a skill, Codex and Cursor were not checked. The tool was run under gawk only; mawk and BWK awk wait on CI.

**Rejected: a stub `### <ID>` under `## Open questions` with a closed status.** Files settled material under an unsettled heading, the form `Misfiled content` measured at 88 entries against 7 open.

**Rejected: an index row with no heading.** Needs FAIL `index-row-without-entry` relaxed, and that rule exists to catch exactly a row with no entry.

**Rejected: a tombstone ledger file.** A second file nothing else reads.

**Rejected: a `close` command that writes.** `AGENTS.md` fixes `bldh.sh` as read-only because installed skills run it in other teams' repositories.

**Rejected: a closed list of status values and debt markers.** The contract grows on every run of 14 skills; the status column stays free text.

**Rejected: keep `directory-mismatch` as FAIL, with a rename helper.** The helper writes, and the FAIL still fires on every file of a legacy pack.

**Rejected: decision headings at level 2 only.** Turns legacy `### <ID>` entries under `## Closed decisions` into new FAILs.

**Rejected: accept `## Index` as a second index name.** The pack using it was not inspected, and a second name doubles what every consumer matches.

## BLD-D48: `commit-composer` and `commit-composer-max` commit a working tree at hunk level through a shared convention and a read-only kit

**Decided.** Add two user entrypoints (`allow_implicit_invocation: false`) in `commit-composer/` and `commit-composer-max/`, named outside `baselinedocs-*` so the family's metadata, version, reference tests and release stamp skip them; `tests/test_commit_skills.py` is their test surface. Each ships byte-identical copies of `contract/commit-convention.md` (message format, project naming, the rule keeping pack identifiers out of a message, grouping, the whole procedure) and `contract/commitkit.sh` (`hunks`, `patch`, `scan`, `lint`); each `SKILL.md` holds its message shape and two gate sentences. The title is `type(project): subject`, the project is the pack's name, else the nearest manifest. A unit is one `-U0` hunk or a whole unsplittable file, named by a content hash. The skill prints the grouping and commits only after approval. `commit-composer`: title aimed at 50, body optional, 2 to 5 bullets, `lint --concise`. `commit-composer-max`: body always, labelled `Why:`, `Changes:`, `Risk and verification:`, no length limit, `lint --max`. Both print the starting tree id and HEAD id and never push or amend.

**Why.** One file often mixes purposes and `git add -p` is interactive, so an agent needs a non-interactive path to a partial stage. The convention carries the procedure so two `SKILL.md` files do not hold two copies of it. Ids are content hashes because every commit moves line numbers (test: a surviving unit keeps its id while its old range moves). `patch` recomputes each hunk's new-side start from its old-side start, because `git apply` places a pure insertion by that start and a start taken from the full diff lands it one line early with exit 0 (measured on a scratch repo: after line 20 instead of after 21; a mutation reusing the full-diff start fails 3 tests). The kit only computes, as `bldh.sh` does, since an installed skill runs in other teams' repositories. A commit outlives the pack and is read by someone who cannot open it, so a pack identifier in a message resolves to nothing.

**What breaks if ignored.** File-level commits mix purposes under one title. A positional unit id names a different hunk after the first commit. A stale offset stages an insertion on the wrong line and reports success. A pack identifier in git history is unresolvable for every later reader. A secret staged without the scan is in history for good.

**Found by running both skills.** Two subagents acted as each skill on a scratch repo with one pack, two projects, and one file holding a fix and a feature; each made 4 commits in the right groups, left the tree clean and added no trailer. Their friction changed the convention: a pack that claims no path left the project rule with no answer (now one pack means its name, several or none means the manifest); `scan` and `lint` printed nothing on a pass, indistinguishable from not running (now an `OK` line); the tree id alone restored nothing of the commits (now the HEAD id too, with what each undoes); a message cited an earlier commit by position (now forbidden, with a `lint` WARN); temp files were left in `.git` (now the operating system's temp folder, deleted at the end); commit types were undefined (now a table).

**Accepted cost.** A unit cannot be split below a `-U0` hunk, so a contiguous region serving two purposes goes with the dominant one. A rename is a deletion plus an addition. `scan` and `lint` read patterns and cannot see a secret without a rule or a wrong reason in a bullet. gawk on Windows strips carriage returns, so the kit passes `BINMODE=3`; a CRLF file's patch failed to apply until a test caught it. The kit ran under gawk only; mawk and BWK awk wait on `.github/workflows/tests.yml`, which has not run. `npx skills add .` lists both skills with the family (verified with `--list`), so a family install installs them; `--skill` installs one. A host with another commit skill that selects itself on staging, such as `caveman-commit` on this machine, may compete; both new skills are explicit-only and the competition was not observed. Neither skill has been selected by a host from a user request, only run by subagents told to follow it.

**Rejected: scripted `git add -p` with canned input.** Its prompts are interactive and vary by git version.

**Rejected: one skill with a flag for the long message.** Flag handling varies across hosts, the reason BLD-D39 gave for a separate entrypoint.

**Rejected: folder `baselinedocs-commit-*`.** It would enter the family's tests, version stamp and help guide, and wear a name for a family whose pack it never reads.

**Rejected: a separate repository.** The user chose this one, accepting that the two sets of skills share an install.

**Rejected: project taken only from a config file.** The user wants the pack name by default and a self scan only when no pack exists.

**Rejected: `[project] type: subject`.** It does not parse as Conventional Commits.

**Rejected: committing without showing the grouping.** Grouping is a judgement and a commit is costly to undo.

**Rejected: a Python or Go kit.** The reasons BLD-D46 gave for `bldh.sh`.

**Moved by BLD-D53.** The skills, their assets and their tests no longer live in this repository. The decision is carried in full in the `commit-composer` repository's own pack.

## BLD-D49: `baselinedocs-self-upgrade` upgrades the installed skills in every agent through a read-only scan and a confirmed overwrite

**Decided.** Add `baselinedocs-self-upgrade`, a user entrypoint (`allow_implicit_invocation: false`, display name `Baseline Docs Self-Upgrade`) that upgrades the installed baselinedocs skills, never a pack. The agent takes the latest release from `git ls-remote --tags` (highest `vMAJOR.MINOR.PATCH`), falling back to the `version:` line of the skill's own `SKILL.md` on `main` when the tag listing fails, and stops when `main` reads lower than the tag. `scripts/upgradekit.sh` (`inventory`, `compare <latest>`) globs `$HOME/.<agent>/skills` and `$HOME/.<agent>/<sub>/skills` for `baselinedocs-*/SKILL.md` and prints one row per skill per agent folder: status, skill, version, kind, path. The agent reports by agent folder and asks for confirmation as its own question before any write. Upgrade runs `npx skills update -g -y`, re-runs `compare`, then replaces each real folder still behind or unparsable from a shallow clone of `main` whose `version:` is not below the release, this skill's own folders last. It never writes or deletes through a link or junction, never deletes a skill folder, never adds a skill that is not installed. The skill is `baselinedocs-*` so it carries the family `version:` (BLD-D45) and can upgrade itself; its one script has no canonical copy in `contract/`, and `tests/test_conventions.py` names it in `OWN_SCRIPTS`.

**Why.** Measured on this machine 2026-10-09: 190 installs of 19 skills across `.agents`, `.agent`, `.claude`, `.gemini/skills`, `.kilocode`, `.kiro`, `.config/crush`, `.config/devin`, `.config/goose`, `.snowflake/cortex`, all `3.1.0` except 17 real copies under `.gemini/config/skills` whose `SKILL.md` has no `version:` at all. Most agent folders are links into `~/.agents/skills`, which `npx` refreshes; the real copies are invisible to it and stay old. BLD-D45 stamps the version and nothing reads it back, so a stale machine is invisible. Discovery is a glob because three of those folders were absent from every list written beforehand. The network commands belong to the agent because `AGENTS.md` fixes the scripts as no-network and read-only, so the helper stays safe to run in any repository. The stamp check exists because the tag precedes the stamp commit (BLD-D45): an upgrade in that window installs the old version and the machine still reads as outdated.

**What breaks if ignored.** A machine runs rules several releases old with nothing saying so. An upgrade that writes through a junction deletes the shared copy every other agent reads. An upgrade without confirmation overwrites edits a user made in an agent's skill folder.

**Found by running it, 2026-10-19, release 3.2.0.** `npx skills update -g -y` ran against this machine: 205 installs, 188 current afterwards, 17 real copies in `.gemini/config/skills` left behind. It updated 26 skills, among them skills outside this family, so the primary command is not scoped to `baselinedocs-*` and the confirmation question now says so. The clone fallback cloned the tag and installed `3.1.0`, because the stamp commit follows the tag (BLD-D45), so all 17 still read behind; cloning `main` after the stamp check replaced them and `compare 3.2.0` then reported all 205 at or above. The fallback therefore clones `main`, not the tag, and checks the clone's `version:`. Not tested: the path where `main` is behind the tag, which step 2 stops on before any write.

**Accepted cost.** The primary command and the fallback have each run once on a real install since the paragraph above. The rest of this paragraph predates that run, when only `inventory` and `compare` (190 rows read; `compare 3.1.0` reported the 17 unparsable rows, `compare 9.9.9` reported all 190 behind and exited 1). Whether `npx skills update` honours the lock file's `sourceUrl` for an install made from an https URL is unverified; the re-run of `compare` is what catches a no-op. The `kind` column reads a junction as `dir`, so the link check is the agent's, not the script's. The version of a symbolic link and of its target are the same file, so a row set over-counts one physical copy per link. The scan reaches two levels below a dot-directory in `$HOME` only, so an install elsewhere, a project-scope install for example, is not seen. mawk and BWK awk wait on CI, as for the other kits. No host has selected the skill from a plain request.

**Rejected: name `baselinedocs-update`.** Reads as updating a pack's documents, which the family calls `sync-*` and `maintain-*`; the user asked for a name that says the skills themselves are upgraded.

**Rejected: a `commit-*` name.** Escapes the family tests, but forbids the `version:` the skill needs to compare itself.

**Rejected: automatic upgrade on detection.** Overwrites every agent's folder on the machine, including a user's local edits.

**Rejected: `npx skills update` alone.** Does not reach real copies, the 17 found here.

**Rejected: clone and copy alone.** Reimplements link handling and the lock file that the installer already keeps.

**Rejected: a hard-coded list of agent folders.** Missed `.config/devin`, `.config/goose`, `.gemini/skills` when first written.

**Rejected: the script fetching the release.** Breaks the no-network rule every other kit holds.

**Rejected: a canonical copy in `contract/` with a pinned packaged copy.** One consumer makes the copy a duplication to keep in sync.

**Rejected: deleting skills the repository dropped.** The installer adds and overwrites but never removes; a deletion is not an upgrade.

## BLD-D50: the README teaches through rendered images in light and dark pairs, built from HTML sources, and carries no Mermaid

**Decided.** `README.md` is rebuilt around 17 illustrations: six navigation buttons, `problem`, `daily-guide-card`, `pack-anatomy`, `workflow`, five `scenario-*` strips, `family-map`, `multi-pack`. Each is an `.item` in an HTML page under `assets/source/` (`shared.css` tokens, `shared.js` reading `?theme=dark`, the element id is the output name), screenshotted at 2x CSS scale and finished by `assets/source/finish.py` (rounded corners, border, lossless WebP through Pillow, run as `uvx --from pillow python -I`). Each ships as `<name>.webp` and `<name>-dark.webp` under `assets/`, chosen in the README by `<picture>` with `prefers-color-scheme`; 34 files, 3.7 MB, each under 300 KB. `banner.png` and `assets/source/banner.html` are untouched and light only. The navigation row and the Daily Guide card are images inside `<a>`, one image per link, because GitHub has no image map. Mermaid is removed: the workflow exists as `workflow.webp`, whose `alt` text narrates every node and edge, beside the branch table and the trap table. Section order: banner and navigation, problem, install, Daily Guide, pack, workflow, scenarios, skills, multi-domain, reference. The agent-selected table, the commit table, and the directory layout sit in `<details>`. `tests/test_readme_assets.py` has one case per skill: `data-skill="<skill>"` appears in `assets/source/family-map.html`. A README identifier-shaped token must resolve to a heading (`tests/test_packs.py`), so the example identifiers of the fictional `avatar-rollout` pack appear inside images only.

**Why.** The banner was the only visual; a first-time reader crossed about ten text sections to learn the problem, the order, and which skill fits. HTML rendering keeps the banner's Outfit and JetBrains Mono. Minimum 18 CSS px at a 1200 px stage shows about 12 px at the 830 px README column.

**What breaks if ignored.** A skill added without a chip leaves the family map silently incomplete, caught by the test. A README that cites an example identifier fails `test_packs.py` because the token names no heading; this happened once, in the `alt` text of `pack-anatomy`.

**Accepted cost.** The workflow now lives in the README image, the help guide Mermaid, and the Daily Guide, with no comparison between them (extends BLD-D43). Images are shot by hand: an edit to an HTML source changes nothing shipped until both themes are re-shot, and only the HTML source is tested, never a WebP against it. A reader without image support gets `alt` text and two tables, no flowchart text. Each re-render adds up to 3.7 MB to history. The `<picture>` selection and WebP rendering were not observed on github.com; the files were decoded here only. Banner has no dark variant: `logo.png` has a white ground blended with multiply.

**Rejected: SVG.** GitHub does not load web fonts for an SVG used through `<img>`, so the fonts fall back (platform behaviour, not tested here).

**Rejected: PNG.** Same pixels as the lossless WebP at a larger size; the PNG size was not measured.

**Rejected: one light image with a border.** Halves the shots; the user chose a dark variant of every image.

**Rejected: a render script.** Needs Playwright and a browser download from every contributor; the user chose a manual procedure written in each HTML source header.

**Rejected: shields.io badges for navigation.** Every viewer's browser requests a third-party service.

**Rejected: Mermaid kept in `<details>` as the text form.** The user chose to remove it.

**Rejected: a test that every README image exists.** The user dropped it.

## BLD-D51: `onboard` shows progress and what waits on the user as visuals, and drops the file record and the unresolved-reference section

**Decided.** `baselinedocs-onboard` `Output` is six sections: `Needs you now`, `Progress`, `Doc pack introduction`, `Next actions`, `Pack map`, `Caveats`. `Needs you now` is a card of one to three items the pack records as waiting on the user. `Progress` per pack, ordered by `updated` newest first: a badge line, a bar and a strip of recorded phase statuses (fixed chips: complete, active, blocked, draft, planned, other), a four-column table of the phases not complete plus the last one recorded, a three-column board (`Needs your decision`, `In progress`, `Waiting`), and open risks. `Pack map` draws the index's recorded edges as boxes and arrows, only for a multi-pack scope with an edge or coupling note. `Caveats` holds at most one `Not read:` line and one line per `bldh.sh check` FAIL or WARN, and is omitted when empty. Step 4 enumerates the scope silently; no file list and no line counts are reported, and the size gate still presents the total when it stops. `Unresolved references` as a section is gone; step 9 still notes the references and the Reading Rule that an answer touching one is unbacked stays. Counting recorded statuses is describing; a percentage, a forecast, or "on track" is assessing and stays forbidden. Terminal visuals are Unicode and emoji text; Mermaid appears only in an HTML page rendered when the user asks, which writes a file and is published only on request. The visual rules live in `SKILL.md`, not in `report-style.md`.

**Why.** The user wants a reader to see what is going on and not tire on a wall of text; five sections of headings, tables and bullets were still read line by line. A fixed chip vocabulary makes a report read the same every run. Sorting by `updated` puts the pack that changed last first. Detail only for incomplete phases keeps a pack with 21 phases to one strip plus a short table.

**What breaks if ignored.** The report goes back to text a reader scans for the answer, and a long pack renders a table row per finished phase.

**Accepted cost.** The user can no longer see which files were read, so a short read is visible only through the size gate. A reference left unread now shows as one line and no quotation, so an answer leaning on it is checked against a summary of the gap, not against the quoted passage. `Not read:` also names an exclusion such as retained source material, which BLD-D34 had removed; it sits inside the one line the user kept. Emoji and box-drawing width differ across terminals and fonts and were not observed on a host other than this one. A chip is chosen from the status word the pack records, so a pack whose word matches none shows `❔` with its own word. The HTML page and Mermaid path were not run. No host has selected the changed skill.

**Found by running it.** A subagent ran the skill on a 4-document pack of another repository (755 lines read, 0 FAIL, 2 WARN) and reported four defects, now fixed in `SKILL.md`: an item with no identifier forced an invented code (`DMS-Q-DNS`), which reads as the pack's own, so such an item is named by a short phrase; `Waiting` required a "blocked on" record the pack did not hold, so it shows a dash without one; an unlabelled continuation passage and a stale labelled `Next action` conflicted, so the passage counts and a conflict shows both and goes to `Caveats`; the card repeated `Next actions`, so it carries a label only. The same run found the gloss rule produced bullets under each table two to three times longer than the table, so a gloss now sits in the cell and no bullet block follows a table. Also added: ties keep recorded order, "recorded against" is defined, `updated` is the newest among the pack's documents, and a link or token in a pack is never reproduced. A second run on the same pack measured 89 lines (`Progress` 38, `Next actions` 17), no cell over 6 words, one text line under a table, and read the first two sections at a glance, with `Progress` still densest. It reported the phase table unbounded (8 rows), 6 question identifiers in one row because the rule counted citations, about 9 dated continuation passages with no rule for which counts, a stale `Next action` with no rule for it, and risks with no recorded state. Fixed: the phase table holds at most five rows (blocked and active, the nearest not started, the last recorded) and at most two question identifiers per row, counting only questions the phase waits on; only the newest continuation passage counts and a next action it contradicts is stale and goes to `Caveats`; risks are listed only when recorded as not mitigated; a contradiction between documents is a `Caveats` line. The user then removed the two caps only, five rows and two question identifiers per row: the table still holds the phases not complete plus the last recorded, and still counts only questions the phase waits on, with no cap on either. A pack with many incomplete phases returns a long table. The report was not run a third time: the pack contradicts itself in several places, so a third measurement would be skewed, and whether the fixes shorten it is unobserved. `Next actions` and `Caveats` were reported as still the densest parts, and the instruction-preservation rule of BLD-D32 keeps `Next actions` long.

**Rejected: remove `Unresolved references` and its rules with no trace.** An answer leaning on an unread document then reads as backed; the user kept one line.

**Rejected: keep the rule silent and print nothing.** The gap surfaces only if the user happens to ask about the unread passage.

**Rejected: an HTML Artifact on every run.** Writes a file, sends the pack's content to claude.ai, and does not run on a host without it.

**Rejected: Mermaid in the conversation.** A terminal shows it as source text.

**Rejected: the visual rules in `report-style.md`.** The file is loaded on every run of 16 skills and only `onboard` draws these.

**Rejected: a percentage or a completion forecast.** It assesses, which `onboard` does not do.

**Rejected: a table row for every phase.** A pack with 21 phases returns to the wall the change removes.

## BLD-D52: `scripts/release.py` stamps, tests, commits and tags in one commit on the maintainer's machine, and `release.yml` only verifies

**Decided.** `scripts/release.py vX.Y.Z` refuses unless the branch is `main`, the tree is clean, and the tag exists neither locally nor on origin; then it runs `stamp_version.py`, runs the suite, commits `release: vX.Y.Z`, tags that commit, and prints `git push origin main` and `git push origin vX.Y.Z` without running them. A failing suite or a missing `uvx` reverts the stamp and commits nothing. `stamp_version.py` gains `--check vX.Y.Z`, which writes nothing and exits 1 when any `SKILL.md` carries another version. `.github/workflows/release.yml` runs `--check` and the suite on a tag push, with `contents: read` and no push. Tags up to `v3.2.1` stay on the commit before their stamp. `AGENTS.md` `Releases` and the `README.md` version line describe the new order. This amends the stamping step of BLD-D45 and leaves its single family-wide `version:`, the semver tag, and the test unchanged.

**Why.** Under BLD-D45 the tag sits on the commit before the stamp, so a checkout of the tag shows the previous version. That produced a real failure: the `baselinedocs-self-upgrade` fallback cloned the tag and installed `3.1.0` on 17 folders (BLD-D49). Stamping before tagging puts the tag on the tree it names, so a clone of the tag is correct, the bot commit and the `git pull` after it disappear, and the workflow no longer needs write access.

**What breaks if ignored.** Each consumer must remember to read `main` and not the tag, and each release leaves local `main` behind until a pull.

**Accepted cost.** A maintainer who runs `git tag` by hand and pushes it skips the stamp; the workflow then fails after the tag is public, and the repair is to delete and re-push the tag, which rewrites a published tag. Nothing server-side prevents it. The push is three commands, not two. `release.py` reaches origin once, for `git ls-remote`, and skips that check when origin is unreachable. The commit and tag path of `release.py` was not run, only the refusal on a dirty tree; `--check` has tests. `release.yml` has not run in its new form. The stamp check in the self-upgrade skill stays, for tags cut the earlier way.

**Rejected: keep the workflow stamping after the tag (BLD-D45).** Produces the tag on the earlier commit and the failure above.

**Rejected: a `workflow_dispatch` that stamps, commits and tags.** Tag matches its tree, but keeps a bot commit and write access, and replaces the `git tag` step the maintainer chose to keep.

**Rejected: the workflow moves the tag onto the stamp commit.** Rewrites a published tag on every release.

**Rejected: `release.py` pushing.** A push is outward-facing and the maintainer decides it.

**Rejected: rewriting the existing tags onto their stamp commits.** Rewrites published tags that installs already reference.

## BLD-D53: the commit skills leave this repository for their own, with the history of their paths

**Decided.** `commit-composer`, `commit-composer-max`, `contract/commit-convention.md`, `contract/commitkit.sh`, `tests/test_commit_skills.py` and `tests/test_commitkit.py` are removed from this repository. They live in the `commit-composer` repository (`C:\.repos\Personal\commit-composer`, personal account), created with `git filter-repo` so the history of those paths carries over, with the same release script, stamp script, workflows and a pack of its own. Initial version there `1.0.0`. The `AGENTS.md` section `The commit skills`, the README `Commit Skills` block and its mentions, the `Beside the pack` card of `assets/source/family-map.html`, the commit entries of `docs/onboarding/baselinedocs-daily-workflow.html` and `commit_skill_dirs()` in `tests/helpers.py` are removed. This repository's history is unchanged.

**Why.** The skills read no pack contract, report style or `bldh.sh`, and every family test skipped them by folder name, so what tied them to the family was one install and one CI run. Separate repositories give each its own release number, so a commit-skill fix is not a family release and a family install no longer brings a skill the user may not want.

**What breaks if ignored.** Two unrelated release cadences stay under one version, and only a `--skill` install separates them.

**Accepted cost.** A machine that installed the skills from this repository keeps the folders: `baselinedocs-self-upgrade` upgrades only `baselinedocs-*` skills and never removes one (BLD-D49). The user chose to ignore it. Both `family-map` images were re-shot without the commit card, so the right-hand column now ends higher than the left. The `commit-composer` repository's `.github/workflows` have not run.

**Rejected: keep a copy here.** Two canonical sources for one convention drift, and no test compares across repositories.

**Rejected: copy without history.** Drops the history of the convention and tests, which carry the measured findings of BLD-D48.

**Rejected: leave a pointer to the new repository in the README.** The user chose complete removal.

## BLD-D54: the contract, report style and `bldh.sh` live once, in a `baseline-core` skill every other skill requires

**Decided.** `baseline-core` is a skill holding `references/pack-contract.md`, `references/report-style.md` and `scripts/bldh.sh`, the only copies. Every other skill reads them from there and ships none. The gate sentence in each `SKILL.md` stays, repointed at `baseline-core`, and fails closed: when `baseline-core` is not installed the skill stops, names it, and neither writes nor reports on a pack. The installer line in the README and `baselinedocs-self-upgrade` install and upgrade `baseline-core` together with any family skill. `baseline-core` carries the shared `version:` and is stamped by the release. `upgradekit.sh` stays in `baselinedocs-self-upgrade`.

**Why.** One definition has one place to edit, so the byte-identical copies, the `TOOL_SKILLS`, `CONTRACT_SKILLS` and `REPORT_STYLE_EXEMPT` sets, and the resync step after every contract edit disappear.

**What breaks if ignored.** Nothing breaks by leaving the copies, they cost a resync. The new arrangement breaks when a skill is installed without `baseline-core`: it loses the contract, which is the historical `adopt` to `init` bug that the gate now turns into a stop rather than a silent skip.

**Accepted cost.** A single-skill install is no longer self-contained. The path to `baseline-core` depends on the host's install layout.

**Rejected: keep the copies and rename the canonical folder to `baseline-core`.** Safest for a lone install, and the user chose to give up that guarantee for one place to edit.

**Rejected: a `baseline-core` skill beside the copies.** Adds a place to keep in sync and removes no duplication.

## BLD-D55: `baseline-academic-core` is a second shared core, read only by the `baselinedocs-academic-*` skills

**Decided.** `baseline-academic-core` holds `references/academic-contract.md` (lesson format, citation rule, anonymization rules), the only copy. The `baselinedocs-academic-*` skills read it from beside their own folder, as they read `baseline-core`, and stop when either folder is missing. It is a second exception to the rule that a skill never requires a sibling's content, after `baseline-core`. It carries the shared `version:`, is stamped by the release, and is found and upgraded by `baselinedocs-self-upgrade` only in an agent folder that holds an academic skill. Pack documents are still read through `baseline-core`.

**Why.** The lesson rules are used by one sub-family. In `baseline-core` they would load into every pack-writing skill that never uses them, and a copy in each academic skill drifts, which is the BLD-D54 problem.

**What breaks if ignored.** An academic skill installed without `baseline-academic-core` has no citation or anonymization rule, and would build a page from memory. The gate turns that into a stop.

**Accepted cost.** An academic skill needs two sibling folders, `baseline-core` and `baseline-academic-core`.

**Rejected: put the lesson rules in `baseline-core`.** Every pack-writing skill would load rules only a lesson needs.

**Rejected: a copy of the lesson rules in each academic skill.** The copies drift, as the pack contract's copies did.

## BLD-D56: `bldh.sh` reads a pack document by its `document` field when the filename has no pack prefix, and a bare filename is a WARN

**Decided.** `list_files` also accepts `introduction.md`, `roadmap.md`, `hallucination.md`, `sourcecode.md`, `useguide.md` and `index.md` when one of the first 12 lines starts with `baseline_schema:`. Such a file takes its document role from the filename and then from its `document` field. `filename-mismatch` is a WARN when the file is named `<document>.md` and a FAIL for any other name. `contract/pack-contract.md` is unchanged: it still names `<prefix>.<document>.md`.

**Why.** A field report (2026-10-28, packs `atlantic-ingress` and `solace-broker-core` and the Solace index) found `check` and `next-id` answering `no baseline documents` on packs whose files are named `introduction.md`, so the writer gate (run `check` after every write, allocate with `next-id`) could not run and the index rows and headings went unconfirmed. The role is already in the frontmatter, which `check` reads anyway.

**What breaks if ignored.** The gate is unrunnable on every pack written before the filename shape was fixed, so identifiers are allocated from memory and a save is reported unchecked, the failure BLD-D46 exists to stop.

**Accepted cost.** A bare-named file with no `baseline_schema` line is not listed, so `check` cannot flag its missing frontmatter. Every file of a legacy pack carries one WARN. Nothing renames the files.

**Rejected: rename the files to the contract shape.** `bldh.sh` never writes (`AGENTS.md`), and the packs belong to other repositories.

**Rejected: accept any `.md` file that has baseline frontmatter.** Reads the head of every markdown file under the target, including site and wiki pages.

**Rejected: accept the six bare names with no frontmatter test.** `index.md` and `roadmap.md` are common outside a pack, and `check` would FAIL them for `missing-frontmatter`.

**Rejected: keep `filename-mismatch` a FAIL.** Fires on every file of a legacy pack, the cost BLD-D47 recorded for `directory-mismatch`.

## BLD-D57: a callout group may point at a pack in another repository, and the other repository holds a back-pointer

**Decided.** The table stays in the one repository the user works from. Before the first row that points elsewhere the skill asks the user, and the section states the permission. The other repository is named by its absolute path in a bullet under the table, never in a cell. Every element a row points at there is read in full first. That repository's initiative index, or its `introduction` when it has no index, gets a `## Callout Group: <Name>` section with the `Temporary` sentence, the deletion condition and one bullet naming the repository that holds the table, with no table. The back-pointer is a separate write, asked for separately and checked with `bldh.sh check` there. Retiring the group deletes both sections.

**Why.** A field report (2026-10-28) built a group spanning two repositories and the skill had no case for it, so the path form and the permission note were improvised. A group found from one repository only leaves the other repository's reader with no sign that the labels exist.

**What breaks if ignored.** Each cross-repository group is improvised differently, and a retired group leaves a dangling locator in the repository nobody was looking at.

**Accepted cost.** An absolute path is valid on one machine only. The back-pointer repeats the deletion condition in a second repository with nothing to compare it against, and retirement must reach both. The back-pointer's shape is the skill's choice, not stated in the report.

**Rejected: a path relative to the table's repository.** Assumes the two clones sit in a fixed layout.

**Rejected: refuse a group that crosses repositories.** The shorthand then cannot cover work spanning two repositories, the case that arose.

**Rejected: copy the other repository's rows into this table.** Stores content, which BLD-D38 forbids.

**Rejected: a full table in each repository.** Two tables to keep and two to retire.

## BLD-D58: a pack element names its work ticket with a `**Ticket:**` line under its heading, never in frontmatter

**Decided.** `contract/pack-contract.md` section `Work tickets`: an optional `**Ticket:** [<key>](<url>)` line directly under any heading, in any document; a task bullet or table row ends with `Ticket: [<key>](<url>)`; an element without its own line inherits the nearest enclosing heading's ticket. Tracker-neutral: `<key>` is the tracker's identifier verbatim. A ticket is recorded only when the user named it or the thread established it. `bldh.sh` skips identifier matching on a `**Ticket:**` line and WARNs `ticket-format` when an item is neither a bare key nor `[key](url)`. `init`, `save` and `run` write or carry the line, `brief` and `onboard` report it, `onboard` reproduces its URL, and the academic contract drops it from a shared lesson.

**Why.** A user report (2026-10-29): work tracked in Redmine needed each commit to reference its ticket, and the packs had nowhere to say which phase belonged to which ticket, so the reference lived in prose and in the user's memory. A commit skill reading the pack needs one fixed form to find it.

**What breaks if ignored.** Each pack invents its own ticket form, no tool can read it, and a commit is filed against the ticket an agent guessed from prose.

**Accepted cost.** A ticket key shaped like a pack identifier in a task suffix is still counted as a pack identifier; only the label line is exempt. `ticket-format` checks the form, not that the ticket exists.

**Rejected: a frontmatter field.** One pack covers many tickets, so a pack-wide field assigns every element to one; it is also a schema change under BLD-D45 and fails `frontmatter-key-unknown` in every existing check.

**Rejected: the ticket key inside the heading text.** A heading is an anchor and a table-of-contents row; a key there changes the anchor whenever the ticket changes, and a key of that shape would be read as the heading's own.

**Rejected: roadmap only.** A decision or an open question can belong to a ticket that no phase carries.

## BLD-D59: co-work mode joins the family as `baselinedocs-cowork`, with its rules in `baseline-core/references/cowork-contract.md`

**Decided.** Adopt the project skill `baselinedocs-cowork-mode` (Atlantic repository, commit `2733aba`, never enabled on a pack) as `baselinedocs-cowork`, a user entrypoint (`allow_implicit_invocation: false`) holding the owner's work only: enable, assign, fold, disable, chosen from pack state and the request as `callout` does (BLD-D38). `join` becomes a contract rule: a reader of a co-worked pack reads its config, `onboard` reports ownership, `load` holds it silently. `checkpoint` becomes `save` writing the co-author's journal. The rules live in `baseline-core/references/cowork-contract.md`; `pack-contract.md` carries one gate sentence: when the pack holds `<prefix>.cowork.md`, read the cowork contract in full before writing or reporting it. `bldh.sh check` prints a reminder on such a pack, and `recall` re-reads the file. Files: config `<prefix>.cowork.md`, journal `<prefix>.cowork.<handle>.md`; a handle never equals a document name. Write regions are named by document role, not heading text. Every author, owner included, holds a bounded identifier range; `next-id <dir> <KIND> --author <handle>` allocates inside it. Under a heading the label block is `**Ticket:**` then `**Owner:**`. The Authors table holds handles and emails already present in `git log`. Git rules kept: small commits, `git pull --rebase` before push, the later pusher keeps the other author's region as pushed.

**Why.** Two authors on one pack conflict on frontmatter, the next-action section and the index tail, and two authors allocating the same next identifier merge cleanly into an ambiguous citation. The source skill read the contract from `baselinedocs-save/references/`, gone since BLD-D54; `packtool` FAILs `## Open questions - <Name>` (section matched exactly) and its `next-id` and `identifier-gap` ignore ranges; its write gate sat in a skill body, which a compaction removes (BLD-D40); its files carried no frontmatter, so readers excluded them as source material.

**What breaks if ignored.** Every co-author save fails the BaselineDocs Harness gate, an owner's `next-id` lands in a co-author's range, and after a compaction a writer edits another author's region with nothing stopping it.

**Found by running it, 2026-10-31.** Two clones of a local bare repository with two git emails wrote one scratch pack and pushed to one branch. Owner and co-author each added a decision and a question in their own regions: `git pull --rebase` merged with no conflict, `check` printed 0 FAIL, and `next-id --author` returned decision number 4 for the owner and 201 for the co-author after the merge. When both authors appended an index row after the same last row (the owner's new question, the co-author's new rows), the rebase stopped on a conflict at the index tail, and `check` still printed 0 FAIL on the conflicted file. Two changes followed: a co-author's index rows live in a table of their own under a `### <Name>` heading inside `## Entry index`, and `check` FAILs `merge-conflict-marker`. With the per-author table the same adjacent scenario merged clean.

**Rejected: port the skill as it is (H1).** Leaves the BaselineDocs Harness FAIL and the range-blind `next-id`.

**Rejected: leave it in Atlantic (H3).** Already broken against `baseline-core` and owned by nobody.

**Rejected: five modes in one skill.** Merges a read-only report into a writer, which SC-D1 forbids, and selects by argument, which BLD-D39 rejected.

**Rejected: the rules inside `pack-contract.md`.** Loaded on every run of every writer for a mode most packs never use.

**Rejected: a third core skill for the rules.** Every writer needs them conditionally, so a separate core adds a folder to install and a way to be missing; BLD-D55's case was a sub-family only.

**Rejected: commit scope `docs(<pack>/<handle>)`, or moving the git rules into `commit-composer`.** The author is already in git's author field and `commit-composer` already writes `docs(<pack>)`; moving rules there would make the family depend on a repository BLD-D53 separated. The Terraform slice rule is Atlantic's own and moves into its pack.

**Rejected: journal named `<prefix>.checkpoint.<handle>.md`.** Collides with the phase checkpoint of BLD-D4.

## BLD-D60: `baseline_schema` 3.0 adds the `cowork` document, and a 2.0 pack is warned, upgraded only with consent

**Decided.** Schema `3.0` adds `cowork` to the `document` values. `bldh.sh check` accepts `2.0` and `3.0`; a `2.0` document draws WARN `schema-outdated`, and an agent seeing it tells the user the pack format is older than the installed family and may need an upgrade. Nothing upgrades a pack without the user's consent.

**Why.** The user ranks co-work mode as a major change beside the work ticket line (BLD-D58), so the schema gets a major number even though the change is additive.

**What breaks if ignored.** A FAIL on `2.0` would block every writer on every existing pack in every repository at once; silence would leave an old pack's readers unaware of the format they lack.

**Rejected: `2.1`.** Semver-correct for an additive change; declined by the user.

**Rejected: the editing writer upgrades the pack automatically, as BLD-D42 retrofits an index.** The user wants the upgrade to be their decision.

**Rejected: require `3.0` everywhere.** Breaks every pack in other repositories on install.

## BLD-D61: `baselinedocs-recall` merges into `baseline-core`, and both core skills load their rules when selected

**Decided.** `baseline-core` and `baseline-academic-core` become rule loaders that an agent selects on its own (`allow_implicit_invocation: true`) and a user calls by name; display names `Baseline Docs: Core` and `Baseline Docs: Academic Core`, without `Internal`. Selected, `baseline-core` reads `references/pack-contract.md` and `references/report-style.md` beside its own `SKILL.md` in full, and `references/cowork-contract.md` when the work is on a pack holding `<prefix>.cowork.md`; gives the absolute path of `scripts/bldh.sh` and requires, for the rest of the session, `check` after every pack write and `next-id` for every new identifier; names the interrupted baselinedocs skill to invoke again after a compaction; replies "Sẵn sàng." / "Ready." and stops. Selected while a baselinedocs skill is running with its instructions still in context, it reads the files and that skill continues. `baseline-academic-core` reads `references/academic-contract.md` and the two `baseline-core` files the same way. `baselinedocs-recall` is deleted; its trigger vocabulary (recall, reload, re-read, after a compaction, the agent forgot the rules) moves into the `baseline-core` description. Neither core reads or writes a pack, and every other skill still reads their files from `<core-dir>` without selecting them. SC-D23 records the merge against SC-D1.

**Why.** The user selects `baseline-core` to hold the contract during pack work that runs no workflow. Its description said "not for direct use" and its body "there is nothing to run", so the agent skipped the skill, guessed a path among three copies on this machine (two agent installs and this repository's source), and read the files without the read-in-full rule or the co-work condition. `recall` held exactly that read, but its description named only compaction, so neither the user nor the agent connected it to the request. The user wants the agent to select the loader on its own rather than wait to be named.

**What breaks if ignored.** Free-form pack writes run on a contract read in part or from another version, and no `check` runs after them, because the only sentence requiring it sits in the writer skills' bodies.

**Accepted cost.** A machine upgraded in place keeps its `baselinedocs-recall` folder, because the installer and `baselinedocs-self-upgrade` never delete one. It still works, since it reads the current `baseline-core` files, and competes for the same trigger until the user removes it.

**Rejected: R1, `baseline-core` loads its rules only when the user names it, `recall` kept.** Two skills with one post-state, split only by who starts them; the agent still cannot select the loader for free-form work.

**Rejected: R2, widen `recall` and route `baseline-core` to it.** A user who names `baseline-core` is told to name another skill, and an agent skipping the routing still guesses the path.

## BLD-D62: two skills merge only when a two-condition test holds

**Decided.** Merge two skills only when both hold: their trigger space overlaps in a way that survives a good-faith rewrite of both descriptions, and their bodies produce the same post-state. Nested concepts merge; nested wording gets rewritten.

**Why.** Without the rewrite clause the test fires on a description defect: `audit-drift` and `audit-claims` once read as near-synonyms, and renaming separated them, while "one specific closed decision" sits literally inside "one or more", so `sync-decision` folded into `sync-decisions`.

**What breaks if ignored.** Without the rewrite clause, any two carelessly described skills look mergeable and a real distinction is destroyed to fix a text problem. Without the post-state condition, a read-only reporter is merged into a writer, erasing a safety boundary the user can see.

**Rejected: pointer reachability**, a skill named by no other skill's prose should be reached by a pointer rather than compete for a description match - description match is a first-class host selection mechanism, and whether another skill names it is an artifact of who wrote what. A skill nothing points at may be missing a pointer; that is never evidence it is unnecessary.

**Rejected: merging by family prefix**, one skill each for the sync, audit and maintain families - a prefix is a naming artifact, not a property of the operation, and `maintain-split` shares no post-state with `maintain-compact`.

## BLD-D63: a skill reads the contract when it writes a pack, reads one in full, or loads the rules

**Decided.** A skill gates on `pack-contract.md` when it writes pack files, when it reads every document in full and reports placement (`onboard`), or when loading the rules is its whole job (`baseline-core` as a loader). `brief` and both `audit` skills do not. Each gate sentence is worded for what the skill does: before a write, or before reporting pack state.

**Why.** Writing makes placement a decision, a full read makes it checkable; a reader without the role list sees only two statements that literally disagree, never correct content in the wrong file. A write-worded gate in a skill that never writes has a precondition it cannot meet and teaches the agent to treat gates as decoration.

**What breaks if ignored.** An `onboard` run once reported its absent contract as an unreadable file and concluded every future write into the pack was blocked; both halves were wrong, and the two available repairs, adding the contract to skills that must not have it or skipping the gate, are both wrong too. A partial reader holding the contract reports conformance it never checked.

**Rejected: gate only the writers** - leaves the only full reader unable to report misplaced content.

**Rejected: gate every read-only skill** - `brief` reads nothing in full, and neither `audit` skill compares placement.

**Rejected: a separate placement-audit skill** - the detect cell for a pack against itself is already held by `onboard` and `brief`, and a partial read cannot answer it.

## BLD-D64: report style is its own asset, separate from the contract

**Decided.** `report-style.md` governs what the agent says to the user, not what it writes into a pack, and every skill gates on reading it before it reports. It is a separate file from `pack-contract.md`, and the rule lives in the shipped asset, not only in a user's own instruction file.

**Why.** The two files have different audiences: `brief` must not hold the contract (BLD-D63), yet it cites identifiers in every report. A rule placed only in per-user instructions gives one installer the behavior and every other installer the model default.

**What breaks if ignored.** Folding report style into the contract either hands `brief` the role list or leaves the cheapest conversational skill outside the conversation rule. A bare identifier in a report costs the reader a scroll or a question, invisibly to the agent producing it.

**Rejected: state it in the user's global instructions only** - works for one user on one machine, which defeats shipping a skill.

**Rejected: a section of `pack-contract.md`** - one fewer file, wrong on audience.

## BLD-D65: `load` and `onboard` route by task across several indexes, and read an oversized journal by entry

**Decided.** `baselinedocs-load` has two modes. Direct: the user names one or more packs, they are loaded as named, the reply is the one word of BLD-D39. Smart: the user says smartloading or dynamic loading, or gives only initiative index files and names no pack; the agent reads each index, selects packs on an index sentence that ties them to the user's task, and replies with the word plus one manifest table (pack, `full` / `entry scope` / `not loaded`, the quoted evidence or reason). More than one index is allowed, in different repositories, each routed on its own. A callout group row counts as routing evidence and may point into another repository (BLD-D57). A restriction the user states removes packs before matching. A dependency edge never selects a pack. `baselinedocs-onboard` takes the same task routing, multi-index input and entry scope; its `Caveats` `Not read:` line carries the manifest's job. The size gate gains a narrowing order: fewer packs, then entry scope for an oversized `hallucination` only. Entry scope reads the `## Entry index` in full, picks entries whose row ties to the task, adds every entry a picked row's status names as amending, superseding or reversing it, and reads each picked entry in full, located with `bldh.sh outline`. Amends BLD-D12 (routing evidence is now also an index sentence tied to the stated task) and BLD-D39 (the one-word output holds only in direct mode).

**Why.** A user starting a task often knows the initiative, not which pack it lives in, and a task can span two repositories (an Atlantic index and a Solace index for one connection failure). BLD-D12 allowed a skip only when the index marked exactly one pack in progress, so the agent asked every time. The size gate offered only "ask" or "read the whole file", so one 280 KB journal (1696 lines) removed a whole pack from the load, and the user was told nothing, because BLD-D39 forbade output.

**What breaks if ignored.** The agent either loads every pack of every index and trips the gate on each run, or stops to ask a question the user's own task already answers; and a journal too large to read whole is dropped silently, leaving an agent that believes it is primed on a pack it never read. Without the manifest, the user cannot tell a chosen pack from a skipped one.

**Accepted cost.** Smart mode adds a table the direct mode never prints, and entry scope leaves unpicked entries unread, so an answer that turns on one is unbacked (BLD-D10). Entry scope reads index rows as locators and trusts the `About` and `Status` columns to be maintained; a journal in the older heading style with no status column gets picked by subject alone, which the skill forbids guessing, so such a journal goes back to the ask.

**Rejected: load every pack of a given index when the user gives only the index.** Spends the context an index exists to conserve and trips the gate on every real initiative (BLD-D11).

**Rejected: select a pack by dependency edge, or by which pack looks most important.** An edge is status, not reading order (BLD-D14), and importance is the guess BLD-D12 blocks.

**Rejected: a `--smart` flag.** Flag parsing varies across hosts, the reason BLD-D39 rejected a `--silent` flag on `onboard`.

**Rejected: skim the headings of an oversized journal.** Reading part of a selected document and believing it read all of it is the failure BLD-D10 designs out; entry scope is a declared scope with whole entries, not a partial read.

**Rejected: entry scope for `roadmap` and other documents.** Only a `hallucination` carries a mandatory entry index and identifier headings (BLD-D42), so only there can a picked entry be located with certainty.

**Rejected: always print the manifest.** Direct mode names the packs itself; a table there is the overhead BLD-D39 exists to remove.

## BLD-D66: the user closes a decision, and a Why or rejected alternative carries a source tag

**Decided** (user, 2026-11-09). A closed decision is closed only on the user's own words; its Decision line names who decided and the date. Every Why and every rejected alternative ends with `[user]` (the user stated or confirmed it) or `[agent]` (the agent wrote it, not confirmed); an untagged one in an older entry reads as `[agent]`. A choice between alternatives the user has not ruled on is an open question with a `Recommendation`. The rule sits in `pack-contract.md` for every pack-writing skill, and `baselinedocs-init` step 7 states the open-question half, replacing "record unresolved decisions only when evidence and business context do not support a safe choice". `[user]`

**Why.** The user reported that init made arguments on its own, the user then had to reject them to state their own, and one choice ended as two decisions. `[user]`

**What breaks if ignored.** An agent's argument sits in a closed entry looking as approved as the user's, so the next reader treats an unchecked rejection as settled and does not re-propose a path the user never ruled out.

**Rejected: keep "record unresolved decisions only when no safe choice exists".** It leaves the agent to judge what is safe and close the entry itself, the behavior the user reported. `[user]`

**Rejected: tag every existing entry retroactively.** The user ruled labeling old packs unnecessary; an untagged older entry reads as `[agent]`, which is the safe default. `[user]`

**Enforcement (user, 2026-11-09).** `bldh.sh check` warns `decision-without-source-tag` on a decision entry with no `[user]` or `[agent]` anywhere in its body, and exempts an entry whose index status begins with `Lesson`. It is a warning, not a failure: every older pack lacks the tags, and the script cannot parse which clause a tag belongs to, so it checks the entry as a whole. Case: `tests/test_bldh.py`. `[user]`

## BLD-D67: `bldh.sh check --quiet-known` hides the two WARN rules a settled pack keeps

**Decided** (user, 2026-11-09, option b of three). `sh bldh.sh check <dir> --quiet-known` omits the WARN findings of rules `directory-mismatch` and `decision-without-source-tag`, counts them, and ends its summary line with `(N known WARN hidden)`. It accepts no other flag; FAIL findings and every other WARN rule print as before and the exit status does not change. `[user]`

**Why.** A readable folder title and older untagged decision entries (BLD-D66) are accepted, so a settled pack keeps those two WARN for good: 37 of the 39 WARN on a real pack, which buries a new WARN that an edit has just caused. `[agent]`

**What breaks if ignored.** A new WARN such as `identifier-gap` or `unresolved-citation` sits among dozens of accepted ones and the check stops being read.

**Rejected: a baseline file listing the known findings (option a).** It keeps a genuine finding of the same rule visible, but adds a tracked file per pack that must follow every edit. `[agent]`

**Rejected: leave the WARN as they are (option c).** The noise is the problem being fixed. `[agent]`

**Cost.** The flag also hides a genuine `decision-without-source-tag` on a new entry, so a pack edit that adds a decision is checked without the flag. Case: `test_quiet_known_hides_only_the_two_settled_warn_rules` in `tests/test_bldh.py`. `[agent]`

## BLD-D68: a closed decision is changed in place when the user orders a direct change

**Decided** (user, 2026-11-15). When the user orders a direct change to a closed decision, the entry is rewritten in place under the same identifier: Decision, Why and What breaks carry the new choice, the old choice becomes a `Rejected` line with its reason, and the index row and every citation follow in the same edit. No second entry overrides it and no `superseded` status is used. Without that order the entry stays and a new decision records the change, the old index status saying it was reversed. The rule sits in `pack-contract.md`, and `baselinedocs-sync-decisions` points to it. `[user]`

**Why.** In a pack written before the first line of code, an agent that added a decision to override an earlier one and marked the earlier one `superseded` left two entries for one choice, and the user had to ask for the old one to be edited directly. `[user]`

**What breaks if ignored.** A pack still at its starting point fills with chains of overriding entries that a reader must follow to find the live choice, and citations point at entries that no longer hold.

**Rejected: always edit in place.** After work has relied on a decision, rewriting it erases the reason the work took its shape; the in-place edit applies only on the user's order. `[agent]`

**Rejected: always add an overriding entry.** It is the behavior the user reported, and it doubles the entries for one choice. `[user]`

## BLD-D69: `Rejected` and `What breaks` are recorded from the thread's evidence, never to fill a field

**Decided** (user, 2026-12-06). A closed decision always records what was decided and why. A `Rejected` line is written only for an alternative actually on the table in the thread: offered by the agent and declined, or named by the user; with none, no `Rejected` line, not even `none`. When the user gave no reason for passing over an option, its reason is `the user chose <X>`. `What breaks if ignored` is dropped when it only restates the Decision or the Why in the negative, as the Why already was under BLD-D36. Stated in `pack-contract.md`, `Required documents` and `Register`. Applies to entries written from now on. `[user]`

**Why.** A mandatory field makes the agent write it for an obvious decision, so the journal grows without value and the agent invents an alternative or a reason to satisfy the rule. Measured 2026-12-06: `Rejected` lines are 18.0% of this pack's journal and 17.3% of `academy`'s, `What breaks` 10.1% and 11.7%; 17 of this pack's 68 decisions carry no `Rejected` and lose nothing. Filler found: BLD-D14 and BLD-D7 reject by pointing back at the Why, BLD-D67 rejects the status quo with the Decision restated. `[user]`

**What breaks if ignored.** An invented `Rejected` line is a fence: the next agent will not propose that option again, so a valid choice nobody ruled out is blocked for good. The `[agent]` tag of BLD-D66 marks provenance but does not lift the fence.

**Rejected: keep the field mandatory and allow `Rejected: none`.** Still a line per entry, and still pushes the agent to look for something to fill it. `[user]`

**Rejected: keep `What breaks` mandatory.** Restates the Why on obvious decisions. `[user]`

**Rejected: a `bldh.sh` WARN for an invented rejection.** The script cannot tell a real alternative from an invented one. `[user]`

## BLD-D70: `baselinedocs-migrate` upgrades a pack's format, and `baseline_schema` is a semver revision bumped by every format change

**Decided** (user, 2026-12-06). Closes BLD-Q9. Add `baselinedocs-migrate`, a user entrypoint and pack writer: it reads a pack in full, detects each format drift by feature from `bldh.sh check` and a revision catalogue, reports a plan in three groups (`apply`, `ask`, `keep`), and after the user approves makes the edits and bumps `baseline_schema` last. The catalogue is `baseline-core/references/pack-revisions.md`, one row per revision with its detector, kind and migration. `baseline_schema` becomes `MAJOR.MINOR.PATCH`, a two-part value reading as `.0`; the current revision is `3.1.0`, covering BLD-D66, BLD-D68, BLD-D69 and this entry. Every format change bumps it in the same commit, at the level `AGENTS.md` `Pack format revisions` defines, and `tests/test_bldh.py` pins `bldh.sh`, the contract template, the cowork templates and the catalogue to one value. `check` warns `schema-outdated` on an older major or minor, `schema-newer` on a newer minor, and FAILs a newer major. `[user]`

**Why.** Each format change left older packs drifted and added migration debt, and no skill owned the move: BLD-D60 required consent for an upgrade but named no skill to perform it, `baselinedocs-self-upgrade` never touches a pack, and the BLD-D42 retrofit fires only inside a writer's edit. `baseline_schema` could not identify a revision: it moved once (`2.0` to `3.0`) while BLD-D42, BLD-D47, BLD-D56, BLD-D58, BLD-D66 and BLD-D69 changed the format with no bump, so rows before `3.1.0` are detected by feature, not by number. `[user]`

**What breaks if ignored.** Old packs stay drifted, every writer meets the drift mid-task, and a format change without a bump leaves the next migration unable to tell old packs from current ones. A catalogue row marked `keep` that a migrator applies anyway invents a `[user]` confirmation or drops a fact while rewording.

**Accepted cost.** An installed `bldh.sh` from before this entry FAILs any value other than `2.0` and `3.0`, so a pack written as `3.1.0` fails on a machine not yet upgraded; which is why it ships in the major release BLD-D71 names. Every existing `3.0` pack now warns `schema-outdated`. No host has run the skill on a real pack. `[agent]`

**Rejected: fold migration into `baselinedocs-maintain-compact`.** The user chose a new skill. `[user]`

**Rejected: do nothing and accept the migration debt.** The user chose a new skill. `[user]`

**Rejected: the name `baselinedocs-maintain-migrate`.** The user chose `baselinedocs-migrate`. `[user]`

**Rejected: a lifecycle skill selected on a `schema-outdated` WARN.** The user chose an entrypoint; BLD-D60 requires the user's consent for an upgrade. `[user]`

**Rejected: detect revisions by feature only, with no schema bump per change.** The user chose a bump per change with a level rule in `AGENTS.md`. `[user]`

## BLD-D71: co-work, schema 3.x and `baselinedocs-migrate` ship as family release `v4.0.0`

**Decided** (user, 2026-12-06). Closes BLD-Q8. The next family release is `v4.0.0`, cut with `scripts/release.py v4.0.0`. `[user]`

**Why.** An installed `bldh.sh` from `v3.4.0` FAILs any `baseline_schema` other than `2.0` and `3.0`, so a pack written under this release breaks the previous one, which semver numbers as a major; `3.5.0` would give an install no sign that its packs need a format check (BLD-D70). `[agent]`

**Rejected: `v3.5.0`.** The user chose `v4.0.0`. `[user]`

## Open questions

### BLD-Q1: can internal helpers be hidden at package level?

Package-level installation profiles would hide the lifecycle skills more completely than the naming prefix and the Codex-only policy field manage today. Deferred because Skills.sh does not currently provide a portable hidden-skill category, so there is nothing to build against.

The trigger to reopen: a portable hidden-skill or profile mechanism appearing in the installer or in the Agent Skills format. Until then BLD-D1's progressive disclosure is the whole mechanism, and the design says so rather than implying the split is enforced everywhere.

### BLD-Q2: can hooks be rolled out across an organization?

Closed by BLD-D37. The entire hook mechanism, including `baselinedocs-setup-hooks` and the `hooks/` adapter, has been removed from the repository, so organization-wide rollout is no longer applicable.

BLD-Q2 closed in BLD-D37, BLD-Q3 closed in BLD-D29, BLD-Q4 closed in BLD-D30. Stated here rather than deleted, so a reader can tell each was settled by a decision rather than dropped. Neither question's analysis was lost with its heading: both sit inside the decision that closed them.

### BLD-Q5: who, if anyone, owns misfiled-content detection now that `onboard` no longer checks it?

BLD-D34 deleted `onboard`'s placement check along with its output section, because nothing consumed its report once `Placement findings` no longer exists. `onboard` was the only skill in the family that read a pack in full and could compare content against `pack-contract.md`'s role lists; `skill-consolidation` SC-D16 and SC-D20 built that capability into `onboard` specifically because a full read is the qualifying criterion for carrying the contract at all.

What is at stake: the failure `pack-contract.md`'s own `Misfiled content` section describes, settled material filed under an open-questions heading being the commonest form, has no detector anywhere in the family until this question is answered.

The trigger to reopen: a decision on whether an existing skill absorbs the check under the same full-read criterion SC-D16 already established, whether a new skill is warranted, or whether the family accepts the gap as a deliberate cost of a lighter `onboard` report.

BLD-D46 covers the structural half: `bldh.sh check`, which `onboard` runs before reporting, fails a decision filed under `## Open questions` or a question outside it, and warns on a question whose index status is no longer `open`. Placement by meaning, such as reasoning written into `roadmap`, is only a heuristic warning there, so this question stays open on that half.

### BLD-Q7: how does `code_ref` name the repository inspected when the code lives in a submodule?

`check` compares a commit-valued `code_ref` only with the HEAD of the repository holding the pack, so a `sourcecode` document describing a submodule warns `code-ref-behind-head` on every run while recording the submodule's real commit, which is what `Frontmatter` asks for. A field naming the inspected repository fixes it, but it changes the frontmatter and therefore `baseline_schema`, which BLD-D45 treats as a semantic decision, and it reaches every packaged contract copy and the tool's key check. BLD-D47 left the existing warning as a drift signal.

What is at stake: a correct document is flagged after every commit of the submodule, so the signal is ignored.

The trigger to reopen: a request to change the frontmatter. Options to weigh then: a repository path relative to the pack, or a repository and commit pair.

### BLD-Q6: how does a skill carry a version in its frontmatter, bumped automatically, so an outdated install on a machine can be recognized?

Closed by BLD-D45, which narrowed it to a version controlled at release and stamped by a tag-triggered workflow. The findings and every option this question weighed sit inside BLD-D45, including the per-skill bump, the installed-copy checker, and the key `metadata.version`, which was rejected rather than dropped.

