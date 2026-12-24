# Lab 03: Optional Streamlit Handoff Interface

The goal of this lab is to give colleagues a simple way to browse the curated data and see quality status without touching notebooks. This is optional. If you skip it, you still complete Day 04 successfully.

This takes about 20 minutes.

**Inputs:**
- `../lab-01/outputs/dataset-package/data/collection_curated.csv`
- `../lab-01/outputs/dataset-package/checks/validation_report.md`

**Outputs:** A running local Streamlit app

## Before You Start

Streamlit is a Python tool that creates simple web apps from scripts. You do not need to know web development. You run a command, and a browser-based dashboard appears.

This lab is optional because not everyone needs an app. If you are handing off to colleagues who are comfortable with files and folders, the package from Lab 01 and Lab 02 is enough. The app is useful when you want a friendlier preview.

---

## Step 1: Verify the Lab 01 package

Finish the pair check in [Lab 01](../lab-01/README.md#step-5-verify-the-pair-inside-the-package). The app reads both files directly from the package and checks that they match.

---

## Step 2: Install Streamlit

Open a terminal in the `lab-03/` folder and run:

```
pip install streamlit
```

You should see installation output ending without errors.

If installation fails, check your Python environment. Make sure you are using Python 3.11 or newer. Try running in a virtual environment if your system Python has restrictions.

---

## Step 3: Launch the App

From the `lab-03/` folder, run:

```
streamlit run app.py
```

Your browser should open automatically to a local URL like `http://localhost:8501`.

You should see a dashboard with your data displayed in a table. The quality status section shows the packaged report.

If the browser does not open, copy the URL from the terminal and paste it into your browser manually.

---

## Step 4: Explore the App

Try the filters. Select different values in the rights or place dropdowns and watch the table update.

Look at the row counts. They should match what you expect from your data.

Find the "Data Quality Status" section and confirm it displays the passing report.

---

## Step 5: Stop the App

When you are finished exploring, go back to your terminal and press **Ctrl+C** (hold the Control key and press C).

> **Note:** In a terminal, Ctrl+C means "stop the running program" — it is NOT copy/paste like in other applications.

The server stops and your terminal prompt returns (the blinking cursor waiting for your next command).

---

## Checkpoint

Before moving on, confirm:

- [ ] Streamlit installed without errors
- [ ] The app launched and displayed your data
- [ ] You could filter by rights or place
- [ ] The matching validation report appeared in the app

If all items are checked, you have completed the optional Lab 03.

---

## If Something Went Wrong

**Module not found:** Run `pip install streamlit` again. Make sure you are in the same Python environment where you want to run the app.

**The app could not verify the data and report:** Return to [Lab 01](../lab-01/README.md#step-5-verify-the-pair-inside-the-package). Check that the CSV is in the package's `data/` folder and the matching report is in `checks/`.

**Browser did not open:** Copy the local URL from the terminal output and paste it into your browser.

**App crashes with an error:** Read the error message in the terminal. Common issues are missing dependencies (install them with pip) or file path errors (check that the data file exists where the app expects it).
