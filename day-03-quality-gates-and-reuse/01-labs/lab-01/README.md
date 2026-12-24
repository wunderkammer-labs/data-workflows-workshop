# Lab 01: Profile the Day 2 Handoff

Load and profile all 77 records accepted on Day 2. Allow about 15 minutes.

## 1. Gather the inputs

Use your Day 2 outputs or the supplied copies. Put all three CSVs in one folder:

| File | Records |
|---|---:|
| [collection_cleaned.csv](../../../shared_assets/datasets/day-03-start/collection_cleaned.csv) | 57 |
| [partner_batch_a.csv](../../../shared_assets/datasets/day-03-start/partner_batch_a.csv) | 10 |
| [partner_batch_b_fixed.csv](../../../shared_assets/datasets/day-03-start/partner_batch_b_fixed.csv) | 10 |

Keep the original quarantined batch outside this set. NiFi's accepted route means the pattern found no disallowed rights value. The profiler still checks that each CSV parses, has the agreed columns, contains the expected number of records and has unique, nonblank IDs across the whole handoff.

## 2. Open and run the notebook

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wunderkammer-labs/data-workflows-workshop/blob/main/day-03-quality-gates-and-reuse/01-labs/lab-01/notebooks/lab01_profile.ipynb)

Choose one route:

- **Colab:** Click **Open in Colab** above and sign in with a Google account. Run the workspace cell and select all three CSVs together when prompted.
- **Jupyter:** Download [lab01_profile.ipynb](notebooks/lab01_profile.ipynb) and open it locally with pandas installed. Put all three files in `day03_work` inside your home folder. The workspace cell prints the path.

Run the cells in order. The combine step should report **77 records, 7 columns** (A). If it names a missing or invalid file, fix that input before carrying on. A duplicate-ID error identifies the earlier file and line as well as the current file.

![The result of the combine step, a table of the first five records. A marks 77 records, 7 columns, printed above it.](images/combined-records.png)

The pictures show Jupyter. Colab looks a little different, but the results should match.

## 3. Profile the records

1. Check the size of the table (A) and the counts of blank fields below it. The [rulebook](../../../shared_assets/RULEBOOK.md) permits a blank description.

   ![The blank counts for each column: 3 in description and 0 in every other column. A marks the size of the table, 77 rows and 7 columns.](images/blank-counts.png)

2. Compare the observed places and rights values (A) with the rulebook.

   ![A marks two lists. The first has the rights values CC BY 4.0, Public Domain and Rights Reserved. The second has the places Albany, Buffalo, New York City and Rochester, each followed by NY.](images/observed-values.png)

3. Write three candidate quality checks, such as the expected ID shape, the agreed places, or the valid year range.
4. Save `collection_combined.csv` (A) by running the final cell. In Colab, download the saved CSV before ending the session.

   ![The final cell and its result. A marks the name of the saved file, collection_combined.csv.](images/combined-saved.png)

A new profiling attempt moves the previous combined CSV, rules and handoff into `day03_work/archive/`. Finish a successful combine and save before proceeding.

Next: [Lab 02](../lab-02/README.md).
