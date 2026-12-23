# Provenance Narrative Template

Tell the story of one file in plain language. A colleague who has never opened NiFi should be able to follow it.

**File name:**
**Date and time processed:**
**Where it ended up:** outputs / quarantine

## What happened, step by step

| Time | Event in NiFi | Processor | What it means in plain language |
|---|---|---|---|
| | | GetFile | |
| | | UpdateAttribute | |
| | | ReplaceText | |
| | | RouteOnContent | |
| | | PutFile | |

## Why it ended up there

Which rule made the decision? Which row or value caused it?

## What I would tell a colleague

Two or three sentences.

## What happens next

- [ ] Fix the data and run it again
- [ ] Ask the data owner a question
- [ ] Change the rule
- [ ] Leave the file in quarantine

**Notes:**
