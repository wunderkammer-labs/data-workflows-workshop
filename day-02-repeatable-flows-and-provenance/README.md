# Day 02: Build a Repeatable Workflow

Mill Ferry has a cleaned collection and two new batches from a partner. Build a NiFi workflow that accepts files with agreed rights values, holds back a questionable batch, and leaves a record of what happened.

## Choose a route

| Route | What you will do |
|---|---|
| **Run NiFi** | [Start the local workspace](01-labs/lab-01/README.md), [build and run the flow](01-labs/lab-02/README.md), then [trace and correct the quarantined file](01-labs/lab-03/README.md). |
| **Without Docker** | Work through the [guided walkthrough](walkthrough.md) using the same files, exported flow and run record. |

Allow about 70 minutes for the primer and labs, plus Docker installation or the first image download if needed. The [primer](00-primer/concepts.md), [glossary](00-primer/glossary_day.md), [quick reference](02-job-aids/quick_reference.md) and [troubleshooting guide](02-job-aids/troubleshooting.md) are available for both routes.

## Get the workshop files

**[Download the whole workshop (ZIP)](https://github.com/wunderkammer-labs/data-workflows-workshop/archive/refs/heads/main.zip)** and unzip it, unless you already have it. NiFi needs its folders and setup file, and those cannot be downloaded one at a time from this page. The walkthrough works without the download.

## Bring these files

- Your Day 1 `collection_cleaned.csv`, or the [supplied clean file](../shared_assets/datasets/day-02-start/collection_cleaned.csv)
- [Partner batch A](../shared_assets/datasets/day-02-start/partner_batch_a.csv) and [partner batch B](../shared_assets/datasets/day-02-start/partner_batch_b.csv)
- The [Collection Rulebook](../shared_assets/RULEBOOK.md)

## What to keep

- Three accepted files for Day 3: `collection_cleaned.csv`, `partner_batch_a.csv` and `partner_batch_b_fixed.csv`
- The original quarantined batch, kept separately
- A flow blueprint, flow definition and a short provenance narrative

The [deliverables guide](05-deliverables/README.md) explains where to save your work. Try the [knowledge check](03-assessments/knowledge_check.md) and [performance task](03-assessments/performance_task.md) when finished.
