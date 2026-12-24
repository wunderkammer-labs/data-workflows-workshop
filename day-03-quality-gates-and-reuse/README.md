# Day 03: Check Data and Explain the Results

Mill Ferry’s accepted files are ready for closer checks. Combine them, write three rules from the [Collection Rulebook](../shared_assets/RULEBOOK.md), then use the same saved rules to report on both a practice file and the real 77-record workshop collection.

## Plan for the day

| Part | What you do | Suggested time |
|---|---|---|
| [Primer](00-primer/concepts.md) | Learn what a quality check can establish | 5 minutes |
| [Lab 01](01-labs/lab-01/README.md) | Combine and profile the three Day 2 exports | 15 minutes |
| [Lab 02](01-labs/lab-02/README.md) | Write, save and test reusable Pandera rules | 25 minutes |
| [Lab 03](01-labs/lab-03/README.md) | Run the two reports and prepare the Day 4 handoff | 20 minutes |

You can start here using the [Day 3 starting files](../shared_assets/datasets/README.md#starting-files). Work in Colab or in Jupyter with Python 3.11 or newer. For Jupyter, [download the whole workshop (ZIP)](https://github.com/wunderkammer-labs/data-workflows-workshop/archive/refs/heads/main.zip) to get every file at once. See [Toolbox Setup](../TOOLBOX_SETUP.md#pandera-how-to-get-it-and-run-it) for the tested install.

## What to keep

- `collection_combined.csv` and `validation_schema.py`, which let you repeat the check
- `practice_report.md`, your evidence that the rules catch intentionally planted problems
- `day04_handoff/collection_curated.csv` and `day04_handoff/validation_report.md`, the matching collection and passing report for Day 4

The [quick reference](02-job-aids/quick_reference.md), [troubleshooting guide](02-job-aids/troubleshooting.md) and [glossary](00-primer/glossary_day.md) are available as you work. Finish with the [knowledge check](03-assessments/knowledge_check.md) or the [performance task](03-assessments/performance_task.md).
