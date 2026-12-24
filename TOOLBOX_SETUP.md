# Toolbox Setup

Set up only what you need for the day you are starting.

| Day | What you need |
|---|---|
| 1 | [OpenRefine](#openrefine), and a Google account for Colab |
| 2 | The [workshop files](#downloading-the-workshop-files), [Docker](#what-is-docker) and [NiFi](#apache-nifi-runs-inside-docker). There is also a [walkthrough without Docker](day-02-repeatable-flows-and-provenance/walkthrough.md) |
| 3 | A Google account for [Colab](#python-and-colab), or Python 3.11 or newer on your computer |
| 4 | The [workshop files](#downloading-the-workshop-files), Python 3.11 or newer or a Google account for Colab, and a [Zenodo Sandbox](#zenodo-sandbox) account. There is also an offline route |

If your computer will not let you install software, pair with someone for OpenRefine on Day 1, use the walkthrough for Day 2, and use Colab for the notebooks and checks on Days 1, 3 and 4.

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
- `cd folder-name` moves you into a folder, like double-clicking it in Finder or File Explorer
- `ls` (macOS/Linux) or `dir` (Windows) lists what is in the current folder
- `Ctrl+C` stops a running program. In a terminal, it does not copy text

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

Day 2 uses [Docker Desktop](https://www.docker.com/products/docker-desktop). Install it before the session, and open it once to check that it starts.

Docker Desktop is free for personal and educational use. If you're installing it for work at a government body or a large organization, check [Docker's terms](https://docs.docker.com/subscription/desktop-license/) first, or use the [walkthrough](day-02-repeatable-flows-and-provenance/walkthrough.md).

Docker runs self-contained software packages called **containers**. A container bundles software with everything it needs, so it works the same way on any computer. You do not install NiFi directly on your machine. Instead, Docker downloads a pre-built NiFi package (called an **image**) and runs it in an isolated container.

**Why use Docker?** Installing NiFi manually would require many steps and could conflict with other software on your computer. Docker handles all that complexity. You run one command, and Docker does the rest.

**Key terms you will see:**
- **Image**: A pre-built software package. Docker downloads the NiFi image once and reuses it.
- **Container**: A running instance of an image. When you run `docker compose up`, Docker creates a container from the NiFi image.
- **Port**: A numbered door on your computer. NiFi uses port 8443, so you access it at `https://localhost:8443/nifi/`.
- **Volume** or **mount**: A window between the container and your computer's folders. This lets NiFi read and write files on your machine.

### Apache NiFi (runs inside Docker)

Follow [Day 2 Lab 01](day-02-repeatable-flows-and-provenance/01-labs/lab-01/README.md) for setup, sign-in and shutdown. If you cannot run Docker, follow the [guided walkthrough](day-02-repeatable-flows-and-provenance/walkthrough.md).

### Python and Colab

Days 1 and 3 use **notebooks**: pages that mix notes with small blocks of code, called cells. You run one cell at a time and read the result below it. There are two ways to run them.

**In your browser, with Colab (easiest).** Click **Open in Colab** in the lab and sign in with a Google account. There is nothing to install. Each notebook opens in its own empty workspace, so upload your files each time.

**On your own computer.** You need [Python](https://www.python.org/downloads/) 3.11 or newer. Day 4 uses it too.

1. Open a [terminal](#what-is-a-terminal) and move into the workshop folder.
2. Check your version with `python3 --version`. On Windows, type `python` instead of `python3` here and in the next step.
3. Run `python3 -m venv venv`. This makes a **virtual environment**, a separate space for this workshop's tools, so they do not affect anything else on your computer.
4. Turn it on. On macOS or Linux, run `source venv/bin/activate`. On Windows, run `venv\Scripts\activate`. You should see `(venv)` at the start of the line. Do this each time you open a new terminal.
5. Install the tools: `python -m pip install notebook 'pandera[pandas]==0.37.1'`. In Windows Command Prompt, use double quotes instead of single quotes.
6. Start Jupyter with `python -m notebook`. It opens in your browser. Find the notebook in the lab's folder.

If you cannot install Python, use Colab for Days 1 and 3, and the [checks notebook](day-04-publishing-with-care/01-labs/lab-01/README.md#if-you-cannot-install-python) for Day 4.

| Problem | What to try |
|---|---|
| Colab or Jupyter cannot find pandas or pandera | Run the install cell again. If that does not help, choose **Runtime**, then **Restart session** in Colab, and run the cells from the top |
| A file is not found in Colab | Upload it again. Colab clears its workspace when it disconnects |

### Pandera

Pandera is the Python tool that checks data against rules you write on Day 3. In Colab, the notebooks install it for you. On your own computer, step 5 above installs it.

To check it, run `python -c "import pandera.pandas"`. If nothing appears, it is working.

### Streamlit (optional)

Streamlit turns the finished Day 4 package into a simple web page that colleagues can browse. [Day 4 Lab 03](day-04-publishing-with-care/01-labs/lab-03/README.md) has the steps.

### Zenodo Sandbox

Day 4 rehearses a deposit in [Zenodo Sandbox](https://sandbox.zenodo.org/), a practice copy of Zenodo. Check that you can sign in before the session. A regular Zenodo account does not work there, so you may need to make a separate one. If you cannot sign in, [Day 4 Lab 02](day-04-publishing-with-care/01-labs/lab-02/README.md) has an offline route.

## Check that you are ready

You are ready for a day when:

- **Day 1:** OpenRefine opens and shows **Create project**
- **Day 2:** NiFi opens at `https://localhost:8443/nifi/` and you can sign in
- **Day 3:** a cell runs in Colab or Jupyter
- **Day 4:** `python3 --version` shows 3.11 or newer, or the checks notebook opens in Colab. For the online route, you can also sign in to Zenodo Sandbox
