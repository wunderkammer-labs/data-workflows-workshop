# Day 2 Quick Reference

- **Start or stop:** Run `docker compose up -d` or `docker compose stop` from [Lab 01](../01-labs/lab-01/README.md).
- **Open NiFi:** [https://localhost:8443/nifi/](https://localhost:8443/nifi/).
- **Copy inputs:** Lab 02's `inputs/` maps to `/opt/nifi/inputs`. GetFile removes the copy when it ingests the file.
- **Check routing:** `unmatched` goes to accepted outputs, and `quarantine` goes to the separate review folder.
- **Trace:** Open **Data Provenance**, click the magnifying glass, and search by **Filename**. Open the **SEND** event to see where the file went.
- **Save:** Download the process group's flow definition. The named volume also keeps the local configuration between runs.
