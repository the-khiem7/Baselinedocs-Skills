---
name: baselinedocs-migrate
description: Analyze a baseline documentation pack written under an older format revision and migrate it to the current one, after the user approves the plan. Reads the pack, detects each format drift from the revision catalogue and the pack check, reports what will be applied, what needs a separate yes, and what is kept on purpose, then applies the approved changes and bumps baseline_schema. Use explicitly when the user wants to migrate, upgrade or modernize an old doc pack, bring a pack to the latest format or schema, or act on a schema-outdated warning. To bring the installed skills up to date, use baselinedocs-self-upgrade instead; to bring a pack's content up to the code, use baselinedocs-sync-codebase.
version: "4.0.0"
---

# Baseline Docs Migrate

Bring one pack from the format revision it was written under to the current one. The content stays what it is: a migration changes shape, never meaning.

`<core-dir>` is the folder `baseline-core`, a sibling of the folder this SKILL.md sits in (`<skill-dir>/../baseline-core`). When it is not there, stop and tell the user to install `baseline-core`; never write or report on a pack from memory instead.

Read `<core-dir>/references/pack-contract.md` in full before creating or editing any pack file, every time. It is the only definition of which document owns which content; do not infer that from a filename, from an earlier session, or from memory.

Read `<core-dir>/references/report-style.md` in full before reporting to the user, every time. It governs how a pack element is named in conversation; an identifier stated without its meaning is a question the user has to ask.

Read `<core-dir>/references/pack-revisions.md` in full before planning, every time. It is the only list of revisions, their detectors and what migration does about each.

Run `sh <core-dir>/scripts/bldh.sh check <pack-dir>` after every pack write and before reporting it, and allocate every new identifier with `sh <core-dir>/scripts/bldh.sh next-id <pack-dir> <D|Q|P> [PREFIX]`, never from memory. A new pack's first identifier needs its PREFIX. Never report a write as done while `check` prints a FAIL line: a duplicate identifier or a missing index row resolves citations to the wrong entry, and nothing else detects it. Without `sh`, say the checks were not run.

## Workflow

1. Take one pack directory. For an initiative, migrate each pack on its own, and its index as a document of its own.
2. Read every document of the pack in full. A retrofit moves text verbatim, and text not read cannot be moved verbatim.
3. Run `check` on the pack without `--quiet-known`, and note each document's `baseline_schema`.
4. Build the plan: for every revision row, run its detector against the findings and the text, and place each hit under the row's kind. Detect by feature for every row, whatever the pack's number says: older revisions landed without a number.
5. Report the plan as three groups: `apply`, `ask` (one labelled question each), and `keep` (with the row's reason). End with the schema bump. Stop and wait. When nothing is detected and the number is current, say the pack is current and stop.
6. On the user's approval, make the `apply` edits and the approved `ask` edits, one row at a time, running `check` after each.
7. Last, set `baseline_schema` to the current revision in every document of the pack, and `updated` to today. Run `check` again.
8. Report the findings before and after, row by row, and any row left undone with why.

## Rules

- Never apply a `keep` row, even when it looks like an easy improvement. Tagging an old decision `[user]` invents a confirmation nobody gave, and rewording an entry can drop a fact; the next reader trusts both.
- Never rename a file without its own yes. Other repositories, callout groups and links cite the old path, and nothing in this pack can see them.
- Approval covers the plan it was given for. A plan that changes after a failed row is reported again before it continues.
- Do not bump `baseline_schema` while an approved row is undone or `check` prints a FAIL; a pack claiming a revision it does not meet hides its drift from the next reader.
- On a co-worked pack, migrate only when the current author is the pack owner, and include every journal; a migration touches every author's region.
- Do not commit.

## Non-Goals

- not for content that has fallen behind the code; `baselinedocs-sync-codebase` owns that
- not for shortening a pack; `baselinedocs-maintain-compact` owns that
- not for upgrading the installed skills; `baselinedocs-self-upgrade` owns that
- not for a pack older than `2.0`, with no frontmatter; `baselinedocs-adopt` brings it in
