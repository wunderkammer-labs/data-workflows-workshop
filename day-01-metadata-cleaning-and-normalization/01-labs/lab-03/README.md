# Lab 03: Check Your Work

Cleaning changes data. Checking tells you whether the changes worked. You will run a short notebook that compares your file with the rulebook. Allow about 15 minutes.

**You need**

- `collection_cleaned.csv` from Lab 02, or the [supplied copy](../../../shared_assets/datasets/day-02-start/collection_cleaned.csv)
- The [original export](../../../shared_assets/datasets/day-01-start/collection_export_raw.csv) and your `needs_review.csv` (or the [supplied review file](../../../shared_assets/datasets/answer-key/needs_review.csv))
- A Google account, to run the notebook in Colab

**You will make**

- A short check summary to keep with your files

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wunderkammer-labs/data-workflows-workshop/blob/main/day-01-metadata-cleaning-and-normalization/01-labs/lab-03/notebooks/day01_validation.ipynb)

You do not need to write any code. A **notebook** is a page of notes and small blocks of code, called cells. You run each cell and read the result below it.

> Colab runs on Google's computers, so uploading a file sends it to Google. That is fine for this fictional collection. Check your organization's rules before you upload real records.

---

## Step 1: Open the notebook

Click **Open in Colab** above and sign in with a Google account. If the button does not work, download [the notebook](notebooks/day01_validation.ipynb), go to [Colab](https://colab.research.google.com), and choose **File**, then **Upload notebook**.

To run a cell, point to it and click the round play button on its left. Run the cells in order. Colab may warn you that the notebook came from GitHub before it runs the first one.

The pictures below show the results in Jupyter. Colab looks a little different, but the results should match.

## Step 2: Upload your file

Run the first cell. Put the original and both exports in the same folder. Click the upload button and select all three CSVs together.

## Step 3: Load and look

Run the second cell. You should see the first five records, with `id` (A) first and `rights` (B) last.

![A table of the first five records. A marks the first column, id, and B marks the last column, rights.](images/first-records.png)

## Step 4: Count

Run the third cell. You should see:

- 57 records (A)
- 0 blanks in every column except `description`, which has 3. The rulebook lets a description be blank
- No repeated ids (B)

![The count results. A marks Records: 57. Below it is the number of blanks in each column, with 3 in description and 0 in the rest. B marks Repeated ids: none.](images/count-results.png)

The cell also checks the review file, the form of each id, the years, and that every id from the original export appears exactly once. It prints nothing about these. If one fails, the summary in Step 6 lists it.

## Step 5: Compare with the rulebook

Run the fourth cell. It lists every rights value and place in your file, then anything the rulebook does not allow. You should see **Not allowed: none** twice, once for rights (A) and once for places (B).

![The rights values and places in the file, with a count for each. A marks Not allowed: none under rights, and B marks the same line under place.](images/rulebook-results.png)

## Step 6: Save the summary

Run the last cell. It should end with **Result: Ready for Day 2** (A). Copy the summary into a file called `check_summary.md` in your workshop folder. If it lists something to fix, go back to your OpenRefine project, fix it, export again, and run the notebook from the top.

![The Day 1 check summary: 57 records, 3 review records and 7 records with no creator name in the source. A marks Result: Ready for Day 2.](images/check-summary.png)

**Want to see a check fail?** In a separate copy of the cleaned file, replace one ID with an ID from the review file. Keep the filename the same and run the notebook with that copy. It should identify an extra ID and a missing one.

## What these checks cannot tell you

A passing check means the file follows the rules. It does not mean the facts are true. If a record says `Public Domain` and should say `Rights Reserved`, it still passes. That is why you wrote notes and set records aside.

---

## Checkpoint

- [ ] The notebook ran from top to bottom
- [ ] The summary says **Ready for Day 2**
- [ ] You saved the summary with your other files

That is the end of Day 1.

## If something went wrong

| What you see | What to do |
|---|---|
| "Provide all three CSVs" | Check the filenames and upload all three together |
| The file was there earlier, but has gone | Colab clears uploads when a session ends. Run the first cell again |
| "Missing columns" | Check that you exported from OpenRefine as **Comma-separated value** |
| 60 records instead of 57 | The three review records are still in the file. Repeat Lab 02, Step 7 |

**Without Colab:** install Python 3.11 or newer, then run `pip install pandas notebook`. Start Jupyter in the `notebooks` folder and set `local_folder` in the second code cell to the folder containing the three files. See [Toolbox Setup](../../../TOOLBOX_SETUP.md).
