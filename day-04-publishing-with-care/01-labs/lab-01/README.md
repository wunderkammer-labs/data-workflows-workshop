# Lab 01: Build a Publishable Data Package

The goal of this lab is to assemble a ready-to-share package with data, documentation, and checks in one place. This takes about 20 minutes.

**Inputs:** the paired `collection_curated.csv` and `validation_report.md` from Day 3 Lab 03, or the matching starter files in `shared_assets/datasets/day-04-start/`

**Output:** the draft `outputs/dataset-package/` folder. You will finish the license and citation and build the ZIP in [Lab 02](../lab-02/README.md).

## Before You Start

A "package" here means a folder structure that contains everything someone needs to understand and use your data. When you hand off a package, the recipient should not need to ask follow-up questions.

Good packages are self-contained. The data, the documentation, and the quality evidence all travel together.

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

---

## Step 1: Verify and copy the Day 3 pair

Use both files from `day03_work/day04_handoff/`. If you started on Day 4, use both files in `shared_assets/datasets/day-04-start/`.

First, check that the two files belong together. For the starter files, run:

```sh
python3 scripts/verify_day4_pair.py shared_assets/datasets/day-04-start
```

For your own files, replace the last argument with the path to your `day04_handoff` folder. The verifier checks for a passing report for 77 records and compares the CSV's SHA-256 checksum with the one recorded in that report. If it fails, obtain both files from the same successful Day 3 run.

You should see `Verified: the report and CSV match for all 77 records.`

In this lab's folder, `day-04-publishing-with-care/01-labs/lab-01/`, create `outputs/dataset-package/data/`, `outputs/dataset-package/docs/` and `outputs/dataset-package/checks/`. Copy `collection_curated.csv` into `data/` and its `validation_report.md` into `checks/`. Keep the original filenames.

---

## Step 2: Create the README

Create `outputs/dataset-package/README.md` at the top of the package. Start with the title below and add your version and assembly date. Explain where the records came from, what they can be used for, and that the collection is fictional. In Lab 02 you will add the license scope and finish the citation.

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

The date in this draft records when you assembled the package. Choose a release date in Lab 02 and keep it consistent in your citation and deposit worksheet.

---

## Step 3: Create the Data Dictionary

Create `outputs/dataset-package/docs/data_dictionary.csv` with columns:
- Field
- Definition
- Type
- Allowed/Notes

Fill entries for all seven columns: id, title, creator, place, date, description and rights.

Example:

```csv
Field,Definition,Type,Allowed/Notes
id,Unique record identifier,text,MF- followed by four digits
title,Human-readable name for the record,string,Cannot be blank
creator,Person or organization that created the item,text,"Last, First when known; organization name or Not recorded also allowed"
place,Geographic location associated with the item,string,"City, ST from the rulebook"
date,Year associated with the item,text,Four-digit year from 1850 to 2020
description,Additional information about the item,text,May be blank
rights,Simulated reuse status of the described item,text,Public Domain | CC BY 4.0 | Rights Reserved
```

If a value contains a comma, put double quotes around it, as in the `creator` row. Otherwise the comma starts a new column.

Save this file in `docs/`. It preserves field meanings so nobody has to guess what "rights" or "place" really means.

---

## Step 4: Document Origins and Changes

Create `outputs/dataset-package/docs/origins_and_changes.md` describing:
- Identify the original 60-record export and the two partner batches.
- Summarize the Day 1 cleanup and the three records set aside for review.
- Explain how Day 2 screened the batches and accepted the corrected batch B.
- Summarize the Day 3 checks on the combined 77 records and point to the passing report.
- Give the package assembly date. If you started on Day 4, say you used the supplied starter files and summarize the earlier steps using the workshop notes.

Keep it brief. A few sentences on each point is enough. The goal is trust: a reader can see the chain of custody.

---

## Step 5: Verify the pair inside the package

Run this check after copying the two files. If you are using the notebook, skip this step. Check 2 covers it in Lab 02.

```sh
python3 scripts/verify_day4_pair.py --package day-04-publishing-with-care/01-labs/lab-01/outputs/dataset-package
```

You should see a match for all 77 records. Verify again if either packaged file changes. Keep the practice report separately, as it describes the deliberately flawed practice dataset.

---

## Step 6: Review Your Package Structure

Your folder should now look like:

```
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

Walk through each file and make sure it makes sense. Imagine you are receiving this package for the first time. Would you know what to do with it?

---

## Checkpoint

Before moving on, confirm:

- [ ] `outputs/dataset-package/data/` contains your CSV
- [ ] `outputs/dataset-package/README.md` explains the dataset
- [ ] `outputs/dataset-package/docs/data_dictionary.csv` defines each field
- [ ] `outputs/dataset-package/docs/origins_and_changes.md` documents the data's history
- [ ] The packaged CSV and report pass the pair verifier

If all five are checked, you are ready for Lab 02.

---

## If Something Went Wrong

**Folder structure looks wrong:** Compare your folder with the example above and move any misplaced files.

**README is too long or too short:** Aim for one page. If you find yourself writing paragraphs, break them into bullet points.

**Data dictionary is confusing:** Each row should answer "what does this column mean?" Keep definitions short and specific.

**Missing or mismatched report:** Rerun Day 3 Lab 03 and take both files from the successful handoff. If you skipped Day 3, use both supplied starter files.
