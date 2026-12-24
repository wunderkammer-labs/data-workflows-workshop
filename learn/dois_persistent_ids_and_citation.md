# DOIs and Citation

Web addresses change when a site is redesigned or a folder is moved. A **DOI** (Digital Object Identifier) is a permanent label for a published item. If the files move, the repository updates where the DOI points, and old citations still work.

## What a DOI does and does not do

| It does | It does not |
|---|---|
| Lead people to the dataset's record | Show that the data is correct |
| Identify one particular version | Give permission to reuse it. That is the license's job |
| Let others cite and find your work | Replace the README |

## How it works in Zenodo

1. Start a draft and reserve a DOI. It does not work as a link yet.
2. Put the DOI in the README and `CITATION.cff`, then build the ZIP. The package now carries its own identifier.
3. Upload the ZIP and publish. The DOI starts working soon after.

Practice DOIs from Zenodo Sandbox start with `10.5072`. They are for testing, so never use one in a real citation. DOIs from the real Zenodo start with `10.5281`.

[Day 4, Lab 02](../day-04-publishing-with-care/01-labs/lab-02/README.md) walks through each step.

## When do you need a new DOI?

| What changed | What to do |
|---|---|
| A typing mistake in the online description | Edit the record. The DOI stays the same |
| The data, or anything else important in the files | Publish a [new version](https://help.zenodo.org/docs/deposit/manage-versions/). It gets its own DOI |

Zenodo also gives you one DOI that covers all versions. Cite a specific version when it matters exactly which data you used.

## What a citation needs

Creator, year, title, version, publisher and DOI. For example:

> Digital Heritage Innovation Lab. (2026). *Mill Ferry Community Archive Catalogue (Practice Dataset)* (Version 1.0.0) [Data set]. Zenodo. https://doi.org/...

A [`CITATION.cff`](https://citation-file-format.github.io/) file holds these details in a form that software can read too.

Back to [Background Reading](README.md)
