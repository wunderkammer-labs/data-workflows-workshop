"""Check that each day's output works as the next day's input.

Uses only the Python standard library. Run it through validate_workshop.py.
"""
from __future__ import annotations

import csv
from hashlib import sha256
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "shared_assets/datasets"
KEY = DATA / "answer-key"
RULES = json.loads((ROOT / "shared_assets/schemas/collection_rules.json").read_text(encoding="utf-8"))
COLUMNS = RULES["columns"]

WHY = {
    "id": ("A record without its own id cannot be cited or matched.", "Look up the record and give it the right id."),
    "title": ("People cannot tell what the record is.", "Add a title from the source."),
    "creator": ("The maker goes uncredited.", "Check the source, or enter Not recorded."),
    "place": ("The record will not group with others from the same place.", "Use the agreed form of the place name."),
    "date": ("Searches and timelines will be wrong.", "Check the source record."),
    "rights": ("People cannot tell whether they may reuse the item.", "Set it aside and ask whoever holds the rights."),
}


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def to_csv(rows: list[dict[str, str]]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def clean(rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Day 1: apply the answer key's OpenRefine steps, then set unclear rights aside."""
    rows = [dict(r) for r in rows]
    for op in json.loads((KEY / "openrefine_operations.json").read_text(encoding="utf-8")):
        column = op["columnName"]
        if op["op"] == "core/text-transform":
            for r in rows:
                r[column] = " ".join(r[column].split())
        elif op["op"] == "core/mass-edit":
            for edit in op["edits"]:
                for r in rows:
                    if r[column] in edit["from"] or (edit["fromBlank"] and not r[column]):
                        r[column] = edit["to"]
        else:
            raise ValueError(f"No check written for the OpenRefine step {op['op']}")
    allowed = RULES["rights"]
    return [r for r in rows if r["rights"] in allowed], [r for r in rows if r["rights"] not in allowed]


def flow(text: str) -> tuple[str, str]:
    """Day 2: tidy CC BY 4.0, then send the file to outputs or quarantine, as the NiFi flow does."""
    text = re.sub(r'(?im)(?<=,)"?cc[- ]?by[- ]?4\.0"?(?=\r?$)', "CC BY 4.0", text)
    allowed = "|".join(re.escape(r) for r in RULES["rights"])
    bad = re.search(rf'(?m)^(?!id,)(?!.*,"?({allowed})"?\s*$).+$', text)
    return ("quarantine" if bad else "outputs"), text


def problems(rows: list[dict[str, str]]) -> list[tuple[int, str, str]]:
    """Day 3: list each bad cell once, as (spreadsheet row, column, value)."""
    ids = Counter(r["id"] for r in rows)
    found = []
    for number, r in enumerate(rows, start=2):
        for column in RULES["required"]:
            value = r[column]
            ok = bool(value.strip())
            if ok and column == "id":
                ok = bool(re.fullmatch(RULES["id_pattern"], value)) and ids[value] == 1
            elif ok and column == "place":
                ok = value in RULES["places"]
            elif ok and column == "rights":
                ok = value in RULES["rights"]
            elif ok and column == "date":
                ok = bool(re.fullmatch(r"\d{4}", value)) and RULES["date_min"] <= int(value) <= RULES["date_max"]
            if not ok:
                found.append((number, column, value))
    return found


def report(name: str, rows: list[dict[str, str]]) -> str:
    found = problems(rows)
    lines = [
        "# Quality report", "",
        f"- **File checked:** `{name}`",
        f"- **Records checked:** {len(rows)}",
        f"- **Cells with a problem:** {len(found)}",
        f"- **Result:** {'Not ready to share' if found else 'Passed'}", "",
        "## What was checked", "",
        "- Every record has its own id in the agreed format.",
        "- Title and creator are filled in.",
        "- Place and rights use only the agreed values.",
        f"- Date is a year from {RULES['date_min']} to {RULES['date_max']}.", "",
        "These checks cannot tell you whether a value is true, only whether it follows the rulebook.",
    ]
    if found:
        lines += ["", "## Problems to fix", "", "| Row | Column | Value found | Why it matters | What to do next |", "|---|---|---|---|---|"]
        lines += [f"| {n} | {c} | {v or '(blank)'} | {WHY[c][0]} | {WHY[c][1]} |" for n, c, v in found]
    return "\n".join(lines) + "\n"


def expected() -> dict[Path, str]:
    """Every supplied file that should be the result of the step before it."""
    cleaned, review = clean(read(DATA / "day-01-start/collection_export_raw.csv"))
    day2, day3 = DATA / "day-02-start", DATA / "day-03-start"
    curated = cleaned + [
        r
        for path in (day2 / "partner_batch_a.csv", KEY / "partner_batch_b_fixed.csv")
        for r in csv.DictReader(io.StringIO(flow(path.read_text(encoding="utf-8"))[1]))
    ]
    curated_csv = to_csv(curated)
    checksum = sha256(curated_csv.encode("utf-8")).hexdigest()
    curated_report = report("collection_curated.csv", curated).replace(
        "- **Result:** Passed", f"- **Result:** Passed\n- **CSV SHA-256:** `{checksum}`", 1
    )
    return {
        day2 / "collection_cleaned.csv": to_csv(cleaned),
        KEY / "needs_review.csv": to_csv(review),
        day3 / "collection_cleaned.csv": flow(to_csv(cleaned))[1],
        day3 / "partner_batch_a.csv": flow((day2 / "partner_batch_a.csv").read_text(encoding="utf-8"))[1],
        day3 / "partner_batch_b_fixed.csv": flow((KEY / "partner_batch_b_fixed.csv").read_text(encoding="utf-8"))[1],
        DATA / "day-04-start/collection_curated.csv": curated_csv,
        DATA / "day-04-start/validation_report.md": curated_report,
        KEY / "practice_report.md": report("practice_with_problems.csv", read(day3 / "practice_with_problems.csv")),
    }


def check_day3_profile() -> list[str]:
    """Exercise the actual Day 3 notebook loader without requiring pandas."""
    notebook, = ROOT.glob("day-03-*/01-labs/lab-01/notebooks/lab01_profile.ipynb")
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    loader, = [cell for cell in cells if "day-03-handoff-loader" in cell["metadata"].get("tags", [])]
    namespace = {}
    exec(compile("".join(loader["source"]), str(notebook), "exec"), namespace)
    load = namespace["load_handoff"]
    fixtures = DATA / "day-03-start"
    expected_text = (DATA / "day-04-start/collection_curated.csv").read_text(encoding="utf-8")
    errors = []

    if to_csv(load(fixtures)) != expected_text:
        errors.append("Day 3 notebook: standalone inputs did not reproduce the curated collection")

    accepted = {
        path.name: content
        for path, content in expected().items()
        if path.parent == fixtures
    }
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        for name, content in accepted.items():
            (folder / name).write_text(content, encoding="utf-8")

        if to_csv(load(folder)) != expected_text:
            errors.append("Day 3 notebook: routed Day 2 outputs did not reproduce the curated collection")

        batch_b = "partner_batch_b_fixed.csv"
        batch_a = "partner_batch_a.csv"
        cases = [
            (batch_a, None, "missing"),
            (batch_b, accepted[batch_a], "duplicate ID"),
            (batch_b, (DATA / "day-02-start/partner_batch_b.csv").read_text(encoding="utf-8"), "MF-0074"),
            (batch_a, ",".join(COLUMNS) + "\n", "found 0"),
            (batch_a, accepted[batch_a].splitlines()[0] + '\n"unterminated\n', "cannot parse CSV"),
            (batch_a, accepted[batch_a].replace("id,title,", "id,wrong_title,", 1), "expected columns"),
        ]
        for name, content, message in cases:
            target = folder / name
            if content is None:
                target.unlink()
            else:
                target.write_text(content, encoding="utf-8")
            try:
                load(folder)
            except (OSError, ValueError) as error:
                if name not in str(error) or message not in str(error):
                    errors.append(f"Day 3 notebook: unexpected error for {name} ({message}): {error}")
            else:
                errors.append(f"Day 3 notebook: {name} did not fail the {message!r} check")
            finally:
                target.write_text(accepted[name], encoding="utf-8")
    return errors


def check() -> list[str]:
    errors = []

    def need(ok: bool, message: str) -> None:
        if not ok:
            errors.append(message)

    for path, text in expected().items():
        name = path.relative_to(ROOT)
        need(path.exists() and path.read_text(encoding="utf-8") == text, f"{name}: does not match the result of the step before it")
    for path in sorted(DATA.rglob("*.csv")):
        with path.open(newline="", encoding="utf-8") as f:
            need(next(csv.reader(f)) == COLUMNS, f"{path.relative_to(ROOT)}: columns differ from the rulebook")
    routes = {
        DATA / "day-02-start/collection_cleaned.csv": "outputs",
        DATA / "day-02-start/partner_batch_a.csv": "outputs",
        DATA / "day-02-start/partner_batch_b.csv": "quarantine",
        KEY / "partner_batch_b_fixed.csv": "outputs",
    }
    for path, route in routes.items():
        if path.exists():
            need(flow(path.read_text(encoding="utf-8"))[0] == route, f"{path.name}: Day 2 should send this file to {route}")
    curated = DATA / "day-04-start/collection_curated.csv"
    if curated.exists():
        need(not problems(read(curated)), "collection_curated.csv: fails the Day 3 rules")
    need(bool(problems(read(DATA / "day-03-start/practice_with_problems.csv"))), "practice_with_problems.csv: should fail the Day 3 rules")
    rulebook = (DATA.parent / "RULEBOOK.md").read_text(encoding="utf-8")
    for value in COLUMNS + RULES["places"] + RULES["rights"] + [str(RULES["date_min"]), str(RULES["date_max"])]:
        need(value in rulebook, f"RULEBOOK.md: does not mention {value}")
    if not errors:
        try:
            errors.extend(check_day3_profile())
        except (OSError, ValueError) as error:
            errors.append(f"Day 3 notebook: {error}")
    return errors


if __name__ == "__main__":
    if sys.argv[1:] != ["--write"]:
        raise SystemExit("Use --write to rebuild the supplied files, or run validate_workshop.py to check them.")
    for target, content in expected().items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print("wrote", target.relative_to(ROOT))
