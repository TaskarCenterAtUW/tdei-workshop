summary: Get sidewalks and crossings for an area, combine them into one network you can route on, and measure the difference.
id: tdei-04-apply
categories: tdei, opensidewalks, routability
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 4: Apply

## Overview
Duration: 2:00

This is the main part of the workshop. You combine separate sidewalks and crossings so a routing app can use them.

### What you'll do

- See why separate sidewalks and crossings can't be routed on
- Get sidewalks and crossings for one area
- Run the union job to combine them
- Compare the network before and after

### What you need

- Module 3 completed (you can search TDEI for datasets)

**TODO (workshop team):** this module is still being designed, especially how participants get sidewalks and crossings for an area.

## Why separate datasets can't be routed on
Duration: 3:00

Many cities publish **sidewalks** and **crossings** as two separate datasets. A routing app finds a path by moving along lines that are **connected**. When a crossing ends near a sidewalk but doesn't join it, the crossing leads nowhere.

So you can't plan a walking route, and you can't check whether an area is accessible for someone using a wheelchair or a cane.

## Get sidewalks and crossings for your area
Duration: 5:00

<button>[Open the Apply notebook in Colab]({{COLAB_BASE}}/notebooks/04_apply.ipynb)</button>

In the notebook's **Setup** section, paste the **Project Id** from your TDEI Portal Dashboard into `PROJECT_GROUP_ID`. TDEI needs it to show you the status of your jobs.

1. Choose a box around your area, as `BBOX` in the notebook.
2. Get the **sidewalks** inside that box.
3. Get the **crossings** inside the same box.

The **dataset bbox** job cuts out the part of a dataset that falls inside a box.

API: `POST /osw/dataset-bbox` ([data services API docs]({{DATA_API_DOCS_URL}}))

**TODO (workshop team):**
- Decide where the sidewalks and crossings come from (which datasets, or how they are prepared)
- Choose the area and its bounding box
- Test the dataset bbox job and note how long it takes

## See both on one map
Duration: 3:00

The notebook shows sidewalks and crossings as two layers. Zoom in where a crossing meets a sidewalk to see the gap.

**TODO (workshop team):** pick one corner to zoom to.

## What the union job does
Duration: 5:00

The **union** job combines two OSW datasets into one new dataset. Its settings control four things:

| Setting | What it does |
| --- | --- |
| `snap` | Joins nodes from the two datasets that are at, or very near, the same spot |
| `dedup` | Removes lines that appear in both datasets |
| `connect` | Adds short links between kinds of line, for example from a crossing to a sidewalk |
| `extensions` | Merges extra features, such as zones and points |

The union only joins what its settings ask for. Without settings it just puts the two datasets side by side, so the notebook gives you settings to use.

API: `POST /osw/union`

**TODO (workshop team):**
- Agree on the settings everyone uses, so results don't vary
- Test them on the workshop area and note how long the job takes

## Run the union
Duration: 5:00

The notebook submits the union job with your sidewalks and crossings and the agreed settings, waits for it to finish, and downloads the result.

## See the combined network
Duration: 3:00

The map now shows the combined network. Zoom back to the same corner: the crossing should now join the sidewalk.

**TODO (workshop team):** decide between one map with three layers or a separate before-and-after map.

## Measure the improvement
Duration: 5:00

A map shows the change. Numbers prove it. The notebook counts the separate pieces of each network, called **sub-networks**:

- Before: many small pieces that don't connect
- After: far fewer, larger pieces

Fewer pieces means more places you can walk between.

**TODO (workshop team):** decide whether TDEI should offer a sub-network job for this, or keep counting in the notebook.

## You're done
Duration: 1:00

**You built a routable network.** Sidewalks and crossings that couldn't be routed on are now one network that can.

A few gaps may remain where the data was too far apart to join. Next, in **Module 5: Workspaces**, you'll learn how to fix them by hand.
