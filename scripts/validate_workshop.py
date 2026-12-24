#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

import handoffs
from compare_zips import differences
from verify_day4_pair import verify_pair


REPO_ROOT = Path(__file__).resolve().parents[1]


def iter_notebooks() -> list[Path]:
    return sorted(REPO_ROOT.rglob("*.ipynb"))


def iter_csv_files() -> list[Path]:
    return sorted(REPO_ROOT.rglob("*.csv"))


def compile_notebook_code_cells(notebook_path: Path) -> list[str]:
    nb = json.loads(notebook_path.read_text(encoding="utf-8"))
    errors: list[str] = []

    for idx, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue

        src = "".join(cell.get("source", ""))
        lines: list[str] = []
        for line in src.splitlines():
            stripped = line.lstrip()
            if stripped.startswith("!") or stripped.startswith("%"):
                continue
            lines.append(line)

        py = "\n".join(lines).strip()
        if not py:
            continue

        try:
            compile(py, f"{notebook_path}#cell{idx}", "exec")
        except SyntaxError as exc:
            errors.append(
                f"{notebook_path} cell {idx}: {exc.msg} (line {exc.lineno})"
            )

    return errors


def validate_csv_shape(csv_path: Path) -> list[str]:
    errors: list[str] = []

    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        try:
            header = next(reader)
        except StopIteration:
            return [f"{csv_path}: empty CSV"]

        expected = len(header)
        for line_no, row in enumerate(reader, start=2):
            if len(row) != expected:
                errors.append(
                    f"{csv_path}: line {line_no} has {len(row)} columns; expected {expected}"
                )
                break

    return errors


def check_day4() -> list[str]:
    """Check the Day 4 starter pair and both Day 4 checks, using files that should fail too."""
    errors: list[str] = []
    starter = REPO_ROOT / "shared_assets/datasets/day-04-start"
    report = starter / "validation_report.md"
    try:
        verify_pair(starter / "collection_curated.csv", report)
    except (OSError, ValueError, csv.Error) as exc:
        errors.append(f"Day 4 starter files: {exc}")

    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        changed = folder / "collection_curated.csv"
        changed.write_bytes((starter / "collection_curated.csv").read_bytes().replace(b"Rights Reserved", b"Public Domain", 1))
        try:
            verify_pair(changed, report)
            errors.append("The Day 4 pair check accepted a changed CSV")
        except ValueError:
            pass

        def build(name: str, notes: str) -> Path:
            path = folder / name
            with ZipFile(path, "w") as archive:
                archive.writestr("README.md", "Sandbox DOI (practice): 10.5072/zenodo.1")
                archive.writestr("docs/origins_and_changes.md", notes)
            return path

        reviewed = build("reviewed.zip", "final notes")
        copy = folder / "copy.zip"
        copy.write_bytes(reviewed.read_bytes())
        if differences(reviewed, copy):
            errors.append("The ZIP comparison rejected an identical copy")
        if not differences(reviewed, build("older.zip", "earlier notes")):
            errors.append("The ZIP comparison accepted an older ZIP")
    return errors


def main() -> int:
    all_errors: list[str] = []

    for nb_path in iter_notebooks():
        all_errors.extend(compile_notebook_code_cells(nb_path))

    for csv_path in iter_csv_files():
        all_errors.extend(validate_csv_shape(csv_path))

    all_errors.extend(handoffs.check())
    all_errors.extend(check_day4())

    if all_errors:
        print("Validation failed:\n")
        for err in all_errors:
            print("-", err)
        return 1

    print("OK: notebooks compile (excluding magics), CSVs are well-formed, and each day's output works in the next day.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

