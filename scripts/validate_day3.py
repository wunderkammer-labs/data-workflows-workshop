"""Regression check for the three Day 3 notebooks with Pandera installed."""

import contextlib
import io
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

import handoffs
from verify_day4_pair import verify_pair

ROOT = Path(__file__).resolve().parents[1]
RULES = {
    "id_format": 'Check.str_matches(r"^MF-[0-9]{4}$", error="Use MF- followed by four digits")',
    "known_place": 'Check.isin(PLACES, error="Use a place from the rulebook")',
    "allowed_rights": 'Check.isin(RIGHTS, error="Use a rights value from the rulebook")',
}


def run_notebook(name: str, work: Path, last_year: int = 2020, *, complete: bool = True) -> None:
    path, = ROOT.glob(f"day-03-*/**/{name}.ipynb")
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    scope = {"display": lambda value: None}
    for cell in cells:
        if cell["cell_type"] != "code" or cell["id"] == "install":
            continue
        source = "".join(cell["source"])
        if cell["id"] == "workspace":
            source = source.replace('Path.home() / "day03_work"', f"Path({str(work)!r})")
        if cell["id"] == "define-and-save" and complete:
            for rule_name, expression in RULES.items():
                source = source.replace(f"{rule_name} = None  # Replace None with a Pandera Check.", f"{rule_name} = {expression}")
            source = source.replace("between(1850, 2020)", f"between(1850, {last_year})")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            exec(compile(source, f"{path}#{cell['id']}", "exec"), scope)


def verify_passing_handoff(work: Path) -> None:
    handoff = work / "day04_handoff"
    expected = (handoffs.DATA / "day-04-start/collection_curated.csv").read_bytes()
    assert (handoff / "collection_curated.csv").read_bytes() == expected
    assert verify_pair(handoff / "collection_curated.csv", handoff / "validation_report.md") == 77
    report = (handoff / "validation_report.md").read_text(encoding="utf-8")
    assert "**File checked:** `collection_curated.csv`" in report
    assert "**Records checked:** 77" in report and "**Cells with a problem:** 0" in report
    practice = (work / "practice_report.md").read_text(encoding="utf-8")
    assert "**Cells with a problem:** 7" in practice
    reported_cells = set()
    for line in practice.splitlines():
        fields = line.split("|")
        if line.startswith("| ") and fields[1].strip().isdigit():
            reported_cells.add((fields[1].strip(), fields[2].strip()))
    expected_cells = {("3", "id"), ("4", "creator"), ("5", "place"), ("6", "date"),
                      ("7", "rights"), ("8", "id"), ("9", "id")}
    assert reported_cells == expected_cells



def expect_blocked(name, work, expected_error, *, complete=True):
    try:
        run_notebook(name, work, complete=complete)
    except (FileNotFoundError, ValueError) as error:
        assert expected_error in str(error), error
    else:
        raise AssertionError(f"{name} unexpectedly succeeded")
    assert not list((work / "day04_handoff").iterdir())


def check_reruns_and_package(work):
    batch = work / "partner_batch_a.csv"
    batch.write_text(batch.read_text(encoding="utf-8").splitlines()[0] + "\n", encoding="utf-8")
    expect_blocked("lab01_profile", work, "expected 10 data records, found 0")
    assert not (work / "collection_combined.csv").exists()
    assert list((work / "archive").glob("*/day04_handoff/collection_curated.csv"))
    expect_blocked("lab03_report", work, "validation_schema.py")

    shutil.copyfile(handoffs.DATA / "day-03-start/partner_batch_a.csv", batch)
    run_notebook("lab01_profile", work)
    run_notebook("lab02_pandera", work)
    run_notebook("lab03_report", work)
    expect_blocked("lab02_pandera", work, "Write the three TODO checks", complete=False)
    assert not (work / "validation_schema.py").exists()
    expect_blocked("lab03_report", work, "validation_schema.py")

    run_notebook("lab02_pandera", work)
    shutil.copyfile(work / "collection_combined.csv", work / "practice_with_problems.csv")
    run_notebook("lab03_report", work)
    practice = (work / "practice_report.md").read_text(encoding="utf-8")
    assert "Practice check warning" in practice and "row 3 (id)" in practice

    handoff = work / "day04_handoff"
    package = work / "dataset-package"
    (package / "data").mkdir(parents=True)
    (package / "checks").mkdir()
    data_path = package / "data/collection_curated.csv"
    report_path = package / "checks/validation_report.md"
    shutil.copyfile(handoff / data_path.name, data_path)
    shutil.copyfile(handoff / report_path.name, report_path)
    assert verify_pair(data_path, report_path) == 77
    data_path.write_bytes(data_path.read_bytes().replace(b"Orphanage", b"Sanctuary", 1))
    try:
        verify_pair(data_path, report_path)
    except ValueError as error:
        assert "does not match the report" in str(error), error
    else:
        raise AssertionError("Verifier accepted a CSV with changed bytes and unchanged row count")


def main() -> None:
    with TemporaryDirectory() as temporary:
        work = Path(temporary)
        for file in (handoffs.DATA / "day-03-start").glob("*.csv"):
            shutil.copyfile(file, work / file.name)
        run_notebook("lab01_profile", work)
        run_notebook("lab02_pandera", work)
        run_notebook("lab03_report", work)
        verify_passing_handoff(work)

        run_notebook("lab02_pandera", work, last_year=2000)
        run_notebook("lab03_report", work)
        report = (work / "validation_report.md").read_text(encoding="utf-8")
        assert "**Result:** Not ready to share" in report and "| date | 2004 |" in report
        assert not list((work / "day04_handoff").iterdir())

        run_notebook("lab02_pandera", work)
        run_notebook("lab03_report", work)
        verify_passing_handoff(work)
        check_reruns_and_package(work)
    print("Day 3 passed: seven distinct practice failures, 77 curated records, stale reruns blocked, and mismatched package rejected.")


if __name__ == "__main__":
    main()
