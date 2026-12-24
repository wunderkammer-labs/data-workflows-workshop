# Lab 01: Start NiFi Locally

Allow 15 minutes after setup. The first image download can take longer.

## Before you start

1. [Download the whole workshop (ZIP)](https://github.com/wunderkammer-labs/data-workflows-workshop/archive/refs/heads/main.zip) and unzip it. NiFi needs its folders and setup file.
2. Start [Docker Desktop](../../../TOOLBOX_SETUP.md#what-is-docker).
3. Open a terminal in this lab's folder, `day-02-repeatable-flows-and-provenance/01-labs/lab-01/`. If you unzipped the workshop in Documents, type `cd Documents/data-workflows-workshop-main/day-02-repeatable-flows-and-provenance/01-labs/lab-01`. [New to the terminal?](../../../TOOLBOX_SETUP.md#what-is-a-terminal)

If you cannot run Docker, use the [guided walkthrough](../../walkthrough.md).

## Start and sign in

1. Run `docker compose up -d`.
2. Run `docker compose logs nifi`. When NiFi has started, find **Generated Username** and **Generated Password** in the log. If startup is still in progress, check again. Keep the credentials private and save them for later sessions. A container recreated with the same configuration volume may not print them again.
3. Open [https://localhost:8443/nifi/](https://localhost:8443/nifi/) and sign in. For this workshop container only, a browser warning about its self-signed certificate is expected. Confirm the address is exactly the local URL above before continuing through the browser's advanced options.

   ![The NiFi Log In page, with boxes for Username and Password and a Log in button.](images/sign-in.png)

4. Find the **processor tool** (1) in the toolbar, the empty **canvas** (2) and the **global menu** (3) in the upper right.

   ![NiFi after signing in, with an empty canvas. Labels mark the processor tool, the first icon in the toolbar; the canvas, the large grid; and the global menu, the three lines at the top right.](images/canvas.png)

The Compose file pins NiFi 2.13.0, publishes the HTTPS port only on loopback and stores the configuration in a named volume. The CSV inbox and destinations are separate folders under Lab 02. Keep the original examples under [shared assets](../../../shared_assets/datasets/README.md). You will copy them into the inbox in the next lab.

## Stop and resume

From this Lab 01 folder, use `docker compose stop` to pause and `docker compose start` to resume. `docker compose down` also keeps the configuration volume. Avoid `docker compose down -v`, which deletes that volume and the saved flow. Save an exported copy of your flow in Lab 03.

Next: [Lab 02](../lab-02/README.md).
