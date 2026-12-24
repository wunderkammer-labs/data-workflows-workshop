# Day 03 Troubleshooting

| Symptom | What to check |
|---|---|
| Missing file | Check the exact filename in `day03_work`. In Colab, run the upload cell and select every file it asks for. |
| Duplicate ID in Lab 01 | Check the named file and line. You may have copied one batch twice or skipped a correction. |
| Pandera will not import | Run the installation cell, restart the kernel if needed, then run from the top. For local setup, use Python 3.11 or newer. |
| Rules have not been saved | Replace the three placeholders and rerun the definition cell in Lab 02. Copy the new `validation_schema.py` to the report runtime if needed. |
| A change is absent from the report | Make sure the rule change was saved and the new file was uploaded. Set `upload_again = True` when replacing files in Colab. |
| Practice has more than seven failures | Check that you count cells once. Compare each reported row and column with the answer key. |
| Day 4 handoff is missing | Read the collection report. Fix the issues at source or correct your saved rules, then rerun the report. |
