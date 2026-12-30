summary: Join a sidewalks dataset and a crossings dataset into one network you can route on, and measure the difference.
id: tdei-04-apply
categories: tdei, opensidewalks, routability
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 4: Apply

## Overview
Duration: 2:00

This is the main part of the workshop. You take your two datasets, sidewalks and crossings, that don't connect and join them into one network a routing app can use.

### What you'll do

- Add your two datasets and validate them
- See why they can't be routed on separately
- Join them with a TDEI union job
- Measure the difference

### New words in this module

| Word | What it means |
| --- | --- |
| **[Network]({{WIKI_URL}}/#quick-concepts)** | Lines that join end to end, so you can follow them from place to place |
| **Routable** | Connected well enough that an app can plan a route on it |
| **[Union]({{WIKI_URL}}/tdei/portal/user-manual/jobs/dataset-union/)** | A TDEI job that joins two datasets into one |
| **[Service]({{WIKI_URL}}/tdei/portal/user-manual/services/#overview)** | The section of your project group that you upload one kind of data into |

### What you need

- `sidewalks_osw.zip` and `crossings_osw.zip`, the two OSW files you made in Module 2
- The `data_generator` role in the workshop project group, which lets you upload. Module 0 explains this in **Check your project group and role**.

## Why separate datasets can't be routed on
Duration: 3:00

Many cities keep **sidewalks** and **crossings** in two separate datasets. A routing app finds a path by moving along lines that are **connected**. If a crossing doesn't join the sidewalk, the path stops at the curb.

A network you can plan a route on is called **routable**. More about how lines have to connect: [Network topologies]({{WIKI_URL}}/opensidewalks/schema/#network-topologies) on the TCAT Wiki.

So you can't plan a walking route, and you can't check whether an area works for someone using a wheelchair or a cane.

In this module you see that problem in your own two datasets, then fix it.

## Open the notebook in Colab
Duration: 3:00

<button>[Open the Apply notebook in Colab]({{COLAB_BASE}}/notebooks/04_apply.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. Paste the **Project Id** from your TDEI Portal Dashboard into `PROJECT_GROUP_ID`, inside quotation marks. It tells TDEI which team your code is working for.
3. Run the cells under **Setup**. If Colab asks for access to `TDEI_USERNAME` and `TDEI_PASSWORD`, select **Grant access**.

## Add your datasets to the notebook
Duration: 3:00

Each notebook starts empty, so it needs a copy of your files from Module 2: `sidewalks_osw.zip` and `crossings_osw.zip`.

1. Run the cell under **Add your datasets here**. It looks for them in your **TDEI Workshop** folder in Google Drive.
2. If Colab asks to connect to Google Drive, select **Connect to Google Drive** and allow access.
3. Check that it prints `Found` for each file, and that the saved date looks right. An old date means the files are from an earlier try.

If your files have other names, change `SIDEWALKS_ZIP` and `CROSSINGS_ZIP` in the cell first.

### If it says `Not found`

Add the files yourself. They should be in the **Downloads** folder on your computer.

1. Select the **folder icon** in the left sidebar. The **Files** panel opens.
2. Select the **upload icon** at the top of the panel, or drag your files onto the panel.
3. Choose both files, and wait until both names appear in the list.
4. Run the cell again. The names in the cell must match the list exactly.

Files you add this way are used first, even if Google Drive has files with the same names.

## Validate both datasets
Duration: 3:00

Always validate data before you use it, even if you did it before. A file may have changed, or you may have picked the wrong one.

Run the cell under **Validate both datasets**. When it prints `Both datasets are ready to use`, go to the next step.

If it stops with an error, it tells you which file has a problem and why. Go back to Module 2 to fix it, or ask a workshop helper. The upload and the union don't run until both files pass.

## See the gaps
Duration: 3:00

Run the cell to see sidewalks in purple and crossings in orange. Use the layer control at the top right to turn each one off and on.

With crossings turned off, every block is an island. The notebook counts these **separate pieces**. In a 1 km area of downtown Bellingham there are 71 pieces of sidewalk and 202 pieces of crossing.

On the map, the lines may look as if they touch. They still aren't connected, because each dataset has its own copy of the point where they meet.

## Get both datasets into TDEI
Duration: 7:00

The union job works on datasets that are already in TDEI. You uploaded the sidewalks in the portal in Module 2. This time you upload the crossings from code.

1. If you uploaded your sidewalks in Module 2, paste that dataset's ID into `SIDEWALKS_ID`, inside quotation marks. To find it, open **Datasets** in the portal and select the copy icon next to **Id**. If you didn't, leave it as `None`.
2. In the [TDEI Portal]({{PORTAL_URL}}), select **Services** and copy the ID of the workshop's OSW service. Where to find it: [Services]({{WIKI_URL}}/tdei/portal/user-manual/services/#overview) on the TCAT Wiki.
3. Paste it into `SERVICE_ID`, inside quotation marks, and run the cell. It tells TDEI where to put your data.
4. Run the next cell. It writes the metadata, uploads every dataset that has no ID yet, and finds the new dataset IDs.

This often takes about 3 minutes, but can take longer. If the workshop team gave you two dataset IDs, paste them into `SIDEWALKS_ID` and `CROSSINGS_ID` instead, and the upload is skipped.

API: `POST /osw/upload/{tdei_project_group_id}/{tdei_service_id}`. You send the OSW zip as `dataset` and its description as `metadata`, and get back a job ID.

**TODO (workshop team):**
- Upload the workshop area's sidewalks and crossings in advance, and list their dataset IDs here as a backup
- Confirm that `v0.3` is the right schema version for these files

## Run the union
Duration: 5:00

The **union** job combines two OSW datasets into one. Its settings say what to join:

| Setting | What it does |
| --- | --- |
| `snap` | Joins points from the two datasets that are at, or very near, the same spot |
| `dedup` | Removes lines that are in both datasets |
| `connect` | Adds short links across small gaps, for example from a crossing to a sidewalk |

The union only joins what you ask for. Without settings, it puts the two datasets side by side and joins nothing. The notebook uses TDEI's default rules, which work within half a meter.

Run the cell. It starts the job, waits for it to finish, and downloads the result as `combined_osw.zip`.

API: `POST /osw/union`. You send the two dataset IDs and the settings, and get back a job ID ([data services API docs]({{DATA_API_DOCS_URL}}))

More about this job: [Dataset Union]({{WIKI_URL}}/tdei/portal/user-manual/jobs/dataset-union/) on the TCAT Wiki. That page describes the form in the portal, so its settings differ from the ones here.

## See the combined network
Duration: 3:00

Run the cell. The largest connected piece is green, and anything still separate is red.

Follow the green line from block to block. You can now cross the street.

## Measure the improvement
Duration: 4:00

A map shows the change. Numbers prove it. The last table compares sidewalks alone, crossings alone and the combined network:

- **Separate pieces:** fewer is better. One piece means you can get from any line to any other.
- **Share in largest piece:** higher is better. This is how much of the network you can reach from one place.

**TODO (workshop team):** add a screenshot of the table from the workshop area.

### Real data is harder

If you used Option C in Module 1, both datasets come from OpenStreetMap, so most crossings end exactly where a sidewalk does. Data from two different sources rarely fits that well: lines are a little off, and some gaps are too wide to join automatically. You can change the distances and rules in `UNION_CONFIG` for that.

## Find gaps to fix by hand
Duration: 2:00

Run the cell. It does two things:

- **Lists gaps:** places where a separate line ends within 20 meters of the main network. Copy one location, for example `48.750000, -122.478000`. You fix it in Module 5.
- **Saves `combined_osw.zip`** to your computer. Check that it's in your **Downloads** folder.

If it says there are no small gaps left, that's fine. Module 5 has another change you can make.

## You're done
Duration: 1:00

**You built a routable network.** Sidewalks and crossings that couldn't be routed on are now one network that can.

### Close your Colab session

Each notebook uses its own session, and free Colab only lets you have a few at once. Before you open the next notebook, run the last code cell, **Close this session**, and type `yes`. It deletes the files in the session, so first check that `combined_osw.zip` is in your **Downloads** folder.

If Colab still says you have too many sessions, select **Runtime**, then **Manage sessions**, and end the ones you've finished with.

Some gaps can't be closed automatically. Next, in **Module 5: Workspaces**, you'll learn how to fix them by hand.
