# Lab 01: Import and Inspect

Look before you change anything. You will open a messy list of records, see what is wrong with it, and choose what to fix. Allow about 15 minutes.

**You need**

- OpenRefine, installed and running. See [Toolbox Setup](../../../TOOLBOX_SETUP.md#openrefine).
- The messy export: [collection_export_raw.csv](../../../shared_assets/datasets/day-01-start/collection_export_raw.csv). Download it to a new folder for your workshop files.
- The [Collection Rulebook](../../../shared_assets/RULEBOOK.md), open in another tab.

**You will make**

- Three written cleaning targets

The records come from the Mill Ferry Community Archive, a [fictional archive](../../../shared_assets/datasets/README.md) made for this workshop.

---

## Step 1: Create a project

1. In OpenRefine, choose **Create project**, then **This Computer**.
2. Choose `collection_export_raw.csv` and click **Next »**.
3. Check the preview. You should see seven columns: `id`, `title`, `creator`, `place`, `date`, `description` and `rights`.
4. Leave the settings as they are. **Trim leading & trailing whitespace from strings** should be unticked, because you will fix spacing yourself in Lab 02.
5. Click **Create project »** at the top right.

![OpenRefine's preview of the file. The seven column names are across the top. Below, CSV is selected, commas separate the columns, one line is used for column headers, and the trim option is unticked.](images/import-preview.png)

You should see **60 rows** above the table. OpenRefine saves your project as you work. Your original file does not change.

## Step 2: List the rights values

A **facet** lists every different value in a column and counts how often each one appears.

1. Click the arrow beside the `rights` column name.
2. Choose **Facet**, then **Text facet**.

A panel opens on the left with **16 choices**. The rulebook allows three. Scroll to the bottom of the list to find `(blank)`, which means one record has no rights value at all.

Some values are the same thing written differently, such as `PUBLIC DOMAIN` and `Public domain`. Others are a different kind of problem. Look for `See curator` and `Cc-by`. What would you need to know before changing them?

## Step 3: List the places and creators

Add a text facet to `place`, then to `creator`, in the same way.

- **Place** has 19 choices for only four cities. Look for `NYC`, `NY, New York` and `Rochestor, NY`.
- **Creator** has 30 choices. Look for `Edith Halloran` and `Halloran, Edith`. Two records have no creator.

![OpenRefine with three facets on the left, for rights, place and creator, each listing many spellings with counts. The table of records is on the right.](images/three-facets.png)

Now find `Marsh, T.`, `Marsh, Theodore` and `Marsh, Thomas`. Can you tell who `Marsh, T.` is? The file does not say, so you will leave that name alone.

## Step 4: Write three cleaning targets

Compare each facet with the rulebook. Write one target for each column. A good target says what the finished column will look like, and what you will not change. For example:

> Place: every record uses one of the four agreed forms, such as `Albany, NY`.

Save your targets in your workshop folder. You will need them in Lab 02.

## Step 5: Save a copy of the project (optional)

Click **Export** at the top right, then **OpenRefine project archive to file**. To open the copy later, use **Import project** on OpenRefine's first screen.

---

## Checkpoint

- [ ] Your project has 60 rows and seven columns
- [ ] You have facets for rights, place and creator
- [ ] You have three written targets
- [ ] You can name one value that needs a person's answer, not a spelling fix

Next: [Lab 02](../lab-02/README.md)

## If something went wrong

| What you see | What to do |
|---|---|
| One wide column instead of seven | Start again, and choose **commas (CSV)** on the preview screen |
| Column names appear as the first record | Start again, and tick **Parse next 1 line(s) as column headers** |
| Fewer than 60 rows | Click **Remove all** above the facets |
| Your counts are lower than the ones here | The trim option may have been ticked. You can carry on, but some spacing fixes in Lab 02 will change 0 cells |
