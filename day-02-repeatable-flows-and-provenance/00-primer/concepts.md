# Day 02 Primer

A repeatable workflow does the same checks every time a new file arrives. The people who run it can explain its rules and review the files it sets aside.

- **Ingest.** A NiFi processor picks up a copy from the inbox. NiFi calls the file plus its attributes a **FlowFile**.
- **Normalize.** A second processor makes an agreed spelling change. The text must give an explicit license version before the flow can standardize it.
- **Route.** A third processor sends the whole file to an accepted or quarantine folder. A single unclear value holds the whole batch for review.
- **Record.** NiFi's **provenance** events show how the file moved. **Lineage** connects those events into a path.

The [rulebook](../../shared_assets/RULEBOOK.md) describes the agreed rights tokens. The routing rule checks those tokens for these simple workshop CSVs. It cannot verify a rights claim or tell you whether a date or an ID is valid. Day 3 adds those other checks.

Notice where people still make decisions. When the records lack evidence, quarantine gives someone a chance to ask the partner. Once the partner supplies an answer, the same workflow checks the replacement file.

Next: [Start NiFi](../01-labs/lab-01/README.md) or use the [guided walkthrough](../walkthrough.md).
