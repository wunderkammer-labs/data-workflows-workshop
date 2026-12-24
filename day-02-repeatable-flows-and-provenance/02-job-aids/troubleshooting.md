# Day 2 Troubleshooting

| What you see | What to check |
|---|---|
| NiFi does not open | Run `docker compose ps` and `docker compose logs nifi` from Lab 01. Wait for startup and use HTTPS on port 8443. |
| Browser certificate warning | Confirm the address is exactly `https://localhost:8443/nifi/` and follow [the local setup instructions](../01-labs/lab-01/README.md#start-and-sign-in). |
| Sign-in fails | Use the generated credentials from the startup log. If you stopped and started the same container, the previous credentials still apply. |
| No new output | Check the source file is a `.csv` in Lab 02's `inputs/`, then make sure GetFile and its downstream processors are running. |
| A processor will not start | Check the required properties and the relationship settings in [Lab 02](../01-labs/lab-02/README.md). |
| PutFile reports a conflict | Archive the existing file, copy the input again, and look for a new SEND event. See [rerun steps](../01-labs/lab-02/README.md#rerun-without-mixing-outputs). |
| An old output exists but there is no new SEND event | Check the current run’s time range and the processor bulletins. Use the rerun steps to separate old results from new evidence. |
| The bad batch passes | Check the RouteOnContent pattern and connections. Confirm `rights` is the final column and the file has one record per line. |
| Nothing appears in provenance | Click the magnifying glass and search under **Filename**. The **Filter** box does not search filenames. Check that the date range includes your run. |
| Docker is unavailable | Use the [guided walkthrough](../walkthrough.md). |
