# Day 4 Troubleshooting

## The CSV and report fail the pair check

Keep both files from the same successful Day 3 handoff, or use both Day 4 starter files together. See the [package verification step](../01-labs/lab-01/README.md#step-5-verify-the-pair-inside-the-package).

If you opened and saved the CSV in a spreadsheet program, its contents may have changed. Take a fresh copy.

## The terminal cannot find the script

You are probably in a different folder. Use `cd` to move into the workshop folder, then run the command again. If you do not have a `scripts` folder, [download the whole workshop](../01-labs/lab-01/README.md#get-the-workshop-files).

## You cannot install Python

Use the [checks notebook](../01-labs/lab-01/README.md#if-you-cannot-install-python) in your browser.

## The downloaded ZIP is different

See [what to do](../01-labs/lab-02/README.md#check-the-published-download-sandbox) in Lab 02.

## The ZIP is missing the license or citation

Open the ZIP and compare its contents with the [final file list](../01-labs/lab-02/README.md#step-4-build-and-open-the-final-zip). Put `README.md`, `LICENSE` and `CITATION.cff` at the package root, then rebuild the ZIP. The pair check only verifies the CSV and report.

## The license scope is unclear

State which files are licensed in the README. The rights value on a record applies to the described item. For real data, get permission from the relevant rights holders before releasing files you are unsure about.

## The citation and worksheet disagree

Compare them with the README and the draft form. Keep `type: dataset` in the citation and select **Dataset** in the form. Replace placeholders, use the same version and release date, and use the correct license identifier in the citation.

## The Zenodo draft or upload fails

Check the fields marked required in the form and confirm you are in the sandbox. The default limit is 50 GB total and up to 100 files per record. Save the draft and use the [Zenodo file guide](https://help.zenodo.org/docs/deposit/manage-files/) for upload issues. If you start a new draft, check its reserved DOI and update the package before rebuilding the ZIP. If you cannot sign in, complete the offline review.

## The dashboard cannot find the data or report

Check the Lab 01 package folder for `data/collection_curated.csv` and `checks/validation_report.md`. The app reads directly from that folder and verifies the pair before it displays the table. See [Lab 03](../01-labs/lab-03/README.md).
