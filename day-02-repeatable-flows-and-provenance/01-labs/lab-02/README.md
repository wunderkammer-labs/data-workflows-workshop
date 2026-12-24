# Lab 02: Build a Flow and Route the Batches

Build a flow that receives a CSV, standardizes one unambiguous rights spelling, and sends the whole file to an output or quarantine folder. Allow about 35 minutes. Use the [blueprint](deliverables/flow_blueprint.md) while you work, or follow the [guided walkthrough](../../walkthrough.md).

## 1. Build the flow

The toolbar icons have no labels. Point to one to see its name. You need two of them: **Processor** (A) and **Process Group** (B).

![The NiFi toolbar. A marks Processor, the first icon, and B marks Process Group, the fourth icon.](images/toolbar.png)

In every screenshot, a red box and letter mark the item to look for. The steps use the same letters. The letters start again at A in each picture.

1. Drag the **Process Group** icon, the fourth one, onto the canvas. Name it `Mill Ferry workshop` (A) and click **Add** (B).

   ![The Create Process Group window. A marks the Name box with Mill Ferry workshop typed in, and B marks Add.](images/new-group.png)

2. Right-click the group and choose **Enter Group** (A).

   ![The menu that opens when you right-click the Mill Ferry workshop group. A marks Enter Group, near the top.](images/enter-group.png)

3. Drag the **Processor** icon, the first one, onto the canvas. Type `GetFile` in the filter box (A), select it (B), and click **Add** (C).

   ![The Add Processor window. A marks the filter box with GetFile typed in, B marks GetFile selected in the list, and C marks Add.](images/add-processor.png)

4. Double-click the new processor and open its **Properties** tab (A). Click a value (B) to change it, using the table below, then click **Apply** (C).

   ![The Edit Processor window for GetFile. A marks the Properties tab, B marks the Input Directory value, /opt/nifi/inputs, and C marks Apply.](images/getfile-properties.png)

5. Repeat steps 3 and 4 for the other four processors. You need **PutFile** twice. On the **Settings** tab (A), name one `PutFile (outputs)` (B) and the other `PutFile (quarantine)`, so you can tell them apart. Click **Apply** (C).

   ![The Edit Processor window for a PutFile processor. A marks the Settings tab, B marks the Name box with PutFile (outputs) typed in, and C marks Apply.](images/processor-name.png)

NiFi shows a yellow triangle or the word **Invalid** on each processor for now. That is expected. It clears once you finish section 2.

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

Check that your settings match this picture: Replacement Strategy (A), Search Value (B), Replacement Value (C) and Evaluation Mode (D). Then click **Apply** (E).

![The ReplaceText Properties tab. A marks Replacement Strategy, set to Regex Replace. B marks Search Value, holding the pattern above. C marks Replacement Value, CC BY 4.0. D marks Evaluation Mode, set to Entire text. E marks Apply.](images/replacetext-properties.png)

For **RouteOnContent**, click the **+** above the table of settings (B in the second picture below). In the window that opens, type `quarantine` (A) and click **Ok** (B).

![The Add Property window. A marks the Property Name box with quarantine typed in, and B marks Ok.](images/new-property.png)

Paste this pattern as the value of the new property:

```text
(?m)^(?!id,)(?!.*,"?(Public Domain|CC BY 4\.0|Rights Reserved)"?\s*$).+$
```

Check that Match Requirement is set to **content must contain match** (A) and that `quarantine` holds the pattern (C). Then click **Apply** (D).

![The RouteOnContent Properties tab. A marks Match Requirement, set to content must contain match. B marks the plus button above the table. C marks the added quarantine property, holding the pattern above. D marks Apply.](images/routeoncontent-properties.png)

Each **PutFile** needs its own directory (A) and **fail** (B) as the conflict strategy. Click **Apply** (C) when both are set.

![The Properties tab for PutFile (outputs). A marks Directory, set to /opt/nifi/outputs. B marks Conflict Resolution Strategy, set to fail. C marks Apply.](images/putfile-properties.png)

You do not need to understand these patterns. The first finds spellings that clearly mean version 4.0 of the license, such as `cc-by-4.0`. The second finds any record whose rights value is not in the rulebook.

They only work for files like these: UTF-8 text, one record per line, a header beginning with `id,` and the rights value last. A bare `CC BY` still needs a decision from a person.

"Accepted" only means that no disallowed rights value was found. A file with a header and no records would be accepted, and so would one with a missing quotation mark. [Day 3](../../../day-03-quality-gates-and-reuse/01-labs/lab-01/README.md) checks that the CSV parses, has the expected columns and contains data.

## 2. Connect and start

Point to the middle of a processor until a round arrow (A) appears. Drag the arrow onto the next processor.

![The GetFile processor above the ReplaceText processor. A marks the round arrow in the middle of GetFile.](images/connect-arrow.png)

A window opens. Tick the relationship (A) from the table below and click **Add** (B). The picture shows the third connection.

| From | Relationship | To |
|---|---|---|
| GetFile | `success` | ReplaceText |
| ReplaceText | `success` | RouteOnContent |
| RouteOnContent | `unmatched` | PutFile (outputs) |
| RouteOnContent | `quarantine` | PutFile (quarantine) |

![The Create Connection window, from RouteOnContent to PutFile (outputs). A marks unmatched, which is ticked, and B marks Add. The quarantine relationship is not ticked.](images/create-connection.png)

Next, tell NiFi where the journey ends. Double-click the processor, open its **Relationships** tab (A), tick **terminate** for these (B), and click **Apply** (C):

- ReplaceText: `failure`
- Both PutFile processors: `success` and `failure`

![The ReplaceText Relationships tab. A marks the tab, B marks the options under failure, with terminate ticked, and C marks Apply. Terminate is not ticked for success.](images/relationships.png)

This keeps the practice flow short. It also means a file that cannot be written is dropped, and does not go to quarantine. Always check that each output file exists.

Your flow should look like this. GetFile (A) leads to ReplaceText (B), then RouteOnContent (C). From there, files go to PutFile (outputs) (D) or PutFile (quarantine) (E).

![The finished flow, stopped. A marks GetFile, which leads down to B, ReplaceText, then C, RouteOnContent. From there, unmatched leads to D, PutFile (outputs), and quarantine leads to E, PutFile (quarantine).](images/connected-flow.png)

Right-click each processor and choose **Start** (A). Start both PutFile processors first and GetFile last, so each file has somewhere to go.

![The menu that opens when you right-click a PutFile processor. A marks Start.](images/start-processor.png)

## 3. Send three files through the flow

Before copying a file, record your run start time using the time shown in NiFi. If this is a rerun, [archive the old outputs first](#rerun-without-mixing-outputs).

In Finder or File Explorer, **copy**, rather than move, these three files into this lab's `inputs/` folder.

1. Your `collection_cleaned.csv` from Day 1, or the [supplied 57-record copy](../../../shared_assets/datasets/day-02-start/collection_cleaned.csv)
2. [partner_batch_a.csv](../../../shared_assets/datasets/day-02-start/partner_batch_a.csv), the first 10-record partner batch
3. [partner_batch_b.csv](../../../shared_assets/datasets/day-02-start/partner_batch_b.csv), the second 10-record partner batch

GetFile removes the inbox copy after ingesting it. The originals stay in their source folders. You should see the cleaned collection and batch A in `outputs/`. Batch B goes to `quarantine/` because MF-0074 has an unresolved rights value. Compare batch A's rights column before and after processing to see which spelling was normalized.

On the canvas, the **In** count should show two files on the outputs side (A) and one on the quarantine side (B). These counts cover the last five minutes, then drop back to zero.

![The running flow after three files. A marks the In count of 2 on PutFile (outputs), and B marks the In count of 1 on PutFile (quarantine).](images/flow-after-run.png)

Now check NiFi's own record of what happened:

1. Open the menu (A) in the upper right and choose **Data Provenance** (B).

   ![The NiFi global menu. A marks the three lines at the top right, and B marks Data Provenance in the menu.](images/global-menu.png)

2. Click the magnifying glass (A). The **Filter** box does not search filenames.

   ![The Provenance page with a table of recent events. A marks the magnifying glass at the top right of the table.](images/provenance-list.png)

3. Type `partner_batch_a.csv` under **Filename** (A) and click **Search** (B).

   ![The Search Events window. A marks the Filename box with partner_batch_a.csv typed in, and B marks Search.](images/provenance-search.png)

4. Find the **SEND** row (A) from the current run. Click the three dots at its end and choose **View Details** (B).

   ![The events for partner_batch_a.csv. A marks SEND in the Type column, and B marks View Details in the menu at the end of that row.](images/send-row.png)

5. **Transit Uri** (A) shows where the file was written. You may need to scroll down to see it.

   ![The Provenance Event window for the SEND event. A marks Transit Uri, file:/opt/nifi/outputs/partner_batch_a.csv.](images/send-details.png)

6. Repeat for the other two filenames.

A file in the folder could be left over from an earlier run. The SEND event shows that this run wrote it. You will trace batch B more closely in [Lab 03](../lab-03/README.md).

## Rerun without mixing outputs

1. Stop GetFile first. Let the downstream queues drain, then stop the group. If files are still queued, finish or document that run before archiving its outputs.
2. Create a labeled folder outside the watched `inputs/` directory, such as `run-01/`. Move the CSVs from Lab 02's `outputs/` and `quarantine/` into separate subfolders in the archive. Save your provenance notes with them. Leave the inbox, output and quarantine directories in place.
3. Check the inbox for leftover copies and move them out of the watched directory before restarting. Leave your source copies untouched. Restart the group, record a new start time, and copy the input files again.
4. Confirm a new **SEND** event for each expected filename and destination. If PutFile reports a filename conflict, retrieve the original from its source folder, archive the conflicting output, and rerun the file. The failed FlowFile ends on the auto-terminated failure path, so restarting the processor alone will not replay it. [PutFile conflict behavior](https://nifi.apache.org/components/org.apache.nifi.processors.standard.PutFile/)

Next: [Lab 03](../lab-03/README.md).
