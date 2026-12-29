summary: Get to know TDEI Workspaces and make mapping changes to a dataset in the browser.
id: tdei-05-workspaces
categories: tdei, opensidewalks, workspaces
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 5: Workspaces

## Overview
Duration: 2:00

Automatic tools get you most of the way. People close the last gaps. In this module you learn to make mapping changes yourself, in the browser.

### What you'll do

- Learn what a workspace is
- Create a workspace from a dataset
- Make a mapping change with the Rapid editor
- Save your changes

### New words in this module

| Word | What it means |
| --- | --- |
| **[Workspace]({{WIKI_URL}}/workspaces/)** | Your own copy of a dataset that you can edit in the browser |
| **[Rapid]({{WIKI_URL}}/rapid/)** | The map editor inside TDEI Workspaces |
| **[Export]({{WIKI_URL}}/workspaces/user-manual/export/)** | Send your edited copy back to TDEI as a new dataset, or save it as a file |

### What you need

- A TDEI account (Module 0)
- A dataset to edit, for example the combined network from Module 4

This module happens in the browser. There is no notebook.

## What is a workspace
Duration: 3:00

A **workspace** is a copy of a dataset you can edit in the browser. Your changes stay in the workspace until you save them back, so you can't break the original dataset.

Workspaces use **Rapid**, an open source map editor.

More about both: [Workspaces]({{WIKI_URL}}/workspaces/) on the TCAT Wiki.

**TODO (workshop team):** add a short explanation of how workspaces fit with TDEI datasets, with a diagram or screenshot.

## Open TDEI Workspaces
Duration: 3:00

1. Open TDEI Workspaces.
2. Sign in with your TDEI account.

The link and sign-in steps: [Open Workspaces]({{WIKI_URL}}/workspaces/user-manual/getting-started/#open-workspaces) on the TCAT Wiki.

**TODO (workshop team):**
- Add the Workspaces link
- Add a screenshot of the Workspaces home page

## Create a workspace
Duration: 5:00

1. Create a new workspace.
2. Choose the dataset to work on.
3. Open the workspace in the editor.

Every step: [Create a workspace from TDEI]({{WIKI_URL}}/workspaces/user-manual/create/#create-a-workspace-from-tdei) on the TCAT Wiki.

**TODO (workshop team):** write the exact steps and add screenshots.

## Make a mapping change
Duration: 10:00

Fix a gap where a crossing should join a sidewalk:

1. Go to the gap. **TODO (workshop team):** give the location of a known gap.
2. Select the end of the line that stops short.
3. Drag it onto the line it should join, until they connect.

Other changes you can try:

- Add a missing crossing
- Add details, such as a sidewalk's surface or width

**TODO (workshop team):** check these steps in Rapid and add screenshots.

## Save your changes
Duration: 3:00

When you're done editing, you can **export** the workspace: upload it to TDEI as a new dataset, or download it as a file. The steps: [Export a workspace]({{WIKI_URL}}/workspaces/user-manual/export/) on the TCAT Wiki.

**TODO (workshop team):** explain how to save the changes and how they get back into TDEI as a new version of the dataset.

## You finished the workshop
Duration: 3:00

**Congratulations! You're now part of the community making walking routes work for everyone.**

You:

- Created a TDEI account and connected from code
- Prepared, validated and uploaded OSW data
- Found datasets and checked their quality
- Combined sidewalks and crossings into one routable network
- Made mapping changes in a workspace

### Your certificate

The workshop team checks who finished and sends each person a certificate of completion. Tell a workshop helper how you want your name to appear on it.

Each certificate has its own ID. Anyone can check that it is real on the [certificate verification page](../verify.html).

### Remove your password from Colab

If you saved your login in Colab, open **Secrets** in any notebook and delete `TDEI_USERNAME` and `TDEI_PASSWORD`. Keep them if you plan to use the notebooks again.

### Learn more

- [TDEI user management API docs]({{USER_API_DOCS_URL}})
- [TDEI data services API docs]({{DATA_API_DOCS_URL}})
- [OpenSidewalks schema](https://github.com/OpenSidewalks/OpenSidewalks-Schema)
- [TCAT Wiki]({{WIKI_URL}}/)

**TODO (workshop team):**
- Decide what counts as finishing, for example completed convert, validate and upload jobs
- Decide how certificates are sent
- For the future self-paced version, decide how to check completion without a live team
