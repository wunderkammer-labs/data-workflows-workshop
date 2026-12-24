# Lab 02: License, Cite, and Deposit the Dataset

Finish the Mill Ferry practice package and rehearse a manual deposit in Zenodo Sandbox. If you cannot use an account, build and review the same package locally. Allow about 30 minutes once your files and any sandbox account are ready.

**Input:** the verified `../lab-01/outputs/dataset-package/` folder, inside the [workshop folder you downloaded for Lab 01](../lab-01/README.md#get-the-workshop-files)

**Outputs:** one final ZIP, a completed [deposit worksheet](deliverables/deposit_worksheet.md), and a [publishing checklist](deliverables/publishing_checklist.md)

## Step 1: State what the license covers

Open the CSV and find record `MF-0023`, *Strike Meeting at the Mill*. Its `Rights Reserved` value describes the fictional photograph. If it were a real item, the catalogue license would give you no permission to reproduce that photograph. Check the item's own rights and obtain permission where required.

For the fictional exercise, document CC BY 4.0 as the practice license for the catalogue CSV and its accompanying original documentation. Copy the supplied `deliverables/LICENSE` into the package root. Add this scope statement to the package README:

> The practice package applies CC BY 4.0 to the fictional catalogue CSV and its accompanying original documentation. The rights column describes the fictional items. The ZIP contains catalogue descriptions, with no photographs or other item files. See LICENSE for the license terms.

For real data, verify who has authority to license each file and state precisely what is covered. Review personal information, cultural sensitivities and partner permissions before releasing any files.

## Step 2: Finish the dataset citation and worksheet

Copy `deliverables/CITATION.cff` into the package root or create it using the example below. Use the same dataset title and version as in your README. For this practice dataset, credit the Digital Heritage Innovation Lab where it appears as the dataset creator. Use your planned release date in the date field and replace any template placeholders.

```yaml
cff-version: 1.2.0
message: If you use this practice dataset, please cite it as below.
type: dataset
title: Mill Ferry Community Archive Catalogue (Practice Dataset)
version: "1.0.0"
date-released: "YYYY-MM-DD"
license: CC-BY-4.0
authors:
  - name: Digital Heritage Innovation Lab
```

Put the release date and citation credit in the README, too. Read the [Citation File Format schema guide](https://github.com/citation-file-format/citation-file-format/blob/1.2.0/schema-guide.md) if you need to check field names or date format.

Complete a copy of the [deposit worksheet](deliverables/deposit_worksheet.md) outside the package. Use it to prepare the manual form and compare the title, creators, description, version, release date and license with the package. Describe the data as fictional workshop material. The form only needs entries relevant to this dataset. A `.zenodo.json` file is an optional feature for [archiving releases from a connected repository](https://help.zenodo.org/docs/vcs/describe-software/zenodo-json/).

## Step 3: Prepare your publishing route

### Zenodo Sandbox

1. Sign in at [Zenodo Sandbox](https://sandbox.zenodo.org/). Confirm the address is `sandbox.zenodo.org`. Use only the fictional workshop material.
2. Choose **+** in the header, then **New upload**. You can ignore **Select a community**. Enter the values from your worksheet:
   - **Resource type:** choose **Dataset**.
   - **Authors/Creators:** click **Add author** and enter the organization.
   - **Licenses:** Creative Commons Attribution 4.0 International is already there. Check that it matches your package.
   - **Version** and **Keywords and subjects:** these are further down, under **Recommended information**.
3. Go to **Digital Object Identifier**, under **Basic information**. If **Yes, I already have one** is selected, change it to **No, I need one**. Then choose **Get a DOI now!**. Click **Save draft** and keep the draft open. A reserved DOI belongs to that draft. Check that it starts with `10.5072`, which marks a Sandbox DOI. Real Zenodo DOIs start with `10.5281`.
4. Add the reserved DOI to the README on a line labelled **Sandbox DOI (practice)** and add a `doi:` field with the same bare value in `CITATION.cff`. Record it in the worksheet. Build the ZIP after these edits.

![The Digital Object Identifier question on the Zenodo form. Yes, I already have one is selected. No, I need one is the second choice.](images/doi-question.png)

The screenshots in this lab were taken on a phone. On a computer, the same fields may be arranged differently.

### Account-free option

Review the completed worksheet against the package as if you were entering it in the form. Record **Offline** in the checklist. Leave out the README DOI line and the `doi:` field in `CITATION.cff`.

## Step 4: Build and open the final ZIP

Your package should contain these seven files:

```text
dataset-package/
    README.md
    LICENSE
    CITATION.cff
    data/collection_curated.csv
    docs/data_dictionary.csv
    docs/origins_and_changes.md
    checks/validation_report.md
```

From inside `dataset-package/`, run:

```sh
python3 -m zipfile -c ../mill-ferry-collection.zip README.md LICENSE CITATION.cff data docs checks
python3 -m zipfile -l ../mill-ferry-collection.zip
```

On Windows, use `python` if that is how you start Python. You can also use your file manager. Open `dataset-package/`, select the three files and three folders inside it, and compress them. Name the ZIP `mill-ferry-collection.zip`. Do not compress the `dataset-package` folder itself, or everything ends up one folder too deep.

Open the ZIP and compare it with the list above. Extract it to a fresh folder and rerun the [Lab 01 pair check](../lab-01/README.md#step-5-verify-the-pair-inside-the-package) with `--package` pointing to that extracted folder. Without Python, run Check 2 in the [checks notebook](../lab-01/README.md#if-you-cannot-install-python) instead. Open the README, license and citation from the extracted files and check them against your worksheet. Rebuild and inspect the ZIP whenever a package file changes.

## Step 5: Review and finish

Follow the [publishing checklist](deliverables/publishing_checklist.md) using the extracted files. Keep the completed worksheet and checklist with your submission, outside the ZIP.

- **Zenodo Sandbox:** Upload the reviewed ZIP to your draft with **Upload files**. Under **Visibility**, keep the files **Public**. Click **Save draft**, then **Preview**, and check the file list, license, DOI and metadata. Confirm again that you are on `sandbox.zenodo.org`, then click **Publish**. If **Publish** is grayed out, look for a missing file or a required field, marked with a red asterisk. Once you upload the ZIP, do not rebuild it. If a package file has to change before you publish, rebuild the ZIP, review it again and replace the upload. After publishing, do the download check below.
- **Account-free:** Keep the reviewed ZIP, worksheet and checklist locally. You have completed the lab when they pass the same package checks.

![The Draft panel on the Zenodo form, with Save draft, Preview, Publish and Share buttons. Publish is grayed out. Below it, Visibility is set to Public.](images/draft-buttons.png)

### Check the published download (Sandbox)

This check confirms that people will get the exact ZIP you reviewed. An older copy can have the right DOI and data and still be missing your last changes.

1. Open the published record and download the ZIP. Keep the ZIP itself. Some browsers unzip downloads for you, so turn that off or use another browser if you only get a folder.
2. In a terminal, go to the workshop folder. Run this command with the path to your download at the end:

```sh
python3 scripts/compare_zips.py day-04-publishing-with-care/01-labs/lab-01/outputs/mill-ferry-collection.zip PATH-TO-DOWNLOADED-ZIP
```

   Without Python, run Check 2 and then Check 3 in the [checks notebook](../lab-01/README.md#if-you-cannot-install-python).

3. You should see `Same: the download is exactly the ZIP you reviewed.`
4. Check that the DOI in the README and citation matches the record. Save the record URL and the comparison result with your checklist.

**If it says Different**, read the list of differences.

- **You chose the wrong local file or an old download:** run the check again with the right files.
- **You uploaded the wrong ZIP:** on the record, open **Edit files** and choose **Edit published files**. Replace the ZIP, publish again, and repeat this check. Zenodo allows this [within 30 days, and the DOI stays the same](https://help.zenodo.org/docs/deposit/manage-files/). The upload form warns that files cannot be changed after publishing, so treat this as a rescue and check carefully first. Bigger changes to a real dataset belong in a [new version](https://help.zenodo.org/docs/deposit/manage-versions/), which gets its own DOI.

## Optional: Publish a real deposit

Real publishing is outside the practice exercise. Proceed only when you have an authorized release, have confirmed the rights and privacy review, and have checked which files and metadata will be public. Anyone may be able to see public metadata even when files are restricted.

Use a separate draft at [production Zenodo](https://zenodo.org/) and reserve a production DOI for the real deposit. Remove the sandbox identifiers from your publication copy. Add the production DOI, rebuild the ZIP and repeat the preflight review before publishing. Zenodo currently lets owners delete a record within 30 days and leaves a citation tombstone. Later deletion is limited to justified cases. See [Zenodo's record management guidance](https://help.zenodo.org/docs/deposit/manage-records/) and [file visibility guidance](https://help.zenodo.org/docs/deposit/manage-files/).

## Checkpoint

You are done when the ZIP has all seven files, the extracted CSV and report pass the pair check, and the README, citation and worksheet agree. Your checklist should explain the difference between the package license and the rights on `MF-0023` and record either your sandbox URL and a **Same** result, or your offline review.

Continue to the [optional Streamlit handoff](../lab-03/README.md) or finish with the [performance task](../../03-assessments/performance_task.md).
