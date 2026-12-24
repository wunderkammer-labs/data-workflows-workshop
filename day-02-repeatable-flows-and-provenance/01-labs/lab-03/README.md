# Lab 03: Trace, Correct and Resubmit

Use the provenance record to explain why a file was quarantined. Then use the partner's evidence to correct and resubmit it. Allow about 20 minutes. If you skipped Docker, use the [guided walkthrough](../../walkthrough.md).

## 1. Trace the quarantined file

Open **Data Provenance** from NiFi's global menu. Search for events with filename `partner_batch_b.csv`, within the time you ran the flow. Inspect the routing event from RouteOnContent and view its lineage. Look for the receipt by GetFile, the routing decision and the write to the quarantine folder. A content-modified event appears when the transform actually changes a file. Use what you see rather than assuming every run has an identical sequence.

Open the quarantined CSV and find MF-0074. What is missing from its rights statement? Why was the whole file held back?

## 2. Correct a copy

Read the [partner's reply](../../../shared_assets/datasets/day-02-start/partner_reply.md). It identifies the record and supplies the correct rights value.

1. Copy the quarantined file to a working folder outside NiFi's inbox, leaving the original run as evidence.
2. Use a plain-text editor to replace only the final rights field for MF-0074 with `Rights Reserved`. Keep the headers, commas and quotes intact.
3. Save the copy as `partner_batch_b_fixed.csv`, then copy it to Lab 02's `inputs/` folder.
4. Check for a **SEND** event for `partner_batch_b_fixed.csv` after you resubmitted it, with a destination in `outputs/`. Confirm the new file has 10 records and that the original is still in `quarantine/`. Compare with the [answer key](../../../shared_assets/datasets/answer-key/partner_batch_b_fixed.csv) if you get stuck.

## 3. Record and save

- Complete the [provenance narrative](deliverables/provenance_narrative_template.md). Name the input file, the evidence for the decision and the result of resubmitting it.
- To save the flow, return to the main canvas using the **NiFi Flow** breadcrumb. Right-click **Mill Ferry workshop**, choose **Stop**, then choose **Download flow definition → Without external services**. Save the JSON file with your blueprint and notes. To restore an exported definition in another workspace, upload it when adding a process group. NiFi has no general Undo command. See the [NiFi Process Group guide](https://nifi.apache.org/nifi-docs/user-guide.html#process_group).
- Save these three accepted files together for Day 3: `collection_cleaned.csv`, `partner_batch_a.csv` and `partner_batch_b_fixed.csv`. [Day 3 Lab 01](../../../day-03-quality-gates-and-reuse/01-labs/lab-01/README.md) combines and checks all 77 records. Keep the quarantined original as evidence, outside the Day 3 input set.
- From the [Lab 01 folder](../lab-01/README.md), run `docker compose stop`. This preserves the saved configuration.

If you need ready-made inputs, see the [Day 3 starting files](../../../shared_assets/datasets/README.md#starting-files).
