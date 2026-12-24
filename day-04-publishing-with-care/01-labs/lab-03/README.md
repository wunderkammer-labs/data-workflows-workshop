# Lab 03: Optional Streamlit Handoff

Show the finished collection and its quality report in a simple web page, for colleagues who would rather not open files and folders. The page runs only on your computer. Allow about 20 minutes.

This lab is optional. Day 4 is complete without it.

**Input:** the package you built in [Lab 01](../lab-01/README.md), with the CSV and report in place

**Output:** a page in your browser with a filterable table and the quality report

## Before you start

- Finish the [pair check in Lab 01](../lab-01/README.md#step-5-verify-the-pair-inside-the-package). The app reads both files from your package and checks them again.
- You need Python 3.11 or newer. This lab does not run in Colab.
- Open a terminal in the workshop folder and turn on your virtual environment. If you have not made one, follow steps 1 to 4 under [Python and Colab](../../../TOOLBOX_SETUP.md#python-and-colab).

## Step 1: Install Streamlit

Streamlit is a Python tool that turns a short script into a web page. The script is already written for you.

```sh
python -m pip install streamlit
```

## Step 2: Start the app

```sh
python -m streamlit run day-04-publishing-with-care/01-labs/lab-03/app.py
```

The first time, Streamlit may ask for your email address. You can leave it blank and press **Enter**.

The page should open in your browser. If it does not, copy the address from the terminal, usually `http://localhost:8501`, into your browser.

## Step 3: Explore the collection

1. Find **Rows after filter** (A). It should say 77.

   ![The Day 4 Handoff Dashboard page, with a data preview, two filters and a table. A marks Rows after filter: 77.](images/app-page.png)

2. Click the box under **Rights** (A) and choose `Rights Reserved` (B).

   ![The Rights filter with its list open. A marks the box, and B marks Rights Reserved in the list.](images/rights-filter.png)

   With the filter on (A), the count should drop to 20 (B).

   ![The page with a filter on. A marks Rights Reserved chosen under Rights, and B marks Rows after filter: 20, above a table of matching records.](images/filtered-table.png)

3. Add a place under **Place** and watch the table change.
4. Scroll to **Data Quality Status**. It shows the report from your package, with **Result: Passed** (A).

   ![The Data Quality Status section, showing the quality report for 77 records. A marks Result: Passed.](images/quality-status.png)

## Step 4: Stop the app

Go back to the terminal and press **Ctrl+C**, on a Mac too. In a terminal, this stops the running program. It does not copy text.

## Checkpoint

You are done when:

- [ ] The page showed all 77 records
- [ ] Filtering by rights or place changed the table
- [ ] The passing report appeared on the page

Finish with the [performance task](../../03-assessments/performance_task.md).

## If something went wrong

| Problem | What to try |
|---|---|
| `No module named streamlit` | Turn on your virtual environment, then run Step 1 again |
| `File does not exist` | Make sure you are in the workshop folder, then run Step 2 again |
| The page says the package data and report could not be verified | Go back to the [pair check in Lab 01](../lab-01/README.md#step-5-verify-the-pair-inside-the-package). The CSV belongs in `data/` and its report in `checks/` |
