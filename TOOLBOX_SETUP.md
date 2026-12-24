# Toolbox Setup

Set up only what you need for the day you are starting.

| Day | What you need |
|---|---|
| 1 | [OpenRefine](#openrefine), and a Google account for Colab |
| 2 | The [workshop files](#downloading-the-workshop-files), [Docker](#what-is-docker) and [NiFi](#apache-nifi-runs-inside-docker). There is also a [walkthrough without Docker](day-02-repeatable-flows-and-provenance/walkthrough.md) |
| 3 | A Google account for [Colab](#python--colab-how-to-get-it-and-run-it), or Python 3.11 or newer on your computer |
| 4 | The [workshop files](#downloading-the-workshop-files), Python 3.11 or newer, and a [Zenodo Sandbox](#zenodo-sandbox-day-04) account. There is also an offline route |

If your computer will not let you install software, use Colab for Days 1 and 3, the walkthrough for Day 2, and pair with someone for OpenRefine.

---

## Downloading the Workshop Files

### Option A: Download as ZIP (easiest)
1. [Download the whole workshop (ZIP)](https://github.com/wunderkammer-labs/data-workflows-workshop/archive/refs/heads/main.zip)
2. Unzip it somewhere you can find again, such as your Documents folder

The unzipped folder is called `data-workflows-workshop-main`. The labs call it the **workshop folder**.

### Option B: Use Git (if you have it installed)
Git is a tool for downloading and tracking code projects. If you have Git installed, open a terminal and run:
```
git clone https://github.com/wunderkammer-labs/data-workflows-workshop.git
```
This creates a folder called `data-workflows-workshop` with all the files. This is your **workshop folder**.

**How to check if Git is installed:** Open a terminal and type `git --version`. If you see a version number, Git is installed. If not, use Option A or install Git from https://git-scm.com/downloads.

---

### What is a terminal?

A **terminal** (also called a command line) is a text-based way to talk to your computer. Instead of clicking icons, you type commands. It looks like a plain window with text.

**Where to find it:**
- **macOS**: Open the "Terminal" app (in Applications > Utilities, or search for "Terminal")
- **Windows**: Open "Command Prompt" or "PowerShell" (search for either in the Start menu)
- **VS Code**: If you use VS Code, there is a built-in terminal (View > Terminal or press Ctrl+` on Windows, Cmd+` on Mac)

**Common commands you will use:**
- `cd folder-name` — "Change directory." This moves you into a folder. Think of it like double-clicking a folder in Finder/File Explorer.
- `ls` (macOS/Linux) or `dir` (Windows) — List what is in the current folder
- `Ctrl+C` — Stop a running program (this is NOT copy/paste in the terminal)

**Example:** If you downloaded this workshop to your Documents folder as a ZIP, you would open a terminal and type:
```
cd Documents/data-workflows-workshop-main
```
If you used Git, leave off `-main`.
Now you are "inside" the workshop folder and can run commands there.

---

### OpenRefine

For Day 1, get the [stable OpenRefine package for your operating system](https://openrefine.org/download.html). The lab screenshots use OpenRefine 3.10.1.

- **macOS:** Open the disk image and drag OpenRefine into Applications. Open the app from there.
- **Windows:** Choose the package with Java included. Extract the ZIP and run `openrefine.exe`.
- **Linux:** Extract the archive and run `./refine` from the extracted directory. Check the Java requirements for your release in the [OpenRefine installation guide](https://openrefine.org/docs/manual/installing).

OpenRefine runs on your computer and displays its workspace in your browser. If a tab does not open, go to `http://127.0.0.1:3333`. You should see the OpenRefine home screen and the **Create project** option.

### What is Docker?

Install [Docker Desktop](https://www.docker.com/products/docker-desktop) before Day 2, and open it once to check that it starts.

Docker is a free program that runs self-contained software packages called **containers**. A container bundles software with everything it needs, so it works the same way on any computer. You do not install NiFi directly on your machine. Instead, Docker downloads a pre-built NiFi package (called an **image**) and runs it in an isolated container.

**Why use Docker?** Installing NiFi manually would require many steps and could conflict with other software on your computer. Docker handles all that complexity. You run one command, and Docker does the rest.

**Key terms you will see:**
- **Image**: A pre-built software package. Docker downloads the NiFi image once and reuses it.
- **Container**: A running instance of an image. When you run `docker compose up`, Docker creates a container from the NiFi image.
- **Port**: A numbered door on your computer. NiFi uses port 8443, so you access it at `https://localhost:8443/nifi/`.
- **Volume** or **mount**: A window between the container and your computer's folders. This lets NiFi read and write files on your machine.

### Apache NiFi (runs inside Docker)

Follow [Day 2 Lab 01](day-02-repeatable-flows-and-provenance/01-labs/lab-01/README.md) for setup, sign-in and shutdown. If you cannot run Docker, follow the [guided walkthrough](day-02-repeatable-flows-and-provenance/walkthrough.md).

### Python + Colab: How to get it and run it
- What it is: Notebook and scripting environment for profiling and validation.
- How you use it in this workshop: Run Day 01 and Day 03 notebooks to check cleaned data and validation rules.
- How you access it: Browser (Colab) or local install.
- Get it here: Python downloads at https://www.python.org/downloads/; Colab at https://colab.research.google.com.

**What is a notebook?** A notebook is a document that mixes text explanations with runnable code. The code lives in "cells" — small boxes you click and run one at a time. Results appear directly below each cell. Colab notebooks run in your browser, so you do not need to install Python.

**What is pip?** pip is a tool that downloads and installs Python add-ons (called "packages" or "libraries"). The command `python -m pip install 'pandera[pandas]==0.37.1'` tells pip to download Pandera and everything it needs.

**What is a virtual environment?** A virtual environment is an isolated workspace for Python. It keeps the packages you install for this workshop separate from other Python projects. This prevents conflicts.

**How to create a virtual environment (local install):**
1. Open a terminal and navigate to the workshop folder
2. Run: `python3 -m venv venv` (this creates a folder called `venv`)
3. Activate it:
   - macOS/Linux: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
4. You should see `(venv)` at the start of your terminal prompt
5. Install the local notebook tools: `python -m pip install notebook 'pandera[pandas]==0.37.1'`. Start Jupyter with `python -m notebook`.

- Open it like this: For Colab, click **Open in Colab** in the lab and run the cells in order. For local, follow the virtual environment steps above, then run notebooks or scripts from the lab folder.
- Quick check: `python --version` shows 3.11 or newer locally, and the first import cell in Colab runs without errors.
- Common problems and fixes:
  - pandas or pandera not found: rerun the install cell. If that does not help, choose **Runtime**, then **Restart session**, and run the cells from the top.
  - File not found: ensure CSV is uploaded or paths point to repo files; in Colab, re-upload the file each session.

### Pandera: How to get it and run it
- What it is: Declarative data validation for pandas dataframes.
- How you use it in this workshop: Write Day 03 validation schemas and run them on clean and intentionally bad data.
- How you access it: Install inside your Python environment or Colab session.
- Get it here: https://pypi.org/project/pandera/ (install with `python -m pip install 'pandera[pandas]==0.37.1'`).
- Open it like this: After installing, run `python -c "import pandera.pandas"` or import in a notebook to confirm. Use the provided schema examples in the labs.
- Quick check: Pandera imports with no errors and validation functions run.
- Common problems and fixes:
  - Validation stops after one error: use `lazy=True` to see all failures.
  - Day 3 reads CSV values as text. Keep the supplied column types and check the format before comparing a numeric year.

### Streamlit (Day 04 optional): How to get it and run it

Streamlit turns the finished package into a simple web page that colleagues can browse. Follow [Day 04 Lab 03](day-04-publishing-with-care/01-labs/lab-03/README.md) to install and run it.

### Zenodo Sandbox (Day 04)

- For the online exercise, confirm you can sign in at [Zenodo Sandbox](https://sandbox.zenodo.org/) before the workshop.
- Follow [Day 04 Lab 02](day-04-publishing-with-care/01-labs/lab-02/README.md) to complete the worksheet, reserve a DOI and rehearse a deposit. If you cannot sign in, follow the offline review in that lab.

## Check that you are ready

You are ready for a day when:

- **Day 1:** OpenRefine opens and shows **Create project**
- **Day 2:** NiFi opens at `https://localhost:8443/nifi/` and you can sign in
- **Day 3:** a cell runs in Colab or Jupyter
- **Day 4:** `python3 --version` shows 3.11 or newer, and you can sign in to Zenodo Sandbox
