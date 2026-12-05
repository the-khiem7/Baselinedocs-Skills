# Pack Format Revisions

Current revision: `3.1.0`

`baseline_schema` names the format revision a pack follows, as `MAJOR.MINOR.PATCH`. A two-part value such as `3.0` reads as `3.0.0`. Several changes before `3.1.0` landed without a number, so a pack's number alone does not prove which of them it carries: detect each row by its detector, never by the number.

`baselinedocs-migrate` reads this file. Every row names how a pack written before it is detected and what migration does about it.

| Kind | Meaning |
|---|---|
| `apply` | mechanical and inside the pack; done after the user consents to the migration plan |
| `ask` | changes something outside the pack, such as a path another repository cites; done only on its own consent |
| `keep` | never migrated; the reason is in the row |
| `none` | an older pack is already valid; nothing to change |

A pack older than `2.0` (no frontmatter, a fixed five-document layout) is out of scope: it is adopted, not migrated.

| Revision | Change | Detector in `bldh.sh check` | Kind | Migration |
|---|---|---|---|---|
| `2.0` | three core documents plus two conditional, six-key frontmatter | `missing-frontmatter`, `frontmatter-key-missing` | `ask` | add the frontmatter to a file only when the user confirms it is a pack document and not retained source material |
| `2.0`, unnumbered | entry index and one heading per entry, mandatory from the first entry | FAIL `missing-entry-index`, `bold-heading` | `apply` | give each entry its heading and an identifier from `next-id`, move its text verbatim, then build the index |
| `2.0`, unnumbered | a question settled by a decision leaves `## Open questions`, and the deciding entry carries `Closes <PREFIX>-Q<N>.` | WARN `closed-question-under-open-questions` | `apply` when the question's index status names the deciding entry, `ask` otherwise | run `close-plan <dir> <Q-ID> <D-ID>` and make the edits it lists |
| `2.0`, unnumbered | a document named `<prefix>.<document>.md` | WARN `filename-mismatch` | `ask` | rename the file; links, callout groups and other repositories may cite the old path, so the user decides |
| `2.0`, unnumbered | compact register for decision entries | none | `keep` | rewording an entry risks dropping a fact; compression belongs to `baselinedocs-maintain-compact`, never to a migration |
| `2.0`, unnumbered | optional `**Ticket:**` line | none | `none` | a ticket is recorded only when the user names it |
| `3.0` | `cowork` document value | `schema-outdated` | `apply` | the closing schema bump |
| `3.1.0` | `baseline_schema` as `MAJOR.MINOR.PATCH`, this file | `schema-outdated` | `apply` | the closing schema bump |
| `3.1.0` | a closed decision names who decided and tags its Why and rejected alternatives `[user]` or `[agent]` | WARN `decision-without-source-tag` | `keep` | an untagged older entry already reads as `[agent]`; tagging it `[user]` would invent a confirmation nobody gave |
| `3.1.0` | `Rejected` only for an alternative the thread held; `What breaks` dropped when it restates the Decision or Why | none | `keep` | existing lines are recorded facts; removing them is compression, not migration |
| `3.1.0` | a closed decision is rewritten in place when the user orders a direct change | none | `none` | an editing rule; no pack content changes |

The closing schema bump sets `baseline_schema` to the current revision in every document of the pack, after every `apply` row and every accepted `ask` row is done. A `keep` row never blocks it.
