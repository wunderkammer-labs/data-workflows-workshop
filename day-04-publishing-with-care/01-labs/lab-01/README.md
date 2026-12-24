# Lab 01: Build a Publishable Data Package

Put the data, its documentation and its quality report in one folder, so that someone who has never met you can understand and use it. Allow about 20 minutes.

**Input:** `collection_curated.csv` and `validation_report.md` from Day 3 Lab 03, or the matching starter files in `shared_assets/datasets/day-04-start/`

**Output:** a draft package in `outputs/dataset-package/`. You add the license and citation and build the ZIP in [Lab 02](../lab-02/README.md).

## Before you start

### Get the workshop files

1. [Download the whole workshop (ZIP)](https://github.com/wunderkammer-labs/data-workflows-workshop/archive/refs/heads/main.zip) and unzip it. Skip this if you already have it.
2. Check that you have Python 3.11 or newer. See [Toolbox Setup](../../../TOOLBOX_SETUP.md#python-and-colab).
3. Open a terminal and move into the workshop folder. If you unzipped it in Documents, type `cd Documents/data-workflows-workshop-main`. [New to the terminal?](../../../TOOLBOX_SETUP.md#what-is-a-terminal)

Run every command in this lab from that folder. The commands start with `python3`. On Windows, type `python` instead.

### If you cannot install Python

You still need the workshop files from step 1 above. Skip the terminal, and use the checks notebook instead. It runs in your browser with a Google account.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wunderkammer-labs/data-workflows-workshop/blob/main/day-04-publishing-with-care/01-labs/lab-01/notebooks/day04_checks.ipynb)

Run its setup cell now. Where a lab gives a command, run the matching check:

| Command in the lab | Check in the notebook |
|---|---|
| Lab 01, Step 1 | Check 1 |
| Lab 01, Step 5, and Lab 02, Step 4 | Check 2, once your ZIP is finished |
| Lab 02, Step 5 | Check 3 |

You can do everything else with a text editor and your file manager. Lab 03 is optional and needs Python.

## Step 1: Check and copy the Day 3 files

Use both files from your `day03_work/day04_handoff/` folder. If you are starting on Day 4, use both files in `shared_assets/datasets/day-04-start/`.

1. Check that the two files belong together. For the starter files, run:

   ```sh
   python3 scripts/verify_day4_pair.py shared_assets/datasets/day-04-start
   ```

   For your own files, replace the last part with the path to your `day04_handoff` folder.

2. You should see `Verified: the report and CSV match for all 77 records.` If you do not, take both files again from the same successful Day 3 run.
3. In this lab's folder, `day-04-publishing-with-care/01-labs/lab-01/`, make a folder called `outputs`. Inside it, make `dataset-package`, and inside that make three folders: `data`, `docs` and `checks`.
4. Copy `collection_curated.csv` into `data/` and `validation_report.md` into `checks/`. Keep the filenames as they are.

The script confirms that the report shows a pass for 77 records. It also compares the CSV's **checksum**, a fingerprint of the file, with the one written in the report. If even one character of the CSV changes, the two no longer match.

## Step 2: Write the README

Create `outputs/dataset-package/README.md`. It says where the records came from, what they can be used for, and that the collection is fictional. Start from this text and add your assembly date:

```text
# Mill Ferry Community Archive Catalogue (Practice Dataset)

Version: 1.0.0
Assembled: [your assembly date]
Source: The fictional Mill Ferry Community Archive export and two accepted
partner batches. See docs/origins_and_changes.md for the workflow.

This catalogue has 77 fictional records for practising data cleaning,
validation and publishing. The cities are real. The people, organizations,
items and events were invented for this workshop.

The CSV describes items. Its rights column records each item's simulated
reuse status. See LICENSE for the scope of the package license and
CITATION.cff for the dataset citation.
```

This date is the day you put the package together. In Lab 02 you choose a release date and add the license scope and citation.

## Step 3: Write the data dictionary

A data dictionary explains each column, so nobody has to guess what "rights" or "place" means. Create `outputs/dataset-package/docs/data_dictionary.csv` with one row for each of the seven columns:

```csv
Field,Definition,Type,Allowed/Notes
id,Unique record identifier,text,MF- followed by four digits
title,Human-readable name for the record,text,Cannot be blank
creator,Person or organization that created the item,text,"Last, First when known; organization name or Not recorded also allowed"
place,Geographic location associated with the item,text,"City, ST from the rulebook"
date,Year associated with the item,text,Four-digit year from 1850 to 2020
description,Additional information about the item,text,May be blank
rights,Simulated reuse status of the described item,text,Public Domain | CC BY 4.0 | Rights Reserved
```

If a value contains a comma, put double quotes around it, as in the `creator` row. Otherwise the comma starts a new column.

## Step 4: Record origins and changes

Create `outputs/dataset-package/docs/origins_and_changes.md`. A few sentences on each point is enough:

- **Sources:** the original 60-record export and the two partner batches.
- **Day 1:** the cleanup, and the three records set aside for review.
- **Day 2:** how the batches were screened, and how the corrected batch B was accepted.
- **Day 3:** the checks on the combined 77 records, and where to find the passing report.
- **Date:** when you put the package together.

If you started on Day 4, say that you used the supplied starter files, and summarize the earlier days from the workshop notes.

## Step 5: Verify the pair inside the package

Run the check again on the copies in your package. If you are using the notebook, skip this step. Check 2 covers it in Lab 02.

```sh
python3 scripts/verify_day4_pair.py --package day-04-publishing-with-care/01-labs/lab-01/outputs/dataset-package
```

You should see the same `Verified` message. Run this again if either file changes.

Leave `practice_report.md` from Day 3 out of the package. It describes the practice file with deliberate mistakes, not this one.

## Step 6: Review the package

Your folder should look like this:

```text
outputs/dataset-package/
    README.md
    data/
        collection_curated.csv
    docs/
        data_dictionary.csv
        origins_and_changes.md
    checks/
        validation_report.md
```

Open each file as if someone had just sent you the package. Could you use the data without asking a question?

## Checkpoint

You are ready for [Lab 02](../lab-02/README.md) when:

- [ ] All five files are in the right folders
- [ ] The README explains what the dataset is and that it is fictional
- [ ] The data dictionary covers all seven columns
- [ ] `origins_and_changes.md` covers the sources and Days 1 to 3
- [ ] The packaged CSV and report pass the check in Step 5, or you will use Check 2 in Lab 02

## If something went wrong

| Problem | What to try |
|---|---|
| The check fails, or the report is missing | Run Day 3 Lab 03 again and take both files from that run. If you skipped Day 3, use both starter files |
| The terminal cannot find the script or folder | Make sure you are in the workshop folder, not in this lab's folder |
| The data dictionary has extra columns when you open it | Look for a value with a comma and no double quotes around it |
