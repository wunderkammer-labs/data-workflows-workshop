# Security and Data Handling

The practice collection is fictional, so you can upload and share it freely. Read this page before you use the workshop's steps on real records.

## Where your files go

| Tool | Where your data goes |
|---|---|
| OpenRefine | It stays on your computer |
| NiFi, as set up here | It stays on your computer. NiFi keeps its own copies and a history of each file |
| Jupyter and Streamlit, run locally | It stays on your computer |
| Google Colab | Your files are uploaded to Google's computers |
| Zenodo Sandbox | Your files are uploaded to a public test site |
| Zenodo | Your files are uploaded, and published records are public |

## Before you use Colab

- Check that your organization allows it. If not, or if you are unsure, run the notebooks [on your own computer](TOOLBOX_SETUP.md#python-and-colab).
- Leave out columns the check does not need, such as donor names or contact details.
- Results are saved inside the notebook. If a cell displays records, [anyone you share the notebook with can see them](https://research.google.com/colaboratory/faq.html). Clear the results first, with **Edit**, then **Clear all outputs**.
- Do not paste real records into Colab's AI features. Google says it collects what you enter there, and that human reviewers may read it.
- When you finish, choose **Runtime**, then **Disconnect and delete runtime**. This removes the uploaded files. Results saved in the notebook stay.

## Before you use Zenodo

- Use the Sandbox only for practice files. Never put real or sensitive records there.
- On the real site, a record's description is [always public](https://help.zenodo.org/docs/deposit/manage-files/), even when its files are restricted. Keep private details out of the title, description and creator names.
- You can delete your own record [within 30 days](https://help.zenodo.org/docs/deposit/manage-records/), but a page with its citation remains. After that, deletion is only for justified cases, such as exposed personal data. Other people may already have copies.

## Check real records first

- **Personal information:** names of living people, addresses, contact details, health or financial information, and donor correspondence. Look in free-text fields such as descriptions and notes too.
- **Sensitive places:** exact locations of archaeological sites, sacred places or protected species.
- **Community knowledge:** material that a community restricts, or has not agreed to share. An open license is not enough. Ask the community. The [CARE Principles](https://www.gida-global.org/careprinciples) are a good starting point.
- **Agreements:** donor conditions, partner agreements and your organization's policies.

If you need to remove something, work on a copy. In the package's notes, say what kind of information you removed and why, without repeating it.

In OpenRefine, facets are a quick way to look through a column for values that should not be there. The Day 2 and Day 3 checks will not find private information. They only test the rules they were given.

## If something goes wrong

1. **Stop sharing.** Restrict the file or remove the link.
2. **Tell the right person** in your organization straight away. There may be legal deadlines for reporting exposed personal information.
3. **Look for copies.** Check shared folders, notebook results, NiFi's folders, old ZIPs and Git history. Deleting a file from a Git repository does not remove it from the history.
4. **On Zenodo,** delete the record if you are within 30 days, or [contact support](https://support.zenodo.org/).
5. **Fix the source,** then build and check a new package.

If rights are unclear, do not publish until someone with authority has decided.
