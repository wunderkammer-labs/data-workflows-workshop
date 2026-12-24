# Lab 02: Build a Flow and Route the Batches

Build a flow that receives a CSV, standardizes one unambiguous rights spelling, and sends the whole file to an output or quarantine folder. Allow about 35 minutes. Use the [blueprint](deliverables/flow_blueprint.md) while you work, or follow the [guided walkthrough](../../walkthrough.md).

## 1. Build the flow

The toolbar icons have no labels. Point to one to see its name.

![The NiFi toolbar. From left to right: Processor, Input Port, Output Port, Process Group, Remote Process Group, Funnel, Import from Registry and Label.](images/toolbar.png)

1. Drag the **Process Group** icon, the fourth one, onto the canvas. Name it `Mill Ferry workshop` and click **Add**.
2. Right-click the group and choose **Enter Group**.
3. Drag the **Processor** icon, the first one, onto the canvas. Type `GetFile` in the filter box, select it, and click **Add**.

   ![The Add Processor window. GetFile is typed in the filter box and selected in the list.](images/add-processor.png)

4. Double-click the new processor and open its **Properties** tab. Click a value to change it, using the table below, then click **Apply**.
5. Repeat steps 3 and 4 for the other four processors. You need **PutFile** twice. On the **Settings** tab, name one `PutFile (outputs)` and the other `PutFile (quarantine)`, so you can tell them apart.

Leave settings that are not in the table as they are.

| Processor | Settings |
|---|---|
| **GetFile** | Input Directory `/opt/nifi/inputs`, Keep Source File `false`, Recurse Subdirectories `false`, File Filter `[^.].*\.csv`, Minimum File Age `1 sec`, Polling Interval `1 sec` |
| **ReplaceText** | Replacement Strategy **Regex Replace**, Evaluation Mode **Entire text**, Search Value as shown below, Replacement Value `CC BY 4.0` |
| **RouteOnContent** | Match Requirement **content must contain match**. Then click the **+** above the table, enter `quarantine` as the property name, click **Ok**, and paste the second pattern below as its value |
| **PutFile (outputs)** | Directory `/opt/nifi/outputs`, Conflict Resolution Strategy **fail** |
| **PutFile (quarantine)** | Directory `/opt/nifi/quarantine`, Conflict Resolution Strategy **fail** |

Use this Search Value in **ReplaceText**:

```text
(?im)(?<=,)"?cc[- ]?by[- ]?4\.0"?(?=\r?$)
```

![The ReplaceText Properties tab. Replacement Strategy is Regex Replace, Search Value holds the pattern above, Replacement Value is CC BY 4.0, and Evaluation Mode is Entire text.](images/replacetext-properties.png)

Use this value for the **quarantine** property in **RouteOnContent**:

```text
(?m)^(?!id,)(?!.*,"?(Public Domain|CC BY 4\.0|Rights Reserved)"?\s*$).+$
```

![The RouteOnContent Properties tab. A property named quarantine has been added below the standard ones. A plus button sits above the table.](images/routeoncontent-properties.png)

You do not need to understand these patterns. The first finds spellings that clearly mean version 4.0 of the license, such as `cc-by-4.0`. The second finds any record whose rights value is not in the rulebook.

They only work for files like these: UTF-8 text, one record per line, a header beginning with `id,` and the rights value last. A bare `CC BY` still needs a decision from a person.

"Accepted" only means that no disallowed rights value was found. A file with a header and no records would be accepted, and so would one with a missing quotation mark. [Day 3](../../../day-03-quality-gates-and-reuse/01-labs/lab-01/README.md) checks that the CSV parses, has the expected columns and contains data.

## 2. Connect and start

Point to the middle of a processor until a round arrow appears. Drag the arrow onto the next processor. Tick the relationship from this table and click **Add**.

| From | Relationship | To |
|---|---|---|
| GetFile | `success` | ReplaceText |
| ReplaceText | `success` | RouteOnContent |
| RouteOnContent | `unmatched` | PutFile (outputs) |
| RouteOnContent | `quarantine` | PutFile (quarantine) |

![The Create Connection window, from RouteOnContent to PutFile (outputs). The unmatched relationship is ticked and quarantine is not.](images/create-connection.png)

Next, tell NiFi where the journey ends. Double-click the processor, open its **Relationships** tab, tick **terminate** for these, and click **Apply**:

- ReplaceText: `failure`
- Both PutFile processors: `success` and `failure`

![The ReplaceText Relationships tab. Terminate is ticked for failure and not for success.](images/relationships.png)

This keeps the practice flow short. It also means a file that cannot be written is dropped, and does not go to quarantine. Always check that each output file exists.

Your flow should look like this:

![The finished flow, stopped. GetFile leads down to ReplaceText, then RouteOnContent. From there, unmatched leads to PutFile (outputs) and quarantine leads to PutFile (quarantine). A round arrow for making connections shows in the middle of RouteOnContent.](images/connected-flow.png)

Right-click each processor and choose **Start**. Start both PutFile processors first and GetFile last, so each file has somewhere to go.

## 3. Send three files through the flow

Before copying a file, record your run start time using the time shown in NiFi. If this is a rerun, [archive the old outputs first](#rerun-without-mixing-outputs).

In Finder or File Explorer, **copy**, rather than move, these three files into this lab's `inputs/` folder.

1. Your `collection_cleaned.csv` from Day 1, or the [supplied 57-record copy](../../../shared_assets/datasets/day-02-start/collection_cleaned.csv)
2. [partner_batch_a.csv](../../../shared_assets/datasets/day-02-start/partner_batch_a.csv), the first 10-record partner batch
3. [partner_batch_b.csv](../../../shared_assets/datasets/day-02-start/partner_batch_b.csv), the second 10-record partner batch

GetFile removes the inbox copy after ingesting it. The originals stay in their source folders. You should see the cleaned collection and batch A in `outputs/`. Batch B goes to `quarantine/` because MF-0074 has an unresolved rights value. Compare batch A's rights column before and after processing to see which spelling was normalized.

Now check NiFi's own record of what happened:

1. Open the menu in the upper right and choose **Data Provenance**.
2. Click the magnifying glass, type `partner_batch_a.csv` under **Filename**, and click **Search**. The **Filter** box does not search filenames.
3. Find the **SEND** row from the current run. Click the three dots at its end and choose **View Details**. **Transit Uri** shows where the file was written.
4. Repeat for the other two filenames.

A file in the folder could be left over from an earlier run. The SEND event shows that this run wrote it. You will trace batch B more closely in [Lab 03](../lab-03/README.md).

## Rerun without mixing outputs

1. Stop GetFile first. Let the downstream queues drain, then stop the group. If files are still queued, finish or document that run before archiving its outputs.
2. Create a labeled folder outside the watched `inputs/` directory, such as `run-01/`. Move the CSVs from Lab 02's `outputs/` and `quarantine/` into separate subfolders in the archive. Save your provenance notes with them. Leave the inbox, output and quarantine directories in place.
3. Check the inbox for leftover copies and move them out of the watched directory before restarting. Leave your source copies untouched. Restart the group, record a new start time, and copy the input files again.
4. Confirm a new **SEND** event for each expected filename and destination. If PutFile reports a filename conflict, retrieve the original from its source folder, archive the conflicting output, and rerun the file. The failed FlowFile ends on the auto-terminated failure path, so restarting the processor alone will not replay it. [PutFile conflict behavior](https://nifi.apache.org/components/org.apache.nifi.processors.standard.PutFile/)

Next: [Lab 03](../lab-03/README.md).
