"""Verify the CSV and passing report before or after packaging them for Day 4."""

import argparse
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re


def verify_pair(data_path: Path, report_path: Path) -> int:
    report = report_path.read_text(encoding="utf-8")
    if data_path.name != "collection_curated.csv":
        raise ValueError("Expected the Day 3 collection_curated.csv file.")
    if not re.search(r"^- \*\*File checked:\*\* `collection_curated\.csv`$", report, re.M):
        raise ValueError("The report does not name collection_curated.csv.")
    if "- **Result:** Passed" not in report.splitlines() or "- **Cells with a problem:** 0" not in report.splitlines():
        raise ValueError("The report must show a passing collection with no problem cells.")
    match = re.search(r"^- \*\*CSV SHA-256:\*\* `([0-9a-f]{64})`$", report, re.M)
    if not match:
        raise ValueError("The report has no CSV checksum. Regenerate it in Day 3 Lab 03, or use both Day 4 starter files.")
    data = data_path.read_bytes()
    if sha256(data).hexdigest() != match[1]:
        raise ValueError("The CSV does not match the report. Use both files from the same Day 3 handoff or starter set.")
    with StringIO(data.decode("utf-8-sig"), newline="") as stream:
        reader = csv.reader(stream, strict=True)
        next(reader, None)
        count = sum(1 for _ in reader)
    if count != 77 or "- **Records checked:** 77" not in report.splitlines():
        raise ValueError(f"Expected a passing report and CSV for 77 records. Found {count} CSV records.")
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--package", action="store_true", help="Read the pair from the package's data and checks folders.")
    args = parser.parse_args()
    data_root = args.directory / "data" if args.package else args.directory
    report_root = args.directory / "checks" if args.package else args.directory
    try:
        count = verify_pair(data_root / "collection_curated.csv", report_root / "validation_report.md")
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Pair check failed: {error}\n")
    print(f"Verified: the report and CSV match for all {count} records.")


if __name__ == "__main__":
    main()
