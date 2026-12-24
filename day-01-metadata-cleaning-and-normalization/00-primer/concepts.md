# Day 01 Primer

Today is about making records consistent without changing what they mean.

## Consistent values

People may write the same city five ways: `NYC`, `New York City`, `New york City`, and so on. A person reads those as one place. A computer counts them as different places, so a search for one misses the others.

Making values consistent means choosing one form and using it every time. Some people call this **normalization**.

## Agreed lists

An agreed list, or **controlled vocabulary**, says which values are allowed. The workshop's [rulebook](../../shared_assets/RULEBOOK.md) has one for places and one for rights. Without a list, two careful people will make two different choices.

## Identifiers

Each record has its own `id`, such as `MF-0001`. Titles and names can repeat or change. The id should not, so you can always find the same record again.

## A record of what changed

**Provenance** is the history of your data: where it came from, and what was done to it. Today you record it in two ways:

- **A recipe** from OpenRefine, which lists the steps you took
- **Notes** in your own words, which explain why

You need both. A recipe can show that `Cc-by` was left alone. Only a note can say it was left because nobody knows the version.

## Three kinds of problem

| Kind | Example | What to do |
|---|---|---|
| Same value, written differently | `PUBLIC DOMAIN` and `Public domain` | Fix it |
| Value missing from the source | A blank creator | Say so, with `Not recorded` |
| Meaning is unclear | `See curator`, or `Marsh, T.` | Do not guess. Set it aside or leave it, and write a note |

The third kind matters most. A wrong guess looks exactly like a correct value, so nobody will know to check it.

## Why OpenRefine

OpenRefine is free and runs on your own computer. It shows every value in a column, suggests groups, lets you undo any step, and saves your steps as a recipe.

It cannot tell you which "T. Marsh" made a drawing, or what rights apply. Those answers come from people.

## Read more

- [Documentation that travels with data](../../learn/documentation_that_travels_with_data.md)
- [Licensing for datasets and media](../../learn/licensing_for_datasets_and_media.md)
- [Data lakes, warehouses and lakehouses](../../learn/data_lakes_warehouses_lakehouses.md)

Next: [Lab 01](../01-labs/lab-01/README.md)
