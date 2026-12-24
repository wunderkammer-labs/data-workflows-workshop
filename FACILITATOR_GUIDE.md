# Facilitator Guide

How to prepare for the workshop, run each session, and keep going when something fails.

## One week before

1. **Do all four days yourself**, on the kind of computer your group will use. Write down how long each lab takes you. Beginners will need longer.
2. **Choose how to run Day 2.** NiFi needs Docker, which many managed computers block.

   | Option | Best when |
   |---|---|
   | Everyone runs NiFi | People can install Docker and have tested it |
   | You run NiFi on a shared screen | Only your computer can run Docker |
   | Everyone uses the [walkthrough](day-02-repeatable-flows-and-provenance/walkthrough.md) | Nobody can run Docker |

3. **Check accounts.** Days 1 and 3 use a Google account for Colab, and so does Day 4 for anyone who cannot install Python. Day 4 also uses a Zenodo Sandbox account, which is separate from a regular Zenodo account. Some organizations block Colab, so ask.
4. **Send people the setup steps**: the [workshop download](START_HERE.md#get-the-files) and [Toolbox Setup](TOOLBOX_SETUP.md).

## The day before

- Ask people to confirm that the tool for the next session opens. Hold a separate 30-minute setup session if you can. Setup during a lab uses up the lab.
- For Day 2, ask people to start NiFi once. The first download is large.
- Put the download on a USB drive or shared folder in case the internet is slow.

## Timing

| Day | Primer | Lab 1 | Lab 2 | Lab 3 | Total |
|---|---|---|---|---|---|
| 1 | 5 | 15 | 40 | 15 | 75 minutes |
| 2 | Included | 15 | 35 | 20 | 70 minutes |
| 3 | 5 | 15 | 25 | 20 | 65 minutes |
| 4 | Included | 20 | 30 | 20, optional | 50 or 70 minutes |

These are estimates. Plan for 90 minutes, and leave 10 at the end for questions.

**If you are running late**

| Day | What to do |
|---|---|
| 1 | Stop after Lab 02, Step 4, and give people the supplied clean file |
| 2 | Show the flow already built, and spend the time on Lab 03 |
| 3 | Give people the completed rules after they have written one of the three |
| 4 | Skip Lab 03, and take the offline route in Lab 02 |

## Where to stop and talk

| Day | Stop here | Ask |
|---|---|---|
| 1 | Lab 02, Step 6 | MF-0044 and MF-0045 look the same. Would you merge them? What would you check first? |
| 2 | Lab 03, after tracing batch B | One record had a problem, but the whole file was held back. Is that what you would want at work? |
| 3 | Lab 03, after the passing report | The collection passed. What could still be wrong with it? |
| 4 | Lab 02, Step 1 | The list has an open license, but MF-0023 says `Rights Reserved`. Can you reuse the photograph? |

People will disagree. Ask what evidence would settle it.

## When something fails

If someone falls behind, give them the next day's starting files. Nobody has to finish one day before beginning the next.

| Problem | What to do |
|---|---|
| OpenRefine will not install | Pair up, or run it on a shared screen while people decide each fix |
| Docker or NiFi will not start | Switch to the [walkthrough](day-02-repeatable-flows-and-provenance/walkthrough.md). It uses the same files and evidence from a real run |
| Colab is blocked or slow | Run the notebooks in Jupyter, following [Toolbox Setup](TOOLBOX_SETUP.md), or share your screen |
| Someone cannot install Python for Day 4 | Use the [checks notebook](day-04-publishing-with-care/01-labs/lab-01/README.md#if-you-cannot-install-python) in Colab |
| Someone cannot sign in to the Sandbox | Take the offline route in Day 4, Lab 02. It meets the same goals |
| The internet goes down | OpenRefine, Jupyter and NiFi keep working once they are installed |

## Files to have ready

| For | Starting files | Answers |
|---|---|---|
| Day 1 | [Messy export](shared_assets/datasets/day-01-start/collection_export_raw.csv) | [Recipe](shared_assets/datasets/answer-key/openrefine_operations.json), [review file](shared_assets/datasets/answer-key/needs_review.csv), [duplicate notes](shared_assets/datasets/answer-key/duplicates.md) |
| Day 2 | [Clean file](shared_assets/datasets/day-02-start/collection_cleaned.csv), [batch A](shared_assets/datasets/day-02-start/partner_batch_a.csv), [batch B](shared_assets/datasets/day-02-start/partner_batch_b.csv), [partner's reply](shared_assets/datasets/day-02-start/partner_reply.md) | [Corrected batch B](shared_assets/datasets/answer-key/partner_batch_b_fixed.csv), [finished flow](day-02-repeatable-flows-and-provenance/01-labs/lab-02/deliverables/flow_definition_example.json) |
| Day 3 | [Clean file](shared_assets/datasets/day-03-start/collection_cleaned.csv), [batch A](shared_assets/datasets/day-03-start/partner_batch_a.csv), [fixed batch B](shared_assets/datasets/day-03-start/partner_batch_b_fixed.csv), [practice file](shared_assets/datasets/day-03-start/practice_with_problems.csv) | [Completed rules](shared_assets/datasets/answer-key/validation_schema.py), [practice report](shared_assets/datasets/answer-key/practice_report.md) |
| Day 4 | [Collection](shared_assets/datasets/day-04-start/collection_curated.csv) and [report](shared_assets/datasets/day-04-start/validation_report.md), used as a pair | [Package file list](day-04-publishing-with-care/01-labs/lab-02/README.md#step-4-build-and-open-the-final-zip) |

Each knowledge check has its answers at the bottom of the page. Each performance task has a rubric.

## Using your own data

Run the workshop once with the practice collection first. Then choose a small list with nothing private in it, and write your own rulebook before you begin. The Day 2 patterns and Day 3 rules fit the Mill Ferry columns, so they will need changing. Read [Security and Data Handling](SECURITY_AND_DATA_HANDLING.md) before you upload anything to Colab or Zenodo.

## Afterward

Ask each person which step took longest, and where they got stuck. If a page was unclear, [open an issue](https://github.com/wunderkammer-labs/data-workflows-workshop/issues) so it can be fixed.
