# Quick Reference

## Where things are in OpenRefine

| I want to | Go to |
|---|---|
| See every value in a column | Column arrow, **Facet**, **Text facet** |
| Remove extra spaces at the ends | Column arrow, **Edit cells**, **Common transforms**, **Trim leading and trailing whitespace** |
| Remove extra spaces in the middle | The same menu, **Collapse consecutive whitespace** |
| Group similar values | Column arrow, **Edit cells**, **Cluster and edit…**, then **Cluster** |
| Change one value everywhere | Point to it in a facet, then click **edit** |
| Find titles that match exactly | Column arrow, **Facet**, **Customized facets**, **Duplicates facet** |
| Show several values at once | Click one in the facet, then **include** beside the others |
| Show everything else | **invert**, at the top of the facet |
| Show every row again | **Remove all**, above the facets |
| Undo | **Undo / Redo** tab, then click the last step you want to keep |
| Save the clean file | **Export**, **Comma-separated value** |
| Save your recipe | **Undo / Redo** tab, **Extract…**, **Export** |
| Repeat a recipe | **Undo / Redo** tab, **Apply…** |
| Back up the project | **Export**, **OpenRefine project archive to file** |

## A good order to work in

1. Look, using facets
2. Fix spacing
3. Cluster
4. Fix what is left from the facet
5. Set aside what you cannot decide
6. Check the row count, then export
7. Save the recipe and your notes

## Before you merge two values

- Do they mean the same thing, or do they only look alike?
- Does the new value match the rulebook exactly?
- Would you be comfortable explaining the choice to the person who made the record?

## Before you export

- Look at the row count above the table. OpenRefine exports only the rows that match your facets.
