# Lab 03: Make a Practice Report and a Handoff Report

Allow about 20 minutes. Use the same rules on two datasets, then explain why their results differ.

## 1. Bring three files

- `collection_combined.csv` from Lab 01
- `validation_schema.py`, the rules saved in Lab 02
- [practice_with_problems.csv](../../../shared_assets/datasets/day-03-start/practice_with_problems.csv), which has deliberate problems

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wunderkammer-labs/data-workflows-workshop/blob/main/day-03-quality-gates-and-reuse/01-labs/lab-03/notebooks/lab03_report.ipynb)

Open it in Colab with the button above, or download [lab03_report.ipynb](notebooks/lab03_report.ipynb) for Jupyter. Run the installation and workspace cells. Upload all three files if Colab prompts you. If using Jupyter, put the files together in your home directory's `day03_work` folder. The report reads the rules you saved in Lab 02. After modifying a rule there, save it again before rerunning this notebook.

## 2. Read both reports

Run the remaining cells. Start with the practice report. The completed rules find **seven bad cells in eight records** (A). The report lists each cell once, with its row, column, value, failed checks, why it matters and what someone should do next. Row numbers count the header as row 1.

- A blank ID can fail both the required-value check and the format check (B). It still counts as one cell.
- The repeated ID appears in two different cells. Each row needs to be checked, so each counts once.
- Compare your results with the [practice answer key](../../../shared_assets/datasets/answer-key/practice_report.md).

![The practice quality report. A marks 7 cells with a problem and the result, Not ready to share. B marks the first row of the problem table: a blank ID that failed two checks. The repeated ID MF-0067 is listed on two separate rows.](images/practice-report.png)

The pictures show Jupyter. Colab looks a little different, but the results should match.

If the practice report warns that it missed any of the seven known problem cells, check the uploaded file and your saved rules before interpreting the collection report.

Then read the collection report. With the completed rules, the collection has **77 records and zero bad cells** (A). The report also gives the checksum of the CSV (B), which Day 4 uses. A passing report means it satisfied the saved checks. Someone still needs to verify factual claims and rights against their sources.

![The collection quality report, for 77 records. A marks 0 cells with a problem and the result, Passed. B marks the CSV SHA-256 checksum.](images/collection-report.png)

## 3. Save the handoff

Use the matching pair in `day03_work/day04_handoff/`:

- `collection_curated.csv`
- `validation_report.md`

The separate `practice_report.md` stays in your work folder. If the collection fails or has the wrong record count, read `day03_work/validation_report.md` to diagnose it. The notebook withholds the Day 4 pair on a failed run. The passing report records the CSV checksum so Day 4 can verify that the report and data match. Download both files from Colab's Files panel before closing the runtime.

Next: [Day 4](../../../day-04-publishing-with-care/README.md).
