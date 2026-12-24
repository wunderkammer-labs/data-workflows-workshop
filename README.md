# Data Workflows Workshop

This workshop teaches practical data work to people who are not data specialists. Work through it on your own, or run it with a group as four sessions of 60 to 90 minutes.

A lot of people who work with important data are not "data people" by training. They know their material deeply, but they are stuck at the edge of a very technical world of tools and jargon. That gap is real. It is also fixable.

If you have ever inherited a spreadsheet that nobody can explain, or tried to merge two exports that "should match" but do not, you already know why these skills matter. The workshop does not dumb the work down. It brings you into it, with support.

## Start here

1. **[Download the whole workshop (ZIP)](https://github.com/wunderkammer-labs/data-workflows-workshop/archive/refs/heads/main.zip)** and unzip it
2. Read [Start Here](START_HERE.md)
3. Set up the tool for your first day with [Toolbox Setup](TOOLBOX_SETUP.md)
4. Begin with [Day 1](day-01-metadata-cleaning-and-normalization/README.md)

Leading a group? Use the [Facilitator Guide](FACILITATOR_GUIDE.md).

## The four days

You follow one small collection, from the fictional Mill Ferry Community Archive, from a messy export to a published dataset.

| Day | What you do | Main tool |
|---|---|---|
| [1. Clean](day-01-metadata-cleaning-and-normalization/README.md) | Fix messy records and save the steps, so they can be repeated | OpenRefine |
| [2. Repeat](day-02-repeatable-flows-and-provenance/README.md) | Build a workflow that checks new files and holds back a questionable one | Apache NiFi |
| [3. Check](day-03-quality-gates-and-reuse/README.md) | Write rules and report on what passes and what does not | Pandera |
| [4. Publish](day-04-publishing-with-care/README.md) | Package the data so others can understand, reuse and cite it | Zenodo Sandbox |

Do them in order, or start on any day with its [starting files](shared_assets/datasets/README.md#starting-files). The [Workshop Overview](WORKSHOP_OVERVIEW.md) has times and what you will have made by the end of each day.

## From garage to pantry

A garage is where things land when life happens. Boxes show up, old stuff gets stacked, and a few labels get added so things can be found again. A lot of real data starts like that.

A pantry is what you build when other people need to find things. Similar items go together, and the shelves are labeled. It does not have to be perfect. Someone else just has to be able to walk in and find what they need without guessing.

This workshop shows how to move from garage to pantry, with habits you can repeat.

## Why these tools

They are free to use for learning, and they are useful well beyond this workshop. Each one makes the work visible to other people.

- **OpenRefine** fixes inconsistent values and records every change.
- **Apache NiFi** shows a workflow as a picture you can point to and explain. It runs in Docker, and there is a [walkthrough](day-02-repeatable-flows-and-provenance/walkthrough.md) if you cannot use that.
- **Python notebooks** mix notes, code and results on one page. Google Colab runs them in your browser.
- **Pandera** turns "someone should probably check this column" into a rule you can run every time.
- **Zenodo** publishes datasets and gives them a permanent identifier. You practice in its test site, the Sandbox.
- **Streamlit** (optional) lets colleagues browse the result without any code.

## Working with real data

The practice collection is fictional. Real records can involve people, communities, histories and harm. When you use these steps on your own data:

- use only the data you need
- treat identifiers and sensitive fields with care, even when they look harmless
- write down your decisions, especially what you left out
- respect rights, community protocols and your organization's rules
- aim for responsible reuse, not maximum exposure

Read [Security and Data Handling](SECURITY_AND_DATA_HANDLING.md) before you upload anything real.

## What is in this repository

| Folder | What it holds |
|---|---|
| `day-01-...` to `day-04-...` | A primer, three labs, quick references, a knowledge check and a task for each day |
| [`shared_assets/`](shared_assets/README.md) | The practice collection, the rulebook and the answer key |
| [`learn/`](learn/README.md) | Background reading |
| [`scripts/`](scripts/README.md) | The Day 4 checks, and checks for maintainers |

## Use it and improve it

This workshop is published openly because these skills should be shareable. Use it, adapt it and run it anywhere.

- **Text and data** use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the Digital Heritage Innovation Lab, link to this workshop, and say if you changed anything.
- **Code** uses the MIT License.

The [LICENSE](LICENSE) file says what each one covers.

If something is confusing, [open an issue](https://github.com/wunderkammer-labs/data-workflows-workshop/issues) and describe it. Fixes, new troubleshooting cases and translations are welcome as pull requests.
