summary: Split an area into sidewalks and crossings, join them into one network you can route on, and measure the difference.
id: tdei-04-apply
categories: tdei, opensidewalks, routability
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 4: Apply

## Overview
Duration: 2:00

This is the main part of the workshop. You take sidewalks and crossings that don't connect and join them into one network a routing app can use.

### What you'll do

- Split your area into sidewalks and crossings
- See why they can't be routed on separately
- Join them with a TDEI union job
- Measure the difference

### What you need

- `my_area_osw.zip`, the OSW file you made in Module 2
- The `data_generator` role in the workshop project group

## Why separate datasets can't be routed on
Duration: 3:00

Many cities keep **sidewalks** and **crossings** in two separate datasets. A routing app finds a path by moving along lines that are **connected**. If a crossing doesn't join the sidewalk, the path stops at the curb.

So you can't plan a walking route, and you can't check whether an area works for someone using a wheelchair or a cane.

In this module you recreate that problem with your own data, then fix it.

## Open the notebook in Colab
Duration: 3:00

<button>[Open the Apply notebook in Colab]({{COLAB_BASE}}/notebooks/04_apply.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. Paste the **Project Id** from your TDEI Portal Dashboard into `PROJECT_GROUP_ID`, inside quotation marks.
3. Run the cells under **Setup**. If Colab asks for access to `TDEI_USERNAME` and `TDEI_PASSWORD`, select **Grant access**.
4. Open the **Files** panel on the left and upload `my_area_osw.zip`.

## Split your data into sidewalks and crossings
Duration: 3:00

OSW labels every line, so you can pick out each kind by its tags:

| Kind | Tags |
| --- | --- |
| Sidewalk | `highway=footway` and `footway=sidewalk` |
| Crossing | `highway=footway` and `footway=crossing` |

Run the cell. It makes two new OSW files, `sidewalks.zip` and `crossings.zip`.

If it finds no sidewalks or no crossings, your area doesn't have them as separate lines. Go back to Module 1 and pick another area.

## See the gaps
Duration: 3:00

Run the cell to see sidewalks in purple and crossings in orange. Use the layer control at the top right to turn each one off and on.

With crossings turned off, every block is an island. The notebook counts these **separate pieces**. In a 1 km area of downtown Bellingham there are 71 pieces of sidewalk and 202 pieces of crossing.

On the map, the lines may look as if they touch. They still aren't connected, because each dataset has its own copy of the point where they meet.

## Upload both parts to TDEI
Duration: 7:00

The union job works on datasets that are already in TDEI, so both parts need to be uploaded. In Module 2 you did this in the portal. This time you do it from code.

1. In the [TDEI Portal]({{PORTAL_URL}}), select **Services** and copy the ID of the workshop's OSW service.
2. Paste it into `SERVICE_ID` and run the cell.
3. Run the next cell. It writes the metadata, uploads both files at the same time, and finds their new dataset IDs.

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

Your two parts came from the same map, so they fit together exactly. Data from two different sources rarely does: lines are a little off, and some gaps are too wide to join automatically. You can change the distances and rules in `UNION_CONFIG` for that.

## You're done
Duration: 1:00

**You built a routable network.** Sidewalks and crossings that couldn't be routed on are now one network that can.

Some gaps can't be closed automatically. Next, in **Module 5: Workspaces**, you'll learn how to fix them by hand.
