# The Mill Ferry Practice Collection

The Mill Ferry Community Archive is **fictional**. Its records, people and organizations were invented for this workshop. The cities are real, but the events and items are not. Do not cite these records as history.

## The story

Mill Ferry is preparing its catalogue for sharing. You start with a messy export of 60 records. Three have unclear rights, so 57 move on. A partner then sends two batches of 10. By Day 4 you have 77 records ready to publish.

## Starting files

You can start on any day. If you finished the day before, use your own file instead.

| Day | Folder | What is in it |
|---|---|---|
| 1 | `day-01-start/` | The messy export, 60 records |
| 2 | `day-02-start/` | The cleaned collection, 57 records, two partner batches, and the partner's reply about one of them |
| 3 | `day-03-start/` | The three accepted files, plus a small practice file with deliberate mistakes |
| 4 | `day-04-start/` | The combined collection, 77 records, and its quality report |

## Answer key

Try each lab before you open `answer-key/`. It holds a finished cleaning recipe, the three records set aside, notes on possible duplicates, the corrected partner batch, and the report for the practice file. Your answers may differ and still be sound, as long as you can explain them.

## For maintainers

The supplied files are made from one another. If you change the messy export, the rules, the cleaning recipe or a partner batch, rebuild and check them from the top folder:

```
python3 scripts/handoffs.py --write
python3 scripts/validate_workshop.py
```
