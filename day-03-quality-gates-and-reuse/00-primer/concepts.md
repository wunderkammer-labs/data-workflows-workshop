# Day 03 Primer

A quality gate is a set of checks applied before data moves to its next use. Day 2 routed batches using a rights token. Today you check more of the records, write down your rules, and show the results to the person who needs to act.

- **Structural checks** ask whether the files can be read, have the agreed columns and contain the expected records.
- **Value checks** ask whether a value is allowed. For example, `NYC` is readable text, but the [rulebook](../../shared_assets/RULEBOOK.md) requires `New York City, NY`.
- **A practice failure** shows that the rules catch known problems. Run the same rules on the real collection before handing it off.
- **A quality report** turns a failure into a task. Include the row, column, value, reason and next step.

Rules express expectations. They cannot confirm that a person made an object or that a rights statement is true. Keep source evidence with decisions.

Optional reading: [Documentation that travels with data](../../learn/documentation_that_travels_with_data.md) and [Licensing for datasets and media](../../learn/licensing_for_datasets_and_media.md).
