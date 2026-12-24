# Troubleshooting

## OpenRefine

| What you see | What to do |
|---|---|
| The page does not open | Go to `http://127.0.0.1:3333` in your browser. If nothing loads, start OpenRefine again |
| Accented letters look like `Ã©` | Create the project again. On the preview screen, set **Character encoding** to `UTF-8` |
| Column names appear as the first record | Create the project again, with **Parse next 1 line(s) as column headers** ticked |
| Fewer rows than you expect | A facet is filtering the table. Click **Remove all** |
| A facet still lists a value you fixed | Look for extra spaces. Trim and collapse the column |
| The cluster window is empty | Click **Cluster**. If it is still empty, there is nothing to suggest |
| A cell changed that should not have | Open **Undo / Redo** and click the last step you want to keep |
| A recipe does not apply | Check that the column names match your project's |
| The recipe is missing an edit | Edits made to a single cell in the table are not saved in a recipe. Make the change from a facet instead |

## Your files

| What you see | What to do |
|---|---|
| You cannot find an export | Look in your browser's downloads folder. OpenRefine names the file after the project |
| Dates or ids change in a spreadsheet program | Check files in OpenRefine or a text editor. Opening and saving a CSV in a spreadsheet can change its values |

## Colab

| What you see | What to do |
|---|---|
| Your file has gone | Sessions end when they are idle. Run the upload cell again |
| "Name is not defined" | A cell was skipped. Choose **Runtime**, then **Run all** |

## Still stuck?

Use the [supplied files](../../shared_assets/datasets/README.md) and carry on. You can come back to the step later.
