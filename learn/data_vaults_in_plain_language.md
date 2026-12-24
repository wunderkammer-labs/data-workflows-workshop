# Data Vaults

A data vault is a way to design a database so that nothing is ever overwritten. When something changes, you add a new dated entry and keep the old one. You do not need one for this workshop.

## The three parts

| Part | What it holds | Collections example |
|---|---|---|
| **Hub** | An identifier that never changes | The record number MF-0074 |
| **Link** | A relationship between two things | MF-0074 came from partner batch B |
| **Satellite** | Details that can change, each with a date | The rights value, and when it was recorded |

## An example

When partner batch B arrived, MF-0074 said `Rights Unknown`. The partner then confirmed `Rights Reserved`.

In a spreadsheet, you would type over the old value and the history would be gone. In a vault, both values stay:

| Record | Rights | Recorded | Source |
|---|---|---|---|
| MF-0074 | Rights Unknown | First delivery | Partner batch B |
| MF-0074 | Rights Reserved | After the reply | Partner's reply |

## Borrow the idea

Organizations use data vaults when they combine many systems and must be able to show the full history. That takes specialist skills. You can get much of the value more simply:

- Give each record an identifier, and never reuse it.
- Keep the file you were sent, and correct a copy. You do this with batch B on Day 2.
- Write down the date and the evidence for each important change.

Back to [Background Reading](README.md)
