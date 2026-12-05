import re
import shutil
import subprocess

import pytest

from helpers import ROOT

# `baseline-core/scripts/bldh.sh` is the only copy of the tool. Each case builds a small pack in a temporary
# directory, breaks exactly one rule, and asserts the rule code that names it.
TOOL = (ROOT / "baseline-core" / "scripts" / "bldh.sh").as_posix()
SH = shutil.which("sh")


def frontmatter(pack, document, code_ref="uncommitted"):
    return (
        "---\n"
        'baseline_schema: "3.1.0"\n'
        f'pack: "{pack}"\n'
        f'document: "{document}"\n'
        'status: "active"\n'
        'updated: "2026-10-05"\n'
        f'code_ref: "{code_ref}"\n'
        "---\n"
    )


HALLUCINATION = """
# TB: Decisions

## Entry index

| Entry | About | Status | Related |
|---|---|---|---|
| TB-D1 | broker disk size | current | TB-Q1 |
| TB-D2 | telemetry TTL | current | TB-D1 |
| TB-Q1 | broker-2 disk growth | open | TB-D1 |

## TB-D1: broker disk size

Decided: grow the volume. [user]

## TB-D2: telemetry TTL

Decided: expire telemetry after 30 days. [agent]

## Open questions

### TB-Q1: why does broker-2 use more disk?

Unanswered.
"""

ROADMAP = """
# TB: Roadmap

## TB-P1: size the brokers

Done. TB-D1 holds the reasoning.
"""

INTRODUCTION = """
# TB: Introduction

Scope: the broker fleet.
"""


def write_pack(root, name="tb", hallucination=HALLUCINATION, roadmap=ROADMAP, code_ref="uncommitted"):
    folder = root / name
    folder.mkdir(parents=True, exist_ok=True)
    docs = {"introduction": INTRODUCTION, "roadmap": roadmap, "hallucination": hallucination}
    for document, body in docs.items():
        (folder / f"{name}.{document}.md").write_text(
            frontmatter(name, document, code_ref) + body, encoding="utf-8", newline="\n"
        )
    return folder


def run(cwd, *args):
    assert SH, (
        "no `sh` on PATH; bldh.sh needs a POSIX shell (Git for Windows provides one)"
    )
    return subprocess.run(
        [SH, TOOL, *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8"
    )


def rules(result, level):
    # The location may hold spaces (a folder titled "TB Broker Fleet"), so the rule
    # is the word after the `:<line>` that ends it, not the third field.
    pattern = re.compile(r"^" + level + r" .*:\d+ ([a-z-]+) ")
    return [m.group(1) for m in map(pattern.match, result.stdout.splitlines()) if m]


def edit(folder, document, old, new, name="tb"):
    path = folder / (f"{name}.{document}.md" if name else f"{document}.md")
    text = path.read_text(encoding="utf-8")
    assert old in text, f"fixture edit did not apply: {old!r}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")


def test_clean_pack_passes(tmp_path):
    write_pack(tmp_path)
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout + result.stderr
    assert rules(result, "FAIL") == [] and rules(result, "WARN") == [], result.stdout
    assert "0 FAIL, 0 WARN in 3 documents" in result.stdout


def test_crlf_pack_passes(tmp_path):
    folder = write_pack(tmp_path)
    for path in folder.iterdir():
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout + result.stderr


# The duplicate-identifier mistake: a second TB-Q1 allocated from memory.
def test_duplicate_identifier_fails_with_both_locations(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "hallucination", "| TB-Q1 | broker-2", "| TB-Q1 | RDS autoscaling | open | - |\n| TB-Q1 | broker-2")
    edit(folder, "hallucination", "Unanswered.", "Unanswered.\n\n### TB-Q1: RDS storage autoscaling?\n\nOpen.")
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 1
    assert "duplicate-heading" in rules(result, "FAIL")
    assert "duplicate-index-row" in rules(result, "FAIL")
    line = next(line for line in result.stdout.splitlines() if "duplicate-heading" in line)
    assert line.count("tb.hallucination.md:") == 3, line


FAIL_CASES = {
    "entry-without-index-row": ("hallucination", "| TB-D2 | telemetry TTL | current | TB-D1 |\n", ""),
    "index-row-without-entry": ("hallucination", "| TB-Q1 | broker", "| TB-D9 | ghost | current | - |\n| TB-Q1 | broker"),
    "missing-entry-index": ("hallucination", "## Entry index", "## Index"),
    "question-outside-open-questions": ("hallucination", "## TB-D2: telemetry TTL", "## TB-Q2: stray question\n\n## TB-D2: telemetry TTL"),
    "decision-under-open-questions": ("hallucination", "Unanswered.", "Unanswered.\n\n### TB-D3: filed as open"),
    "decision-outside-hallucination": ("roadmap", "Done.", "## TB-D4: decided in the roadmap\n\nDone."),
    "phase-outside-roadmap": ("hallucination", "Unanswered.", "Unanswered.\n\n## TB-P2: a phase in the journal"),
    "bold-heading": ("hallucination", "Decided: grow the volume.", "Decided: grow the volume.\n\n**TB-D5: a bold pseudo-heading**"),
    "typographic-dash": ("introduction", "Scope: the broker fleet.", "Scope: the broker fleet " + chr(0x2014) + " all of it."),
    "frontmatter-key-missing": ("introduction", 'status: "active"\n', ""),
    "frontmatter-value": ("introduction", 'status: "active"', 'status: "done"'),
    "filename-mismatch": ("introduction", 'document: "introduction"', 'document: "sourcecode"'),
    "unterminated-frontmatter": ("introduction", "---\n\n# TB: Introduction", "\n# TB: Introduction"),
}


@pytest.mark.parametrize("rule", sorted(FAIL_CASES))
def test_structural_rule_fails(tmp_path, rule):
    document, old, new = FAIL_CASES[rule]
    folder = write_pack(tmp_path)
    edit(folder, document, old, new)
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 1, result.stdout
    assert rule in rules(result, "FAIL"), result.stdout


def test_missing_frontmatter_fails(tmp_path):
    folder = write_pack(tmp_path)
    (folder / "tb.introduction.md").write_text(INTRODUCTION, encoding="utf-8", newline="\n")
    result = run(tmp_path, "check", "tb")
    assert "missing-frontmatter" in rules(result, "FAIL"), result.stdout


def test_prefix_shared_by_two_packs_fails(tmp_path):
    write_pack(tmp_path, "tb")
    write_pack(tmp_path, "rds")
    result = run(tmp_path, "check", ".")
    assert "prefix-collision" in rules(result, "FAIL"), result.stdout


WARN_CASES = {
    "closed-question-under-open-questions": ("hallucination", "| broker-2 disk growth | open |", "| broker-2 disk growth | closed by TB-D2 |"),
    "unresolved-citation": ("roadmap", "Done.", "Done. See TB-D8."),
    "reasoning-in-roadmap": ("roadmap", "Done. TB-D1 holds the reasoning.", "Done. The root cause was a full volume."),
    "possible-hard-wrap": ("introduction", "Scope: the broker fleet.", "Scope: the broker\nfleet and its disks."),
    "repeated-fact": ("roadmap", "Done.", "Done. Disk grew to 200 GB on 2026-09-12."),
    "ticket-format": ("roadmap", "Done. TB-D1", "**Ticket:** see the tracker\n\nDone. TB-D1"),
}


@pytest.mark.parametrize("rule", sorted(WARN_CASES))
def test_heuristic_rule_warns_without_failing(tmp_path, rule):
    document, old, new = WARN_CASES[rule]
    folder = write_pack(tmp_path)
    edit(folder, document, old, new)
    if rule == "repeated-fact":
        edit(folder, "hallucination", "Decided: grow the volume.", "Decided: grow the volume to 200 GB on 2026-09-12.")
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout
    assert rule in rules(result, "WARN"), result.stdout



# A tag in a neighbouring entry does not cover an entry that has none, and a lesson records a mistake, not a ruling.
def test_source_tag_is_read_per_entry_and_a_lesson_is_exempt(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "hallucination", "Decided: expire telemetry after 30 days. [agent]", "Decided: expire telemetry after 30 days.")
    result = run(tmp_path, "check", "tb")
    warned = [line for line in result.stdout.splitlines() if "decision-without-source-tag" in line]
    assert len(warned) == 1 and "TB-D2" in warned[0], result.stdout
    edit(folder, "hallucination", "| TB-D2 | telemetry TTL | current |", "| TB-D2 | telemetry TTL | Lesson |")
    result = run(tmp_path, "check", "tb")
    assert "decision-without-source-tag" not in rules(result, "WARN"), result.stdout


# A ticket key comes from an external tracker. One shaped like a pack identifier must not be counted as one.
def test_ticket_line_is_accepted_and_not_counted_as_an_identifier(tmp_path):
    folder = write_pack(tmp_path)
    tickets = "**Ticket:** [#200354](https://tracker.example/issues/200354), ABC-12, [TB-D9](https://jira.example/browse/TB-D9)"
    edit(folder, "roadmap", "Done. TB-D1", tickets + "\n\nDone. TB-D1")
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout
    warns = rules(result, "WARN")
    assert "ticket-format" not in warns and "unresolved-citation" not in warns, result.stdout
    assert run(tmp_path, "next-id", "tb", "D").stdout.strip() == "TB-D3"

# The unchecked `code_ref` mistake: code committed, pack still says uncommitted.
def test_code_ref_uncommitted_with_clean_tree_warns(tmp_path):
    write_pack(tmp_path / "docs")
    (tmp_path / "app.txt").write_text("code\n", encoding="utf-8")
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"]
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run([*git, "add", "."], cwd=tmp_path, check=True)
    subprocess.run([*git, "commit", "-qm", "init"], cwd=tmp_path, check=True)
    edit(tmp_path / "docs" / "tb", "roadmap", "Done.", "Done, edited after the commit.")
    result = run(tmp_path, "check", "docs/tb")
    assert "code-ref-stale" in rules(result, "WARN"), result.stdout + result.stderr


def test_next_id_counts_citations_of_closed_questions(tmp_path):
    folder = write_pack(tmp_path)
    assert run(tmp_path, "next-id", "tb", "D").stdout.strip() == "TB-D3"
    assert run(tmp_path, "next-id", "tb", "P").stdout.strip() == "TB-P2"
    edit(folder, "roadmap", "Done.", "Done. TB-Q4 was closed by TB-D2.")
    assert run(tmp_path, "next-id", "tb", "Q").stdout.strip() == "TB-Q5"


def test_next_id_on_an_empty_pack_starts_at_one_with_a_prefix(tmp_path):
    (tmp_path / "new").mkdir()
    result = run(tmp_path, "next-id", "new", "D", "NW")
    assert result.returncode == 0 and result.stdout.strip() == "NW-D1", result.stdout + result.stderr
    assert run(tmp_path, "next-id", "new", "Q", "NW").stdout.strip() == "NW-Q1"
    bare = run(tmp_path, "next-id", "new", "D")
    assert bare.returncode == 2 and "pass the prefix" in bare.stderr, bare.stderr


# A readable folder title is not a defect: the existing packs live in such folders.
def test_folder_title_differs_from_pack_id_only_warns(tmp_path):
    folder = write_pack(tmp_path)
    folder.rename(tmp_path / "TB Broker Fleet")
    result = run(tmp_path, "check", "TB Broker Fleet")
    assert result.returncode == 0, result.stdout
    assert "directory-mismatch" in rules(result, "WARN"), result.stdout


# A settled pack keeps two WARN rules for good; --quiet-known hides only those, counts them, and refuses any other flag.
def test_quiet_known_hides_only_the_two_settled_warn_rules(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "hallucination", "Decided: expire telemetry after 30 days. [agent]", "Decided: expire telemetry after 30 days.")
    folder.rename(tmp_path / "TB Broker Fleet")
    plain = run(tmp_path, "check", "TB Broker Fleet")
    assert {"directory-mismatch", "decision-without-source-tag"} <= set(rules(plain, "WARN")), plain.stdout
    quiet = run(tmp_path, "check", "TB Broker Fleet", "--quiet-known")
    assert quiet.returncode == 0, quiet.stdout
    assert not {"directory-mismatch", "decision-without-source-tag"} & set(rules(quiet, "WARN")), quiet.stdout
    assert "known WARN hidden" in quiet.stdout, quiet.stdout
    assert run(tmp_path, "check", "TB Broker Fleet", "--bogus").returncode == 2


# A pack written before the filename shape was fixed names its files introduction.md, roadmap.md and so on.
def write_bare_pack(root, name="tb"):
    folder = write_pack(root, name)
    for path in list(folder.iterdir()):
        path.rename(folder / path.name.removeprefix(f"{name}."))
    return folder


def test_bare_filenames_are_read_by_their_document_field_and_only_warn(tmp_path):
    folder = write_bare_pack(tmp_path)
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout + result.stderr
    assert rules(result, "FAIL") == [] and "filename-mismatch" in rules(result, "WARN"), result.stdout
    assert "0 FAIL, 3 WARN in 3 documents" in result.stdout, result.stdout
    assert run(tmp_path, "next-id", "tb", "D").stdout.strip() == "TB-D3"
    # The checks still bite on a bare-named pack.
    edit(folder, "hallucination", "| TB-D2 | telemetry TTL | current | TB-D1 |\n", "", name="")
    assert "entry-without-index-row" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_bare_filename_with_the_wrong_document_field_still_fails(tmp_path):
    folder = write_bare_pack(tmp_path)
    edit(folder, "introduction", 'document: "introduction"', 'document: "sourcecode"', name="")
    assert "filename-mismatch" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_bare_filename_without_baseline_frontmatter_is_not_a_pack_document(tmp_path):
    folder = write_bare_pack(tmp_path)
    (tmp_path / "index.md").write_text("# Site index\n\nNot a pack.\n", encoding="utf-8", newline="\n")
    (folder / "index.md").write_text("# Notes\n\nNot a pack either.\n", encoding="utf-8", newline="\n")
    result = run(tmp_path, "check", ".")
    assert result.returncode == 0, result.stdout
    assert "0 FAIL, 3 WARN in 3 documents" in result.stdout, result.stdout


def test_check_dot_from_inside_the_pack_folder_resolves_the_folder_name(tmp_path):
    folder = write_pack(tmp_path)
    result = run(folder, "check", ".")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "directory-mismatch" not in rules(result, "WARN"), result.stdout
    assert "0 FAIL, 0 WARN in 3 documents" in result.stdout


def test_consecutive_bold_label_lines_are_not_a_hard_wrap(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "roadmap", "Done. TB-D1 holds the reasoning.", "**Dependencies:** none\n**Status:** done. TB-D1 holds the reasoning.")
    assert "possible-hard-wrap" not in rules(run(tmp_path, "check", "tb"), "WARN")
    edit(folder, "roadmap", "**Status:** done.", "**Status:** done,\ncontinued here.")
    assert "possible-hard-wrap" in rules(run(tmp_path, "check", "tb"), "WARN")


# The retired-identifier mistake: a question closed by deleting its heading and row
# leaves no trace, so next-id hands the number out again.
def test_closing_line_keeps_a_closed_question_number_reserved(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "hallucination", "| TB-Q1 | broker-2 disk growth | open | TB-D1 |\n", "")
    edit(folder, "hallucination", "### TB-Q1: why does broker-2 use more disk?\n\nUnanswered.\n", "")
    edit(folder, "hallucination", "| TB-D1 | broker disk size | current | TB-Q1 |", "| TB-D1 | broker disk size | current | - |")
    assert run(tmp_path, "next-id", "tb", "Q").stdout.strip() == "TB-Q1"
    edit(folder, "hallucination", "Decided: grow the volume.", "Decided: grow the volume. Closes TB-Q1.")
    assert run(tmp_path, "next-id", "tb", "Q").stdout.strip() == "TB-Q2"
    assert "unresolved-citation" not in rules(run(tmp_path, "check", "tb"), "WARN")


def test_identifier_gap_warns_when_a_number_vanished(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "hallucination", "| TB-D2 | telemetry TTL | current | TB-D1 |", "| TB-D2 | telemetry TTL | current | TB-D1 |\n| TB-D4 | later | current | - |")
    edit(folder, "hallucination", "## Open questions", "## TB-D4: later\n\nDecided.\n\n## Open questions")
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout
    gap = next(line for line in result.stdout.splitlines() if "identifier-gap" in line)
    assert "TB-D3" in gap and "TB-D4" in gap, gap
    write_pack(tmp_path / "ok")
    assert "identifier-gap" not in rules(run(tmp_path / "ok", "check", "tb"), "WARN")


def test_close_plan_lists_every_edit_and_writes_nothing(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "roadmap", "Done.", "Done. TB-Q1 stays open.")
    before = {p.name: p.read_bytes() for p in folder.iterdir()}
    result = run(tmp_path, "close-plan", "tb", "TB-Q1", "TB-D2")
    assert result.returncode == 0, result.stdout + result.stderr
    out = result.stdout
    assert 'add the line "Closes TB-Q1."' in out and "delete the index row" in out, out
    assert "delete the question heading" in out and "tb.roadmap.md:" in out, out
    assert {p.name: p.read_bytes() for p in folder.iterdir()} == before
    assert run(tmp_path, "close-plan", "tb", "TB-Q99", "TB-D2").returncode == 1
    assert run(tmp_path, "close-plan", "tb", "TB-D1", "TB-D2").returncode == 2
    assert run(tmp_path, "close-plan", "tb", "TB-Q1", "XX-D2").returncode == 2


def test_next_id_needs_a_prefix_when_none_or_several_exist(tmp_path):
    write_pack(tmp_path, "tb")
    write_pack(tmp_path, "rds", hallucination=HALLUCINATION.replace("TB-", "RD-"), roadmap=ROADMAP.replace("TB-", "RD-"))
    assert run(tmp_path, "next-id", ".", "D").returncode == 2
    assert run(tmp_path, "next-id", ".", "D", "RD").stdout.strip() == "RD-D3"


def test_find_lists_every_occurrence_by_kind(tmp_path):
    write_pack(tmp_path)
    result = run(tmp_path, "find", "tb", "TB-D1")
    kinds = [line.split("\t")[1] for line in result.stdout.splitlines()]
    assert result.returncode == 0
    assert sorted(set(kinds)) == ["citation", "heading", "index-row"], result.stdout
    assert run(tmp_path, "find", "tb", "TB-D99").returncode == 1


def test_find_prints_an_identifier_cited_twice_on_one_line_once(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "roadmap", "Done. TB-D1 holds the reasoning.", "Done. TB-D1 holds the reasoning; TB-D1 is current.")
    result = run(tmp_path, "find", "tb", "TB-D1")
    hits = [line for line in result.stdout.splitlines() if line.startswith("tb/tb.roadmap.md:")]
    assert len(hits) == 1, result.stdout


# A question entry holds reasoning as validly as a decision entry does.
def test_reasoning_linked_to_a_question_does_not_warn(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "roadmap", "Done. TB-D1 holds the reasoning.", "Done. TB-Q1 carries the rejected options.")
    result = run(tmp_path, "check", "tb")
    assert "reasoning-in-roadmap" not in rules(result, "WARN"), result.stdout


def test_outline_reports_headings_with_current_line_numbers(tmp_path):
    write_pack(tmp_path)
    result = run(tmp_path, "outline", "tb/tb.hallucination.md")
    assert "tb/tb.hallucination.md:24\t## TB-D2: telemetry TTL" in result.stdout, result.stdout


@pytest.mark.parametrize("args", [(), ("check",), ("bogus", "tb"), ("find", "tb", "D1"), ("next-id", "tb", "X")])
def test_bad_usage_exits_2(tmp_path, args):
    write_pack(tmp_path)
    assert run(tmp_path, *args).returncode == 2


# Dogfood: this repository's own packs must carry no structural failure.
def test_repository_packs_have_no_structural_failure():
    result = run(ROOT, "check", "docs/baseline")
    assert result.returncode == 0, result.stdout + result.stderr


# Schema 3.0 and co-work. A 2.0 pack stays readable and draws one WARN per pack.
def test_schema_2_pack_draws_one_warning_and_no_failure(tmp_path):
    folder = write_pack(tmp_path)
    for document in ("introduction", "roadmap", "hallucination"):
        edit(folder, document, 'baseline_schema: "3.1.0"', 'baseline_schema: "2.0"')
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout
    assert rules(result, "WARN").count("schema-outdated") == 1, result.stdout
    assert rules(result, "FAIL") == [], result.stdout


def test_unknown_schema_fails(tmp_path):
    folder = write_pack(tmp_path)
    edit(folder, "introduction", 'baseline_schema: "3.1.0"', 'baseline_schema: "4.0"')
    assert "frontmatter-value" in rules(run(tmp_path, "check", "tb"), "FAIL")



# Schema revisions are MAJOR.MINOR.PATCH; a two-part value reads as .0, a patch
# difference is not reported, and a newer major is unreadable.
@pytest.mark.parametrize(
    "value, level, rule",
    [
        ("3.0", "WARN", "schema-outdated"),
        ("3.0.9", "WARN", "schema-outdated"),
        ("3.2.0", "WARN", "schema-newer"),
        ("3.x", "FAIL", "frontmatter-value"),
    ],
)
def test_schema_revision_is_compared_by_semver(tmp_path, value, level, rule):
    folder = write_pack(tmp_path)
    for document in ("introduction", "roadmap", "hallucination"):
        edit(folder, document, 'baseline_schema: "3.1.0"', f'baseline_schema: "{value}"')
    result = run(tmp_path, "check", "tb")
    # A WARN is once per pack; a FAIL names every document that carries the value.
    expected = 1 if level == "WARN" else 3
    assert rules(result, level).count(rule) == expected, result.stdout


@pytest.mark.parametrize("value", ["3.1", "3.1.4"])
def test_current_revision_and_its_patches_draw_no_schema_finding(tmp_path, value):
    folder = write_pack(tmp_path)
    edit(folder, "introduction", 'baseline_schema: "3.1.0"', f'baseline_schema: "{value}"')
    result = run(tmp_path, "check", "tb")
    assert not [r for r in rules(result, "WARN") + rules(result, "FAIL") if r.startswith("schema") or r == "frontmatter-value"], result.stdout

COWORK_CONFIG = """
# TB - Co-work configuration

## Authors

| Handle | Name | Git email | Role |
|---|---|---|---|
| alice | Alice | alice@example.com | Pack owner |
| bob | Bob | bob@example.com | Co-author |

## Introduction section owners

| Section | Owner |
|---|---|
| Every other section | pack owner |

## Identifier ranges

| Handle | Range | Entries go under |
|---|---|---|
| alice | 1-199 | `## Closed decisions`, `## Open questions` |
| bob | 200-299 | `## Closed decisions - Bob`, `## Open questions - Bob` |
"""

COWORK_ROADMAP = """
# TB: Roadmap

## TB-P1: size the brokers

**Owner:** alice

Done. TB-D1 holds the reasoning.
"""

BOB_ENTRIES = """
## Closed decisions - Bob

## TB-D200: bob closes the disk question

Closes TB-Q1.

## Open questions - Bob

### TB-Q200: why does broker-3 restart?

Unanswered.
"""


def write_cowork(root, config=COWORK_CONFIG, bob=True):
    hallucination = HALLUCINATION
    if bob:
        hallucination = hallucination.replace(
            "| TB-Q1 | broker-2 disk growth | open | TB-D1 |\n",
            "| TB-Q1 | broker-2 disk growth | open | TB-D1 |\n"
            "| TB-D200 | bob closes the disk question | current | TB-Q1 |\n"
            "| TB-Q200 | broker-3 restarts | open | |\n",
        ) + BOB_ENTRIES
    folder = write_pack(root, hallucination=hallucination, roadmap=COWORK_ROADMAP)
    (folder / "tb.cowork.md").write_text(frontmatter("tb", "cowork") + config, encoding="utf-8", newline="\n")
    return folder


def test_cowork_pack_with_a_co_author_group_passes_without_a_gap_warning(tmp_path):
    write_cowork(tmp_path)
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout
    assert "identifier-gap" not in rules(result, "WARN"), result.stdout
    assert "0 FAIL" in result.stdout


def test_cowork_pack_prints_the_reminder_that_is_not_a_finding(tmp_path):
    write_cowork(tmp_path)
    result = run(tmp_path, "check", "tb")
    assert re.search(r"^NOTE .* cowork-pack tb .*cowork-contract\.md", result.stdout, re.M), result.stdout
    assert re.search(r"BaselineDocs Harness check: \d+ FAIL, \d+ WARN in 4 documents", result.stdout), result.stdout


def test_open_questions_group_of_a_co_author_is_the_open_questions_section(tmp_path):
    write_cowork(tmp_path)
    assert "question-outside-open-questions" not in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_next_id_in_a_cowork_pack_comes_from_the_authors_range(tmp_path):
    write_cowork(tmp_path)
    assert run(tmp_path, "next-id", "tb", "D", "--author", "alice").stdout.strip() == "TB-D3"
    assert run(tmp_path, "next-id", "tb", "D", "--author", "bob").stdout.strip() == "TB-D201"
    assert run(tmp_path, "next-id", "tb", "Q", "--author", "bob").stdout.strip() == "TB-Q201"
    assert run(tmp_path, "next-id", "tb", "Q", "TB", "--author", "alice").stdout.strip() == "TB-Q2"


def test_next_id_without_an_author_is_refused_in_a_cowork_pack(tmp_path):
    write_cowork(tmp_path)
    result = run(tmp_path, "next-id", "tb", "D")
    assert result.returncode == 2 and "--author" in result.stderr, result.stderr


def test_next_id_with_an_author_is_refused_when_the_pack_is_not_co_worked(tmp_path):
    write_pack(tmp_path)
    assert run(tmp_path, "next-id", "tb", "D", "--author", "alice").returncode == 2


def test_next_id_refuses_an_unknown_author_and_a_used_up_range(tmp_path):
    write_cowork(tmp_path)
    assert run(tmp_path, "next-id", "tb", "D", "--author", "carol").returncode == 2
    edit(tmp_path / "tb", "cowork", "| bob | 200-299 |", "| bob | 200-200 |")
    result = run(tmp_path, "next-id", "tb", "D", "--author", "bob")
    assert result.returncode == 2 and "used up" in result.stderr, result.stderr


def test_identifier_outside_every_range_fails(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "hallucination", "## TB-D200: bob closes", "## TB-D350: bob closes")
    edit(folder, "hallucination", "| TB-D200 |", "| TB-D350 |")
    assert "identifier-out-of-range" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_overlapping_ranges_fail(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "cowork", "| alice | 1-199 |", "| alice | 1-250 |")
    assert "range-overlap" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_malformed_range_fails(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "cowork", "| bob | 200-299 |", "| bob | 200 to 299 |")
    assert "range-format" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_a_cowork_pack_has_exactly_one_owner(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "cowork", "| Bob | bob@example.com | Co-author |", "| Bob | bob@example.com | Pack owner |")
    assert "owner-count" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_an_author_without_a_range_fails(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "cowork", "| bob | 200-299 | `## Closed decisions - Bob`, `## Open questions - Bob` |\n", "")
    assert "range-missing" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_a_handle_that_names_a_document_fails(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "cowork", "| bob | Bob |", "| roadmap | Bob |")
    assert "cowork-handle" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_a_journal_named_for_a_document_fails(tmp_path):
    folder = write_cowork(tmp_path)
    journal = frontmatter("tb", "cowork") + "\n# TB - Co-work journal - Roadmap\n"
    (folder / "tb.cowork.roadmap.md").write_text(journal, encoding="utf-8", newline="\n")
    assert "cowork-handle" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_a_journal_of_a_listed_author_passes_and_an_unlisted_one_warns(tmp_path):
    folder = write_cowork(tmp_path)
    journal = frontmatter("tb", "cowork") + "\n# TB - Co-work journal - Bob\n\n## 2026-10-31 - first\n- Done: nothing\n- Fold: pending\n"
    (folder / "tb.cowork.bob.md").write_text(journal, encoding="utf-8", newline="\n")
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0 and "journal-unknown-author" not in rules(result, "WARN"), result.stdout
    (folder / "tb.cowork.carol.md").write_text(journal, encoding="utf-8", newline="\n")
    assert "journal-unknown-author" in rules(run(tmp_path, "check", "tb"), "WARN")


def test_a_phase_without_an_owner_warns_in_a_cowork_pack_only(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "roadmap", "**Owner:** alice\n", "")
    assert "phase-without-owner" in rules(run(tmp_path, "check", "tb"), "WARN")
    write_pack(tmp_path / "plain")
    assert "phase-without-owner" not in rules(run(tmp_path / "plain", "check", "tb"), "WARN")


def test_a_phase_owner_who_is_not_an_author_warns(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "roadmap", "**Owner:** alice", "**Owner:** carol")
    assert "owner-not-author" in rules(run(tmp_path, "check", "tb"), "WARN")


def test_a_gap_inside_an_author_range_still_warns(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "hallucination", "## TB-D200: bob closes", "## TB-D203: bob closes")
    edit(folder, "hallucination", "| TB-D200 |", "| TB-D203 |")
    assert "identifier-gap" in rules(run(tmp_path, "check", "tb"), "WARN")


def test_a_cowork_document_needs_schema_3(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "cowork", 'baseline_schema: "3.1.0"', 'baseline_schema: "2.0"')
    assert "frontmatter-value" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_an_unresolved_merge_conflict_fails(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "hallucination", "Decided: grow the volume.", "<<<<<<< HEAD\nDecided: grow the volume.\n=======\nDecided: leave it.\n>>>>>>> bob")
    assert "merge-conflict-marker" in rules(run(tmp_path, "check", "tb"), "FAIL")


def test_a_co_author_index_table_under_its_own_heading_is_read(tmp_path):
    folder = write_cowork(tmp_path)
    edit(folder, "hallucination", "| TB-D200 | bob closes the disk question | current | TB-Q1 |\n| TB-Q200 | broker-3 restarts | open | |\n", "")
    edit(folder, "hallucination", "\n## TB-D1: broker disk size",
         "\n### Bob\n\n| Entry | About | Status | Related |\n|---|---|---|---|\n| TB-D200 | bob closes the disk question | current | TB-Q1 |\n| TB-Q200 | broker-3 restarts | open | |\n\n## TB-D1: broker disk size")
    result = run(tmp_path, "check", "tb")
    assert result.returncode == 0, result.stdout
    assert "entry-without-index-row" not in rules(result, "FAIL"), result.stdout


# The current pack format revision is stated in four shipped places. A revision
# bumped in one and not the others makes `check` and the writers disagree about
# which packs are outdated.
def test_current_schema_revision_agrees_everywhere():
    core = ROOT / "baseline-core"
    tool = re.search(r'SCHEMA = "([0-9.]+)"', (core / "scripts" / "bldh.sh").read_text(encoding="utf-8")).group(1)
    revisions = (core / "references" / "pack-revisions.md").read_text(encoding="utf-8")
    stated = re.search(r"Current revision: `([0-9.]+)`", revisions).group(1)
    rows = re.findall(r"^\| `([0-9]+\.[0-9]+\.[0-9]+)` \|", revisions, re.M)
    contract = (core / "references" / "pack-contract.md").read_text(encoding="utf-8")
    template = re.search(r'baseline_schema: "([0-9.]+)"', contract).group(1)
    found = {"bldh.sh": tool, "pack-revisions.md": stated, "last revision row": rows[-1], "pack-contract.md": template}
    for name in ("config-template.md", "journal-template.md"):
        text = (ROOT / "baselinedocs-cowork" / "references" / name).read_text(encoding="utf-8")
        found[name] = re.search(r'baseline_schema: "([0-9.]+)"', text).group(1)
    assert len(set(found.values())) == 1, found
