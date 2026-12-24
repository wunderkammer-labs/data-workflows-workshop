# Lab 02: Clean and Record

Fix the problems you found, set aside what you cannot decide, and save a record of every step. Allow about 40 minutes.

**You need**

- Your OpenRefine project from Lab 01. If you skipped that lab, do its Steps 1 to 3 first.
- The [Collection Rulebook](../../../shared_assets/RULEBOOK.md)

**You will make**

| File | What it is |
|---|---|
| `collection_cleaned.csv` | 57 clean records, used on Day 2 |
| `needs_review.csv` | 3 records with unclear rights |
| `duplicate_notes.md` | Your notes on records that look alike |
| `openrefine_operations.json` | Your cleaning recipe: the steps you took, saved so they can be repeated |

Save them in your workshop folder. If you downloaded the whole workshop, you can use this lab's `outputs/` folder.

An [answer key](../../../shared_assets/datasets/README.md#answer-key) is available. Try each step first.

**You can undo anything.** Open the **Undo / Redo** tab on the left and click the last step you want to keep.

---

## Step 1: Fix the spacing

Extra spaces are hard to see, but they make matching values look different.

For `rights`, then `place`, then `creator`:

1. Click the arrow beside the column name.
2. Choose **Edit cells**, **Common transforms**, **Trim leading and trailing whitespace**.
3. Open the same menu and choose **Collapse consecutive whitespace**.

| Column | Trim changes | Collapse changes |
|---|---|---|
| rights | 4 cells | 4 cells |
| place | 3 cells | 0 cells |
| creator | 1 cell | 4 cells |

Zero is a useful answer. It means that problem was not there.

## Step 2: Group the rights values

**Clustering** suggests values that may mean the same thing. You decide whether they do.

1. Click the arrow beside `rights`. Choose **Edit cells**, then **Cluster and edit…**.
2. Click **Cluster**. You should see three groups.
3. For each group, tick **Merge?** and check **New cell value** against the rulebook. Type over it if it does not match exactly.
4. Click **Merge selected & Close**.

> **Check every suggestion.** OpenRefine offers the most common spelling, which is not always the right one. Here it suggests `cc by 4.0`. The rulebook says `CC BY 4.0`.

![The cluster window for rights, before any changes. There are three groups. The new cell value for the last one is cc by 4.0, in lowercase, and needs correcting.](images/cluster-rights.png)

## Step 3: Fix the rights values that are left

Clustering misses some matches. Fix those from the facet.

1. In the `rights` facet, point to `All rights reserved` and click **edit**.
2. Type `Rights Reserved` and click **Apply**.
3. Change `CC BY-4.0`, `CC-BY 4.0` and `Creative Commons Attribution 4.0` to `CC BY 4.0`.

![Editing a value from the rights facet. A box beside the facet contains the text Rights Reserved, with Apply and Cancel buttons below it.](images/facet-edit.png)

**Leave `Cc-by`, `See curator` and `(blank)` alone.** Creative Commons licenses come in several versions, and `Cc-by` does not say which one applies. If you add a version, you are making a promise on someone else's behalf. These three records need an answer from the archive.

Your facet should now show:

| Value | Records |
|---|---|
| CC BY 4.0 | 20 |
| Public Domain | 22 |
| Rights Reserved | 15 |
| Cc-by | 1 |
| See curator | 1 |
| (blank) | 1 |

## Step 4: Fix the places

1. Open **Cluster and edit…** for `place` and click **Cluster**. You should see five groups.
2. Tick all five. Correct each **New cell value** to match the rulebook. Two different groups are both `New York City, NY`.
3. Click **Merge selected & Close**.

![The cluster window for place. Five groups are ticked, and their new values are Albany, NY; Buffalo, NY; Rochester, NY; and New York City, NY twice.](images/cluster-place.png)

4. In the `place` facet, edit the four values that are left: `Albany, New York`, `NYC`, `Rochester, New York` and `Rochestor, NY`.

You should have four places: Albany 14, Buffalo 15, New York City 17 and Rochester 14.

> In this collection, `New York, NY` always means the city. In your own data, check first. It can also be a loose way to write the state.

## Step 5: Fix the creators

1. Cluster `creator`. You should see five groups.
2. Merge all five in `Last, First` form. OpenRefine suggests `Edith Halloran`, so change that to `Halloran, Edith`.
3. In the facet, change `Pell and Sons Studio` to `Pell & Sons Studio`.
4. Point to `(blank)`, click **edit**, type `Not recorded` and click **Apply**.

Leave `Marsh, T.`, `Moreau, C.` and `Osei, D.` alone. An initial might match a full name on the list, but the file does not prove it.

You should have 17 choices, with 7 records marked `Not recorded`.

> `Not recorded` says what you know: the source has no name. `Unknown` or `Anonymous` would say something about the maker that nobody has checked.

## Step 6: Look for possible duplicates

You will not delete or merge any records in this step.

**Titles that match exactly**

1. Click **Remove all** above the facets.
2. Click the arrow beside `title`. Choose **Facet**, **Customized facets**, **Duplicates facet**.
3. Click `true`. Two records appear, MF-0044 and MF-0045.
4. Compare every column. What is different?

**Titles that nearly match**

1. Click **Remove all**.
2. Open **Cluster and edit…** for `title` and click **Cluster**. One group appears, `River Scene` and `River scene`.
3. Click **Close** without merging. The rulebook says not to tidy titles.
4. Find MF-0001 and MF-0002 in the table and compare them.

**Records that only look alike**

Now compare MF-0003 with MF-0004. They share a studio, year and place, and the titles differ by one letter. Are they the same item?

In a file called `duplicate_notes.md`, write a line for each of the three pairs: the two ids, what you see, and what someone should check. Then compare your notes with the [answer key](../../../shared_assets/datasets/answer-key/duplicates.md).

> **Why keep both?** Two prints of one photograph are two items. If you merge them and you are wrong, a record disappears and nobody downstream can tell. If you keep both with a note, someone can still decide later.

## Step 7: Export two files

OpenRefine exports only the rows you can see. You will use that to split the file.

**First, the records that need review**

1. Click **Remove all**, then add a text facet to `rights`.
2. Click `See curator`. Point to `Cc-by` and click **include**. Do the same for `(blank)`.
3. Check that you see **3 matching rows (60 total)**.
4. Click **Export**, then **Comma-separated value**.
5. Find the download, `collection-export-raw-csv.csv`. Rename it `needs_review.csv`.

![The rights facet with Cc-by, See curator and blank selected. The table shows the three matching records: MF-0028, MF-0043 and MF-0049.](images/review-rows.png)

**Then, the clean records**

1. At the top of the `rights` facet, click **invert**.
2. Check that you see **57 matching rows (60 total)**.
3. Export again. Rename this download `collection_cleaned.csv`.

Check that 57 + 3 = 60. In Lab 03 you will also check that every ID from the original export appears exactly once across the two files.

## Step 8: Save your recipe

1. Open the **Undo / Redo** tab and click **Extract…**. Every step should be ticked.
2. Click **Export**. The download is called `history.json`.
3. Rename it `openrefine_operations.json`, then close the window.

![The Extract operation history window. Every cleaning step is listed and ticked on the left. The same steps appear as text on the right, with an Export button between them.](images/extract-history.png)

The recipe repeats steps such as spacing fixes and merged values. It does not include your facets, your exports or your reasons, so keep your notes with it.

**Try it (optional).** Create a new project from the messy file. Open **Undo / Redo**, click **Apply…**, choose your recipe and click **Next »**. Match the column names, then click **Run operations**. Your cleaning should happen again in a few seconds.

You can also compare your recipe with [the one in the answer key](../../../shared_assets/datasets/answer-key/openrefine_operations.json). The steps may differ. The results should match.

## Step 9: Start the documentation

Copy these two templates and fill in what you know so far:

- [Data dictionary](deliverables/data_dictionary_template.md): what each column means
- [Dataset README](deliverables/dataset_readme_template.md): where the data came from and what you did to it

Ten minutes is plenty today. You will finish them on Day 4.

---

## Checkpoint

- [ ] `collection_cleaned.csv` has 57 records
- [ ] `needs_review.csv` has MF-0028, MF-0043 and MF-0049
- [ ] `duplicate_notes.md` covers three pairs
- [ ] `openrefine_operations.json` holds your recipe

Next: [Lab 03](../lab-03/README.md)

## If something went wrong

| What you see | What to do |
|---|---|
| No groups appear | Click **Cluster**. OpenRefine waits for you to ask |
| You merged the wrong values | Open **Undo / Redo** and click the last step you want to keep |
| Your totals are different | Check the facet for a value you missed. Then check the spacing steps |
| The export has too many or too few rows | Look at the row count above the table before you export |
| You cannot finish in time | Use the supplied [cleaned file](../../../shared_assets/datasets/day-02-start/collection_cleaned.csv) for Lab 03 |
