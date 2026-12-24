# Glossary

Words used on more than one day. Each day also has its own short glossary.

## Files

- **CSV:** a plain text file that holds a table, with commas between the columns.
- **JSON:** a text format that programs use for settings and saved steps. The OpenRefine recipe and the NiFi flow are JSON files.
- **YAML:** a text format that uses indentation to organize settings. `docker-compose.yml` and `CITATION.cff` are written in YAML.
- **UTF-8:** the usual way of storing text, including accents and other scripts. If you see `Ã©` instead of `é`, a program opened the file with the wrong setting.
- **ZIP:** one file that holds a whole folder.
- **Checksum:** a short code worked out from a file's contents. If the file changes at all, so does the code. Day 4 uses one to prove that a report belongs to a CSV.

## Data

- **Catalogue record:** a description of one item. In this workshop, it is one row of a CSV.
- **Metadata:** information that describes something, such as a photograph's title, maker and date.
- **Rulebook:** the workshop's agreed [columns, values and rules](shared_assets/RULEBOOK.md).
- **Normalization:** writing the same value the same way every time, without changing its meaning.
- **Validation:** checking that data follows the rules. It does not prove that the facts are true.
- **Schema:** the rules for a table's columns and values, saved in a form a program can use.
- **Provenance:** the history of your data, including where it came from and what changed.
- **Lineage:** the path one file took through a workflow.
- **Quarantine:** a separate folder for files that need a person to look at them.
- **Data dictionary:** a list of the columns that explains what each one means.

For data lakes, warehouses, lakehouses and data vaults, see the [background pages](learn/README.md).

## Rights and publishing

- **Rights value:** the entry in the `rights` column. It says whether people may reuse the **item** that a record describes.
- **License:** permission from a rights holder to use something. The license on a data package covers the **files in the package**, not the items they describe.
- **CC BY 4.0:** a license that lets anyone reuse the material if they give credit.
- **Rights Reserved:** ask permission before reusing.
- **DOI:** a permanent identifier for a published item, with a link that keeps working if the files move.
- **CITATION.cff:** a file that tells people and software how to cite a dataset.
- **Version:** a number for a release, such as 1.0.0, so people can say which one they used.
- **Repository:** a service that stores and publishes files, such as Zenodo. GitHub also calls a project folder a repository.

## Tools

- **OpenRefine:** a program for finding and fixing inconsistent values. It saves your steps so you can repeat them.
- **Apache NiFi:** a visual tool for moving files through a series of steps.
- **Docker:** software that runs programs in containers. The workshop uses Docker Desktop to run NiFi.
- **Container:** a package that holds a program and everything it needs, kept apart from the rest of your computer.
- **Docker Compose:** the part of Docker that reads `docker-compose.yml` and starts NiFi with the right settings.
- **localhost:** your own computer. `https://localhost:8443` opens a program running on your machine, not a website. `127.0.0.1` means the same.
- **Port:** a number that tells your computer which program to connect to. NiFi uses 8443 and OpenRefine uses 3333.
- **Terminal:** a window where you type commands.
- **Python:** the programming language used on Days 1, 3 and 4.
- **pip:** the tool that installs Python packages.
- **Virtual environment:** a separate space for one project's Python packages.
- **Notebook:** a page that mixes notes with small blocks of code you can run.
- **Google Colab:** a Google service that runs notebooks in your browser.
- **pandas:** a Python package for working with tables. It calls a table a **DataFrame**.
- **Pandera:** a Python package that checks a table against your rules.
- **Streamlit:** a Python package that turns data into a simple web page.
- **Zenodo:** a public repository for research outputs. **Zenodo Sandbox** is its practice site.
