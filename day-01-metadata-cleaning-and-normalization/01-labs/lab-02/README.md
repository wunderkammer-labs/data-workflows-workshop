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

In every screenshot, a red box and letter mark the item to look for. The steps use the same letters. The letters start again at A in each picture.

---

## Step 1: Fix the spacing

Extra spaces are hard to see, but they make matching values look different.

For `rights`, then `place`, then `creator`:

1. Click the arrow beside the column name.
2. Choose **Edit cells** (A), **Common transforms** (B), **Trim leading and trailing whitespace** (C).
3. Open the same menu and choose **Collapse consecutive whitespace** (D).

   ![The rights column menu opened three levels deep. A marks Edit cells, B marks Common transforms, C marks Trim leading and trailing whitespace, and D marks Collapse consecutive whitespace.](images/trim-menu.png)

| Column | Trim changes | Collapse changes |
|---|---|---|
| rights | 4 cells | 4 cells |
| place | 3 cells | 0 cells |
| creator | 1 cell | 4 cells |

Zero is a useful answer. It means that problem was not there.

## Step 2: Group the rights values

**Clustering** suggests values that may mean the same thing. You decide whether they do.

1. Click the arrow beside `rights`. Choose **Edit cells** (A), then **Cluster and edit…** (B).

   ![The rights column menu. A marks Edit cells, and B marks Cluster and edit in the menu that opens beside it.](images/cluster-menu.png)

2. Click **Cluster** (A). You should see three groups.

   ![The cluster window before any groups appear. A marks the Cluster button in the middle.](images/cluster-start.png)

3. For each group, tick the box under **Merge?** (A) and check **New cell value** (B) against the rulebook. Type over it if it does not match exactly.
4. Click **Merge selected & Close** (C).

   ![The cluster window for rights, with three groups and nothing ticked yet. A marks the Merge box for the last group, B marks its suggested value, cc by 4.0 in lowercase, and C marks Merge selected and Close.](images/cluster-rights.png)

> **Check every suggestion.** OpenRefine offers the most common spelling, which is not always the right one. Here it suggests `cc by 4.0`. The rulebook says `CC BY 4.0`.

## Step 3: Fix the rights values that are left

Clustering misses some matches. Fix those from the facet.

1. In the `rights` facet, point to `All rights reserved` (A) and click **edit** (B).

   ![The rights facet with the pointer on a value. A marks All rights reserved, and B marks the edit link that appears at the end of its line.](images/edit-link.png)

2. Type `Rights Reserved` (A) and click **Apply** (B).

   ![The window for editing a value. A marks the box with Rights Reserved typed in, and B marks Apply.](images/facet-edit.png)

3. Change `CC BY-4.0`, `CC-BY 4.0` and `Creative Commons Attribution 4.0` to `CC BY 4.0`.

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
2. Click **Select all** (A) to tick all five. Correct each **New cell value** to match the rulebook. Two different groups are both `New York City, NY` (B).
3. Click **Merge selected & Close** (C).

   ![The cluster window for place, with five groups ticked and corrected. A marks Select all, B marks the two groups that both become New York City, NY, and C marks Merge selected and Close.](images/cluster-place.png)

4. In the `place` facet, edit the four values that are left: `Albany, New York`, `NYC`, `Rochester, New York` and `Rochestor, NY`.

You should have four places: Albany 14, Buffalo 15, New York City 17 and Rochester 14.

> In this collection, `New York, NY` always means the city. In your own data, check first. It can also be a loose way to write the state.

## Step 5: Fix the creators

1. Cluster `creator`. You should see five groups.
2. OpenRefine suggests `Edith Halloran` (A). Change that to `Halloran, Edith`, so all five are in `Last, First` form. Then click **Select all** (B) and **Merge selected & Close** (C).

   ![The cluster window for creator, with five groups. A marks the suggested value Edith Halloran, which needs changing. B marks Select all and C marks Merge selected and Close.](images/cluster-creator.png)

3. In the facet, change `Pell and Sons Studio` to `Pell & Sons Studio`.
4. Point to `(blank)` (A), click **edit**, type `Not recorded` (B) and click **Apply** (C).

   ![Editing the blank value from the creator facet. A marks blank at the bottom of the facet, B marks the box with Not recorded typed in, and C marks Apply.](images/creator-blank.png)

Leave `Marsh, T.`, `Moreau, C.` and `Osei, D.` alone. An initial might match a full name on the list, but the file does not prove it.

You should have 17 choices, with 7 records marked `Not recorded`.

> `Not recorded` says what you know: the source has no name. `Unknown` or `Anonymous` would say something about the maker that nobody has checked.

## Step 6: Look for possible duplicates

You will not delete or merge any records in this step.

**Titles that match exactly**

1. Click **Remove all** (A) above the facets.

   ![The Facet / Filter tab. A marks the Remove all button above the facets.](images/remove-all.png)

2. Click the arrow beside `title` (A). Choose **Facet** (B), **Customized facets** (C), **Duplicates facet** (D).

   ![The title column menu. A marks the arrow beside title, B marks Facet, C marks Customized facets, and D marks Duplicates facet.](images/duplicates-menu.png)

3. Click `true` (A). Two records appear, MF-0044 and MF-0045 (B).

   ![The duplicates facet for title. A marks true, which is selected, and B marks the two matching rows, MF-0044 and MF-0045, both titled Depot, North Wall.](images/duplicates.png)

4. Compare every column. What is different?

**Titles that nearly match**

1. Click **Remove all**.
2. Open **Cluster and edit…** for `title` and click **Cluster**. One group appears, `River Scene` and `River scene` (A).
3. Click **Close** (B) without merging. The rulebook says not to tidy titles.

   ![The cluster window for title, with one group and nothing ticked. A marks River Scene and River scene, and B marks the Close button at the bottom right.](images/cluster-title.png)

4. Find MF-0001 and MF-0002 in the table and compare them.

**Records that only look alike**

Now compare MF-0003 with MF-0004. They share a studio, year and place, and the titles differ by one letter. Are they the same item?

In a file called `duplicate_notes.md`, write a line for each of the three pairs: the two ids, what you see, and what someone should check. Then compare your notes with the [answer key](../../../shared_assets/datasets/answer-key/duplicates.md).

> **Why keep both?** Two prints of one photograph are two items. If you merge them and you are wrong, a record disappears and nobody downstream can tell. If you keep both with a note, someone can still decide later.

## Step 7: Export two files

OpenRefine exports only the rows you can see. You will use that to split the file.

**First, the records that need review**

1. Click **Remove all**, then add a text facet to `rights`.
2. Click `See curator` (A). Point to `Cc-by` and click **include**. Do the same for `(blank)` (B).

   ![The rights facet with two values chosen. A marks See curator, and B marks the include link that appears beside blank when you point to it.](images/include-values.png)

3. Check that you see **3 matching rows (60 total)** (A). The three records (B) are MF-0028, MF-0043 and MF-0049.

   ![The rights facet with Cc-by, See curator and blank selected. A marks the count, 3 matching rows out of 60, and B marks the three records.](images/review-rows.png)

4. Click **Export** (A), then **Comma-separated value** (B).

   ![The Export menu. A marks the Export button and B marks Comma-separated value.](images/export-csv.png)

5. Find the download, `collection-export-raw-csv.csv`. Rename it `needs_review.csv`.

**Then, the clean records**

1. At the top of the `rights` facet, click **invert** (A).
2. Check that you see **57 matching rows (60 total)** (B).

   ![The rights facet after inverting the selection. A marks the invert link at the top of the facet, and B marks the count, 57 matching rows out of 60.](images/clean-rows.png)

3. Export again. Rename this download `collection_cleaned.csv`.

Check that 57 + 3 = 60. In Lab 03 you will also check that every ID from the original export appears exactly once across the two files.

## Step 8: Save your recipe

1. Open the **Undo / Redo** tab (A) and click **Extract…** (B).

   ![The Undo / Redo tab, listing the cleaning steps. A marks the tab, and B marks the Extract button. The Apply button is beside it.](images/undo-redo.png)

2. Every step should be ticked. Click **Export** (A). The download is called `history.json`.

   ![The Extract operation history window. The cleaning steps are listed and ticked on the left, and the same steps appear as text on the right. A marks the Export button.](images/extract-history.png)

3. Rename it `openrefine_operations.json`, then close the window.

The recipe repeats steps such as spacing fixes and merged values. It does not include your facets, your exports or your reasons, so keep your notes with it.

**Try it (optional).** Create a new project from the messy file. Open **Undo / Redo**, click **Apply…** (beside **Extract…**), choose your recipe and click **Next »**. Match the column names, then click **Run operations** (A). Your cleaning should happen again in a few seconds.

![The Map recipe columns to project columns window, with creator, rights and place matched to columns of the same name. A marks Run operations.](images/apply-recipe.png)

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
