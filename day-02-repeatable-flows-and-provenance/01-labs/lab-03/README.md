# Lab 03: Trace, Correct and Resubmit

Use the provenance record to explain why a file was quarantined. Then use the partner's evidence to correct and resubmit it. Allow about 20 minutes. If you skipped Docker, use the [guided walkthrough](../../walkthrough.md).

## 1. Trace the quarantined file

1. Open the menu in the upper right and choose **Data Provenance**. ([Lab 02](../lab-02/README.md#3-send-three-files-through-the-flow) has a picture of this menu.)
2. Click the magnifying glass. Type `partner_batch_b.csv` under **Filename** (A) and click **Search** (B).

   ![The Search Events window. A marks the Filename box with partner_batch_b.csv typed in, and B marks Search.](images/provenance-search.png)

3. Read the events from the bottom up. The oldest is last. Each run adds five rows, so you may see older ones below. Find RECEIVE (A), ROUTE (B) and SEND (C) in the top five.

   ![Events for partner_batch_b.csv, newest first: DROP, SEND, ROUTE, CONTENT_MODIFIED and RECEIVE. A marks RECEIVE, B marks ROUTE and C marks SEND.](images/provenance-results.png)

   | Event | What happened |
   |---|---|
   | RECEIVE | GetFile picked the file up |
   | CONTENT_MODIFIED | ReplaceText processed the file |
   | ROUTE | RouteOnContent chose the quarantine path |
   | SEND | PutFile wrote the file to the quarantine folder |
   | DROP | NiFi finished with its own copy |

4. Click the three dots at the end of the ROUTE row and choose **View Details** (A).

   ![The menu at the end of the ROUTE row. A marks View Details and B marks Show Lineage.](images/route-menu.png)

5. Scroll down to **Relationship** (A). It names the path the file took.

   ![The Provenance Event window for the ROUTE event. A marks Relationship, with the value quarantine.](images/route-details.png)

6. Click **Ok**. Open the same menu and choose **Show Lineage** (B in the menu picture) to see the journey as a diagram. The ROUTE step (A) sits between the text change and the save.

   ![The lineage diagram, from top to bottom: RECEIVE, CONTENT MODIFIED, ROUTE, SEND and DROP. A marks ROUTE, from RouteOnContent.](images/lineage.png)

If you ran the flow more than once, use the times to find the current run.

Open the quarantined CSV and find MF-0074. What is missing from its rights statement? Why was the whole file held back?

## 2. Correct a copy

Read the [partner's reply](../../../shared_assets/datasets/day-02-start/partner_reply.md). It identifies the record and supplies the correct rights value.

1. Copy the quarantined file to a working folder outside NiFi's inbox, leaving the original run as evidence.
2. Use a plain-text editor to replace only the final rights field for MF-0074 with `Rights Reserved`. Keep the headers, commas and quotes intact.
3. Save the copy as `partner_batch_b_fixed.csv`, then copy it to Lab 02's `inputs/` folder.
4. Check for a **SEND** event for `partner_batch_b_fixed.csv` after you resubmitted it, with a destination in `outputs/` (A). Confirm the new file has 10 records and that the original is still in `quarantine/`. Compare with the [answer key](../../../shared_assets/datasets/answer-key/partner_batch_b_fixed.csv) if you get stuck.

   ![The Provenance Event window for the corrected file. A marks Transit Uri, file:/opt/nifi/outputs/partner_batch_b_fixed.csv.](images/send-fixed.png)

## 3. Record and save

- Complete the [provenance narrative](deliverables/provenance_narrative_template.md). Name the input file, the evidence for the decision and the result of resubmitting it.
- To save the flow, return to the main canvas by clicking **NiFi Flow** (A) at the bottom left.

  ![The bottom left corner of the NiFi canvas. A marks the NiFi Flow link, beside the name of the open group, Mill Ferry workshop.](images/breadcrumb.png)

  Right-click **Mill Ferry workshop** and choose **Stop** (A). Right-click it again and choose **Download Flow Definition** (B), then **Without External Services** (C). Save the JSON file with your blueprint and notes. To restore an exported definition in another workspace, upload it when adding a process group. NiFi has no general Undo command. See the [NiFi Process Group guide](https://nifi.apache.org/nifi-docs/user-guide.html#process_group).

  ![The menu that opens when you right-click the Mill Ferry workshop group. A marks Stop, B marks Download Flow Definition, and C marks Without External Services.](images/download-flow.png)

- Save these three accepted files together for Day 3: `collection_cleaned.csv`, `partner_batch_a.csv` and `partner_batch_b_fixed.csv`. [Day 3 Lab 01](../../../day-03-quality-gates-and-reuse/01-labs/lab-01/README.md) combines and checks all 77 records. Keep the quarantined original as evidence, outside the Day 3 input set.
- From the [Lab 01 folder](../lab-01/README.md), run `docker compose stop`. This preserves the saved configuration.

If you need ready-made inputs, see the [Day 3 starting files](../../../shared_assets/datasets/README.md#starting-files).
