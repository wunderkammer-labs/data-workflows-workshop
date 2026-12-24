# Lab 02: Build a Flow and Route the Batches

Build a flow that receives a CSV, standardizes one unambiguous rights spelling, and sends the whole file to an output or quarantine folder. Allow about 35 minutes. Use the [blueprint](deliverables/flow_blueprint.md) while you work, or follow the [guided walkthrough](../../walkthrough.md).

## 1. Build the flow

Drag a **Process Group** onto the main canvas and name it `Mill Ferry workshop`. Right-click the group and choose **Enter group**. Inside it, drag a processor from the toolbar and search for each type below. Double-click each processor to configure it. Leave unrelated settings at their defaults.

| Processor | Settings |
|---|---|
| **GetFile** | Input Directory `/opt/nifi/inputs`, Keep Source File `false`, Recurse Subdirectories `false`, File Filter `[^.].*\.csv`, Minimum File Age `1 sec`, Polling Interval `1 sec` |
| **ReplaceText** | Replacement Strategy **Regex Replace**, Evaluation Mode **Entire text**, Search Value as shown below, Replacement Value `CC BY 4.0` |
| **RouteOnContent** | Match Requirement **content must contain match**. Add a dynamic property named `quarantine` and paste the second pattern below as its value |
| **PutFile** for accepted files | Directory `/opt/nifi/outputs`, Conflict Resolution Strategy **fail** |
| **PutFile** for flagged files | Directory `/opt/nifi/quarantine`, Conflict Resolution Strategy **fail** |

Use this Search Value in **ReplaceText**:

```text
(?im)(?<=,)"?cc[- ]?by[- ]?4\.0"?(?=\r?$)
```

Use this value for the **quarantine** property in **RouteOnContent**:

```text
(?m)^(?!id,)(?!.*,"?(Public Domain|CC BY 4\.0|Rights Reserved)"?\s*$).+$
```

These patterns are for the workshop files. They assume UTF-8, one record per line, a header beginning with `id,` and the rights value in the last field. Keep the default 1 MB buffers for these small files. ReplaceText standardizes explicit spellings of the 4.0 license in the final field. A bare `CC BY` still needs a decision. “Accepted” means this pattern found no disallowed rights token. For example, a header-only file has no data row to match, and a rights field with an unmatched opening quote can still match the accepted ending. Both can reach the output folder. [Day 3](../../../day-03-quality-gates-and-reuse/01-labs/lab-01/README.md) checks that the CSV parses, has the expected columns and contains data.

## 2. Connect and start

Hover over a processor, drag its connection handle to the next processor and select the relationship.

| From | Relationship | To |
|---|---|---|
| GetFile | `success` | ReplaceText |
| ReplaceText | `success` | RouteOnContent |
| RouteOnContent | `unmatched` | PutFile for accepted files |
| RouteOnContent | `quarantine` | PutFile for flagged files |

On the **Relationships** tab, auto-terminate ReplaceText's `failure` and both PutFile processors' `success` and `failure`. This keeps the teaching flow short. Watch for processor warnings and confirm each output exists. A write failure in this exercise does not automatically go to quarantine.

Start the destination processors first and GetFile last, so each file has somewhere to go.

## 3. Send three files through the flow

Before copying a file, record your run start time using the time shown in NiFi. If this is a rerun, [archive the old outputs first](#rerun-without-mixing-outputs).

In Finder or File Explorer, **copy**, rather than move, these three files into this lab's `inputs/` folder.

1. Your `collection_cleaned.csv` from Day 1, or the [supplied 57-record copy](../../../shared_assets/datasets/day-02-start/collection_cleaned.csv)
2. [partner_batch_a.csv](../../../shared_assets/datasets/day-02-start/partner_batch_a.csv), the first 10-record partner batch
3. [partner_batch_b.csv](../../../shared_assets/datasets/day-02-start/partner_batch_b.csv), the second 10-record partner batch

GetFile removes the inbox copy after ingesting it. The originals stay in their source folders. You should see the cleaned collection and batch A in `outputs/`. Batch B goes to `quarantine/` because MF-0074 has an unresolved rights value. Compare batch A's rights column before and after processing to see which spelling was normalized.

For each filename, open **Data Provenance** from the global menu and filter by filename and the current run's time. Confirm a **SEND** event from PutFile with the expected destination. A file already on disk or a RECEIVE event alone does not show that the current run wrote it. Finish the trace and resubmission in [Lab 03](../lab-03/README.md).

## Rerun without mixing outputs

1. Stop GetFile first. Let the downstream queues drain, then stop the group. If files are still queued, finish or document that run before archiving its outputs.
2. Create a labeled folder outside the watched `inputs/` directory, such as `run-01/`. Move the CSVs from Lab 02's `outputs/` and `quarantine/` into separate subfolders in the archive. Save your provenance notes with them. Leave the inbox, output and quarantine directories in place.
3. Check the inbox for leftover copies and move them out of the watched directory before restarting. Leave your source copies untouched. Restart the group, record a new start time, and copy the input files again.
4. Confirm a new **SEND** event for each expected filename and destination. If PutFile reports a filename conflict, retrieve the original from its source folder, archive the conflicting output, and rerun the file. The failed FlowFile ends on the auto-terminated failure path, so restarting the processor alone will not replay it. [PutFile conflict behavior](https://nifi.apache.org/components/org.apache.nifi.processors.standard.PutFile/)

Next: [Lab 03](../lab-03/README.md).
