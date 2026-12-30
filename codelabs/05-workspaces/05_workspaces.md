summary: Fix your combined network by hand in TDEI Workspaces, and send it back to TDEI as a new dataset.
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
- Create a workspace from your combined network
- Fix a gap, or add a detail, in the Rapid editor
- Send your changes back to TDEI as a new dataset

### New words in this module

| Word | What it means |
| --- | --- |
| **[Workspace]({{WIKI_URL}}/workspaces/)** | Your own copy of a dataset that you can edit in the browser |
| **[Rapid]({{WIKI_URL}}/rapid/)** | The map editor inside TDEI Workspaces |
| **Gap** | A place where two paths should meet but their lines aren't joined. A route can't continue across it |
| **[Changeset]({{WIKI_URL}}/workspaces/user-manual/review/#understand-the-review-list)** | A group of edits you save together, with a short comment that says what you changed |
| **[Export]({{WIKI_URL}}/workspaces/user-manual/export/)** | Send your edited copy back to TDEI as a new dataset, or save it as a file |
| **[Project group]({{WIKI_URL}}/tdei/portal/user-manual/project-groups/#overview)** | Your team's own space in TDEI, from Module 0 |
| **[Service]({{WIKI_URL}}/tdei/portal/user-manual/services/#overview)** | A section of a project group for one kind of data, such as sidewalks |

### What you need

- A TDEI account (Module 0)
- `combined_osw.zip`, the file you made in Module 4
- The location of a gap, from the last part of Module 4

If you didn't finish Module 4, use `sidewalks_osw.zip` from Module 2 instead.

This module happens in the browser. There is no notebook.

## What is a workspace
Duration: 3:00

A **workspace** is a copy of a dataset that you can edit in the browser. Creating one doesn't change the original, so you can't break anything.

1. **Create:** you make a workspace from a file or from a dataset in TDEI.
2. **Edit:** you change the map in **Rapid**. Your changes are saved in the workspace.
3. **Export:** you send the result to TDEI. It becomes a new dataset, and the original stays as it was.

People in your project group can open the workspace too, so a team can work on the same map.

More about both: [Workspaces]({{WIKI_URL}}/workspaces/) on the TCAT Wiki.

## Open TDEI Workspaces
Duration: 2:00

<button>[Open TDEI Workspaces](https://workspaces.sidewalks.washington.edu/)</button>

1. Select **TDEI Login**.
2. Sign in with your TDEI account. If you're already signed in to the TDEI Portal, you may not be asked again.
3. Select **Go to Dashboard**. The dashboard lists the workspaces in your project group.

Help with signing in: [Getting started]({{WIKI_URL}}/workspaces/user-manual/getting-started/#open-workspaces) on the TCAT Wiki.

**TODO (workshop team):** add a screenshot of the Workspaces home page.

## Create a workspace
Duration: 5:00

1. Select **Create Workspace** at the top of the page.
2. Under **From File**, select **Create From File**.
3. Fill in the form:

| Field | What to enter |
| --- | --- |
| **Workspace Title** | A name you'll recognize, for example `Workshop network` and your initials. Everyone in your project group sees it |
| **Project Group** | The same project group you used in the other modules |
| **Dataset Type** | **OpenSidewalks**, the format your file is in. It's called OSW for short |
| **Dataset File** | Select **Browse...** and choose `combined_osw.zip` |

4. Select **Create Workspace**. When you see **Workspace creation initiated**, select **Go to Dashboard**.
5. Your workspace shows **Setting up...** while its data loads. Select **Refresh workspace status** until it shows **Ready**. This takes from a few seconds to several minutes.

If it shows **Setup failed**, select the status to see why.

You can also start from a dataset that is already in TDEI. Every way to do it: [Create a workspace]({{WIKI_URL}}/workspaces/user-manual/create/) on the TCAT Wiki.

**TODO (workshop team):** add screenshots of the form and of a workspace that is ready.

## Fix a gap
Duration: 8:00

At a gap, a route planner thinks the path ends, even if the lines look close on the map. Joining them lets people be routed across.

If Module 4 found no gaps, go to the next step, **Add a detail**.

1. On the dashboard, select your workspace, then **Rapid Editor**. The map opens with your data.
2. Find your gap: paste the location from Module 4 into the search box, and select the result.
3. Look at the aerial photo. Is there really a path between the two lines? If there isn't, the gap is correct. Leave it and try another location.
4. Select the line that stops short. Its points appear as small circles.
5. Drag the last point onto the line it should join, until the two snap together.

If your gap is `0.0 m`, the lines touch but aren't joined. Drag the point away a little, then drop it back on the line.

A larger white circle at the end of a line means it isn't connected to anything. After you join it, the circle turns small and gray.

Made a mistake? Select **Undo** at the top.

**TODO (workshop team):** run these steps in Workspaces with the workshop data, and add screenshots.

## Add a detail
Duration: 4:00

Details help people choose a route they can use. A wheelchair user, for example, needs to know what a sidewalk is made of.

1. In Rapid, select a sidewalk line. The panel next to the map shows what is known about it.
2. Find **Surface**, or add it if it isn't there.
3. Choose what the sidewalk is made of, for example **concrete**.

Only add what you can see in the photo or know from being there. If you're not sure, leave it empty. Wrong details can send someone to a path they can't use.

What else can be recorded about a sidewalk: [Core Edges in OSW]({{WIKI_URL}}/opensidewalks/schema/core-edges-in-osw/) on the TCAT Wiki.

## Save your changes
Duration: 3:00

1. In Rapid, select **Save**.
2. Write a short comment that says what you changed, for example `Connected a crossing to the sidewalk`.
3. Select **Upload**.

This saves your edits to your workspace as a **changeset**.

The editor was made for OpenStreetMap, so it may say your changes go there. In Workspaces they don't: they stay in your workspace.

To see your change, go back to the dashboard, open **More workspace actions** and select **Review**. More about this page: [Workspace review]({{WIKI_URL}}/workspaces/user-manual/review/) on the TCAT Wiki.

## Send your changes to TDEI
Duration: 4:00

Your edits are only in the workspace so far. **Export** sends them to TDEI as a new dataset. The datasets you uploaded before don't change.

1. On the dashboard, select your workspace.
2. Open **More workspace actions** and select **Export**.
3. Under **Upload to TDEI**, select **Start**.
4. Check the **Dataset Name** and **Project Group**, and choose the workshop's **Service** for sidewalk data. It's the one you used in Module 2.
5. In **Dataset Version**, enter a number, for example `1.0`.
6. Leave the other options off, and select **Upload**. Keep the page open until it finishes.
7. In the [TDEI Portal]({{PORTAL_URL}}), open **Jobs** to follow the upload. When it's done, your new dataset appears under **Datasets**.

If it says you don't have permission, your account needs the data generator [role]({{WIKI_URL}}/tdei/#roles), which lets you upload data. Ask a workshop helper.

Only want a copy for yourself? Under **Download**, select **Start Preparing File for Download**, then **Save**.

More about both: [Export a workspace]({{WIKI_URL}}/workspaces/user-manual/export/) on the TCAT Wiki.

## You finished the workshop
Duration: 3:00

**Congratulations! You're now part of the community making walking routes work for everyone.**

You:

- Created a TDEI account and connected from code
- Prepared, validated and uploaded OSW data
- Found datasets and checked their quality
- Combined sidewalks and crossings into one routable network
- Improved the network by hand in a workspace, and sent it back to TDEI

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
