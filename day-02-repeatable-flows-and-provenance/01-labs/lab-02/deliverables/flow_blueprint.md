# Flow Blueprint

A plain-language record of the Lab 02 flow. Update it whenever you change a setting.

**Flow name:** Day 02 intake flow
**Built by:**
**Date:**

## Path

GetFile → UpdateAttribute → ReplaceText → RouteOnContent → PutFile (outputs or quarantine)

## Settings

| Step | Processor | Setting | Value | Why |
|---|---|---|---|---|
| 1 | GetFile | Input Directory | `/opt/nifi/inputs` | The folder NiFi watches |
| 1 | GetFile | Keep Source File | `false` | Stops the same file from being processed twice |
| 2 | UpdateAttribute | `rights.allowed` | `Public Domain,CC BY 4.0,Rights Reserved` | Records the allowed values with each file |
| 3 | ReplaceText | Search Value | `(?i)cc[- ]?by[- ]?4\.0` | Finds variants such as `cc by 4.0` |
| 3 | ReplaceText | Replacement Value | `CC BY 4.0` | The one approved spelling |
| 3 | ReplaceText | Evaluation Mode | `Entire text` | Treats the file as one piece of text |
| 4 | RouteOnContent | Match Requirement | `content must contain match` | One bad row is enough to flag the file |
| 4 | RouteOnContent | `quarantine` | See below | Finds rows without an allowed rights value |
| 5 | PutFile (clean) | Directory | `/opt/nifi/outputs` | Files that passed |
| 5 | PutFile (questionable) | Directory | `/opt/nifi/quarantine` | Files a person should review |

Quarantine pattern:

```
(?m)^(?!id,)(?!.*,"?(Public Domain|CC BY 4\.0|Rights Reserved)"?\s*$).+$
```

It assumes the header row starts with `id,` and `rights` is the last column.

## Connections

| From | Relationship | To |
|---|---|---|
| GetFile | `success` | UpdateAttribute |
| UpdateAttribute | `success` | ReplaceText |
| ReplaceText | `success` | RouteOnContent |
| RouteOnContent | `unmatched` | PutFile (outputs) |
| RouteOnContent | `quarantine` | PutFile (quarantine) |

Terminated: `failure` on ReplaceText, and `success` and `failure` on both PutFile processors.

## What I changed, and why

-
