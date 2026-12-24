# Lab 02: Write and Save Quality Rules

Allow about 25 minutes. Bring `collection_combined.csv` from [Lab 01](../lab-01/README.md) and the [Collection Rulebook](../../../shared_assets/RULEBOOK.md).

## 1. Open the notebook

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wunderkammer-labs/data-workflows-workshop/blob/main/day-03-quality-gates-and-reuse/01-labs/lab-02/notebooks/lab02_pandera.ipynb)

Open it in Colab with the button above, or download [lab02_pandera.ipynb](notebooks/lab02_pandera.ipynb) for Jupyter. Each Colab notebook starts with an empty workspace, so have your files from Lab 01 on your computer. Run the install and workspace cells. In Colab, choose your combined CSV if prompted. In Jupyter, keep it in the `day03_work` folder in your home directory. See [Toolbox Setup](../../../TOOLBOX_SETUP.md#pandera).

## 2. Write three checks

In the rule definition cell, find the three lines with `None`: `id_format` (A), `known_place` (B) and `allowed_rights` (C). Replace each placeholder with a Pandera check. Leave the checks for blanks, repeated IDs and years in place.

![Part of the rule definition cell. A marks id_format = None, B marks known_place = None, and C marks allowed_rights = None.](images/three-checks.png)

The pictures show Jupyter. Colab looks a little different, but the results should match.

| Rule | Hint | What your check should catch |
|---|---|---|
| `id_format` | `Check.str_matches(...)` | `0061` is missing the `MF-` prefix. The complete ID has four digits. |
| `known_place` | `Check.isin(PLACES)` | `NYC` is absent from the agreed place list. |
| `allowed_rights` | `Check.isin(RIGHTS)` | `Rights Unknown` and bare `Cc-by` need evidence. |

Use the rulebook to decide what passes. IDs and dates enter the notebook as text. The supplied date checks first check the spelling of the year and then compare its numeric value with the allowed range. Keep the column types as provided.

## 3. Run and verify

Run the definition cell to save your exact edits as `day03_work/validation_schema.py` (A). It archives any earlier rules and handoff before trying your edits. If the edit fails, correct it and rerun the cell before opening Lab 03.

![The end of the rule definition cell and its result. A marks the name of the saved file, validation_schema.py.](images/rules-saved.png)

Run the next cell to load the saved rules and check the combined file. If your rules pass, you see the first five records (A) and no error.

![The result when the rules pass. A marks a table of the first five records.](images/rules-pass.png)

If the cell fails, read the messages and correct your rules or revisit the source data. A value's appearance in the CSV alone is insufficient reason to add it to the rulebook.

Compare with the [completed rules](../../../shared_assets/datasets/answer-key/validation_schema.py) after trying all three. To use that file, save it as `validation_schema.py` in your work folder and run the verification cell. For the next notebook, keep the saved rules and combined CSV together. If switching Colab runtimes, download both files first.

Next: [Lab 03](../lab-03/README.md).
