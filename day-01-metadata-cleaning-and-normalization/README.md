# Day 01: Clean Your Data

Today you take a messy list of collection records and make it clear, consistent and ready for someone else to use. You also save the steps you took, so the work can be checked and repeated.

The records come from the Mill Ferry Community Archive, a [fictional archive](../shared_assets/datasets/README.md) made for this workshop. The habits work for any spreadsheet that has passed through many hands.

## What you will make

| File | What it is |
|---|---|
| `collection_cleaned.csv` | 57 records that follow one set of rules |
| `needs_review.csv` | 3 records with rights that nobody should guess |
| `duplicate_notes.md` | Notes on records that look alike |
| `openrefine_operations.json` | Your cleaning recipe |
| `check_summary.md` | A short report showing the clean file follows the rules |

## Before you begin

1. Make a new folder on your computer for your workshop files.
2. Install OpenRefine and check that it opens. Follow [Toolbox Setup](../TOOLBOX_SETUP.md#openrefine). Do this before the session, because the download can be slow.
3. Have a Google account ready for Lab 03, which runs in your browser.
4. Download the workshop folder if you want the files together. [Lab 01](01-labs/lab-01/README.md) also links directly to the files you need.
5. Open the [Collection Rulebook](../shared_assets/RULEBOOK.md). You will use it all four days.

You do not need to know how to code.

## Plan for the day

| Part | What you do | Time |
|---|---|---|
| [Primer](00-primer/concepts.md) | Read the main ideas | About 5 minutes |
| [Lab 01](01-labs/lab-01/README.md) | Import the records and find the problems | About 15 minutes |
| [Lab 02](01-labs/lab-02/README.md) | Clean, set aside, export and save the recipe | About 40 minutes |
| [Lab 03](01-labs/lab-03/README.md) | Check the result against the rules | About 15 minutes |

**Short on time?** Do Lab 01, then Lab 02 through Step 4. Use the [supplied cleaned file](../shared_assets/datasets/day-02-start/collection_cleaned.csv) and [review file](../shared_assets/datasets/answer-key/needs_review.csv) for Lab 03. Bring the cleaned file to Day 2.

## Keep these open while you work

- [Quick reference](02-job-aids/quick_reference.md)
- [Troubleshooting](02-job-aids/troubleshooting.md)
- [Today's glossary](00-primer/glossary_day.md) and the [full glossary](../GLOSSARY.md)

## Check what you learned

- [Knowledge check](03-assessments/knowledge_check.md), with answers
- [Performance task](03-assessments/performance_task.md): clean a new file on your own
- [Rubric](03-assessments/rubric.md) for the performance task

## Working alone or leading a group

**On your own:** follow the labs in order. Try each step before you look at the [answer key](../shared_assets/datasets/README.md#answer-key).

**Leading a group:** ask everyone to install OpenRefine beforehand. Show Lab 01, Step 2 on a shared screen, then let pairs work. Stop after Lab 02, Step 6 and ask each pair what they decided about MF-0044 and MF-0045. The disagreement is the useful part.

## You are done when

- [ ] `collection_cleaned.csv` has 57 records, and `needs_review.csv` has 3
- [ ] You have notes on three possible duplicate pairs
- [ ] Your recipe is saved with your files
- [ ] Your check summary says **Ready for Day 2**

## What comes next

On Day 2, a partner sends Mill Ferry two more batches of records. You will build a workflow that accepts files that follow the rules and holds back files that do not. Your `collection_cleaned.csv` is the first file to go through it.

## Take it further

- **Try another clustering method.** Reopen the project from Lab 01, cluster `place` again, and change **Method** to **Nearest neighbor**. Which suggestions are wrong?
- **Look at your own data.** Facet the messiest column in a list you work with. What would your allowed values be?
- **Read about rights statements.** [RightsStatements.org](https://rightsstatements.org/) offers standard statements that many museums, libraries and archives use.

## Questions to think about

- What did the facets show you that scrolling would have missed?
- Which decision was hardest, and who would you ask about it at work?
- What would someone need to know to trust your cleaned file?
