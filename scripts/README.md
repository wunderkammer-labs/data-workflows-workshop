# Workshop Validation Scripts

These are maintainer utilities for quick sanity checks.

## Validate notebooks and sample CSVs

Runs four lightweight checks:

- All `*.ipynb` code cells compile as Python (ignoring notebook magics like `!pip` and `%`).
- All `*.csv` files have consistent column counts on every row (catches unquoted commas like `Doe, Jane`).
- Each day's output works as the next day's input. This follows the practice collection through all four days (`handoffs.py`) and runs the Day 3 notebook’s input checks against valid and broken handoffs. The script uses the Python standard library.
- The Day 4 starter files match, and the two Day 4 checks reject a changed CSV and an older ZIP.

From the repo root:

```bash
python3 scripts/validate_workshop.py
```


## Exercise Day 3 with Pandera

In the Python 3.11+ notebook environment from [Toolbox Setup](../TOOLBOX_SETUP.md#pandera-how-to-get-it-and-run-it), run `python scripts/validate_day3.py`. It checks the actual notebook cells, the seven expected practice failures, and the 77-record handoff. It tightens a saved rule to verify the report blocks the handoff, then restores the rule and checks the exported pair again.

## Check the Day 4 pair

Run `python3 scripts/verify_day4_pair.py DIRECTORY` on a Day 3 handoff or the supplied `shared_assets/datasets/day-04-start` directory. Add `--package` when checking a staged package with separate `data/` and `checks/` folders. The verifier uses the CSV checksum from the passing report and rejects a different file even if it has the same name and row count.

`.gitattributes` keeps the line endings in every CSV the same on Windows, macOS and Linux. Without it, Git can change the starter CSV on Windows, and the pair check fails.

## Compare a downloaded ZIP

Run `python3 scripts/compare_zips.py REVIEWED_ZIP DOWNLOADED_ZIP`. It says whether the two are exactly the same file and lists any differences inside.
