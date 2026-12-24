# Day 02 Without Docker

Use the provided files and the evidence from a real NiFi run. Record your predictions before opening the run evidence.

## 1. Read the blueprint

Use the [flow blueprint](01-labs/lab-02/deliverables/flow_blueprint.md) and the [exported flow definition](01-labs/lab-02/deliverables/flow_definition_example.json). Sketch GetFile, ReplaceText, RouteOnContent and the two PutFile destinations. Label the branch for a file with an unresolved rights value.

## 2. Make predictions

Use the [rulebook](../shared_assets/RULEBOOK.md) to inspect the last field of the [Day 1 clean file](../shared_assets/datasets/day-02-start/collection_cleaned.csv), [partner batch A](../shared_assets/datasets/day-02-start/partner_batch_a.csv), and [original partner batch B](../shared_assets/datasets/day-02-start/partner_batch_b.csv). Predict the destination for each, and write down the record or rule that supports your choice.

Read the [partner reply](../shared_assets/datasets/day-02-start/partner_reply.md). Decide which field you would change, then predict the route for the corrected copy. Keep your original prediction and your resubmission prediction separate.

## 3. Compare with the run evidence

![NiFi canvas after four files ran. GetFile leads to ReplaceText and RouteOnContent. The unmatched branch reached the accepted PutFile three times and the quarantine branch reached its PutFile once.](images/routed-flow.png)

Each filename below had its own PutFile **SEND** event in the validation run. The event's destination records where the current run wrote the file.

| Filename | Provenance evidence | Result |
|---|---|---|
| `collection_cleaned.csv` | SEND to `/opt/nifi/outputs/collection_cleaned.csv` | Accepted, 57 records |
| `partner_batch_a.csv` | SEND to `/opt/nifi/outputs/partner_batch_a.csv` | Accepted, 10 records. Compare the [output](../shared_assets/datasets/day-03-start/partner_batch_a.csv) with the original spelling. |
| `partner_batch_b.csv` | ROUTE to `quarantine`, then SEND to `/opt/nifi/quarantine/partner_batch_b.csv` | Quarantined because MF-0074 had an unresolved rights value. |
| `partner_batch_b_fixed.csv` | SEND to `/opt/nifi/outputs/partner_batch_b_fixed.csv` | Accepted as a separate file after the documented correction. |

The original batch B also recorded **RECEIVE** at GetFile, **CONTENT_MODIFIED** at ReplaceText, and **DROP** after PutFile's **SEND**. The DROP event ended the FlowFile's journey; the earlier SEND shows the file was written to disk. A failed write can also end in DROP, so look for the SEND event and its destination.

## 4. Record your result and hand off

Compare your predictions with the run evidence. Complete the [provenance narrative](01-labs/lab-03/deliverables/provenance_narrative_template.md) and [performance task](03-assessments/performance_task.md). In the time fields, identify the supplied validation run rather than inventing a timestamp.

For the next lab, use the three [Day 3 inputs](../day-03-quality-gates-and-reuse/01-labs/lab-01/README.md#1-gather-the-inputs). The accepted route screens for disallowed rights tokens; the Day 3 notebook checks whether the CSVs parse and can be combined.
