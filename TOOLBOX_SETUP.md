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

1. [Download the whole workshop (ZIP)](https://github.com/wunderkammer-labs/data-workflows-workshop/archive/refs/heads/main.zip).
2. Unzip it somewhere you can find again, such as your Documents folder.

The unzipped folder is called `data-workflows-workshop-main`. The labs call it the **workshop folder**. On Windows, you may find a second folder with the same name inside the first. Use the inner one, where you can see `README.md`.

If you already use Git, you can clone the workshop instead. Your workshop folder is then called `data-workflows-workshop`, without `-main`.

```sh
git clone https://github.com/wunderkammer-labs/data-workflows-workshop.git
```

### What is a terminal?

A **terminal** is a window where you type commands instead of clicking. Days 2 and 4 use one for a few commands, which you can copy from the labs.

- **macOS:** open **Terminal**, in Applications > Utilities.
- **Windows:** search for **Command Prompt** in the Start menu.
- **Linux:** open **Terminal** from your applications menu.

Most commands only work from the right folder. To move into the workshop folder, type `cd` and its location, then press **Enter**. If you unzipped it in Documents, that is:

```sh
cd Documents/data-workflows-workshop-main
```

If that does not work, type `cd` and a space, drag the folder from Finder or File Explorer onto the terminal window, and press **Enter**.

Two more are useful. `ls` lists what is in the current folder. On Windows, type `dir` instead. **Ctrl+C** stops a running program, on a Mac too. In a terminal, it is not a copy shortcut.

### OpenRefine

For Day 1, get the [stable OpenRefine package for your operating system](https://openrefine.org/download.html). The lab screenshots use OpenRefine 3.10.1.

- **macOS:** Open the disk image and drag OpenRefine into Applications. Open the app from there.
- **Windows:** Choose the package with Java included. Extract the ZIP and run `openrefine.exe`.
- **Linux:** Extract the archive and run `./refine` from the extracted directory. Check the Java requirements for your release in the [OpenRefine installation guide](https://openrefine.org/docs/manual/installing).

OpenRefine runs on your computer and displays its workspace in your browser. If a tab does not open, go to `http://127.0.0.1:3333`. You should see the OpenRefine home screen and the **Create project** option.

### What is Docker?

Day 2 uses [Docker Desktop](https://www.docker.com/products/docker-desktop). Install it before the session, and open it once to check that it starts.

Docker Desktop is free for personal and educational use. If you're installing it for work at a government body or a large organization, check [Docker's terms](https://docs.docker.com/subscription/desktop-license/) first, or use the [walkthrough](day-02-repeatable-flows-and-provenance/walkthrough.md).

Docker runs software in a **container**, a sealed package with everything the software needs. NiFi comes ready to run in one, so you do not have to install NiFi or set it up yourself.

You will see these words on Day 2:

- **Image:** the package Docker downloads. It is large, but you only download it once.
- **Container:** the running copy that Docker makes from the image.
- **Port:** the number after `localhost` in a web address. NiFi uses 8443, so you open it at `https://localhost:8443/nifi/`.
- **Volume** or **mount:** storage outside the container, where NiFi keeps its settings and reads and writes your files.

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
5. Install the tools: `python -m pip install notebook 'pandera[pandas]==0.37.1'`. On Windows, use double quotes instead of single quotes.
6. Start Jupyter with `python -m notebook`. It opens in your browser. Find the notebook in the lab's folder. To run a cell, click it (A), then click the run button (B).

   ![A workshop notebook open in Jupyter. A marks the selected cell, and B marks the run button, a small triangle in the toolbar.](images/jupyter-run.png)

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
