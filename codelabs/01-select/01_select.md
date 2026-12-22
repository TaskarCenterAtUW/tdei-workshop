summary: Choose the data you will work with: bring your own, explore one of ours, or pick an area from OpenStreetMap.
id: tdei-01-select
categories: tdei, opensidewalks
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 1: Select

## Overview
Duration: 2:00

In this module you choose the data you will work with in the next modules.

### What you'll do

- Pick one of three options
- Get the data for your option
- Look at the data on a map

### What you need

- Module 0 completed (TDEI account and API key in Colab Secrets)
- The Select notebook, which you open in Google Colab in the next step

## Open the notebook in Colab
Duration: 2:00

You do the hands-on part of this module in a Google Colab notebook. Keep it open next to this page.

<button>[Open the Select notebook in Colab]({{COLAB_BASE}}/notebooks/01_select.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. Run the cells under **Setup** (select a cell and press **Shift+Enter**).
3. If Colab asks for access to `TDEI_API_KEY`, select **Grant access**.

You should see `Connected to TDEI production`. All three options in the next steps use this same notebook.

## Choose your option
Duration: 3:00

Everyone ends this module with a dataset for one area. How you get it depends on what you bring.

| Option | Choose it if | What you do |
| --- | --- | --- |
| A. Bring your own dataset | You have your own sidewalk or pedestrian data | Use the copy the workshop team prepared from your files |
| B. Explore one of ours | You want to start straight away | Use a dataset the workshop team prepared |
| C. Pick an area from OSM | You have a place in mind, but no data | Get pedestrian data for it from OpenStreetMap (OSM) |

If you're not sure, choose **B**. You can try the others after the workshop.

## Option A: Bring your own dataset
Duration: 3:00

Before the workshop, you sent your data to the workshop team. They prepared a copy you can use in the next modules and shared it back with you.

1. Find the link the workshop team sent you.
2. In the notebook, set `OPTION = "A"` and paste the link into `MY_DATA_URL`.

**TODO (workshop team):**
- How and by when participants send their data
- Where the prepared copies are shared

## Option B: Explore one of ours
Duration: 2:00

The workshop team prepared datasets you can use without bringing anything.

1. In the notebook, set `OPTION = "B"`.
2. Under **Option B**, choose a dataset from the list.

**TODO (workshop team):**
- Choose the city (candidates: Bellingham; see the OpenSidewalks datasets investigation)
- Prepare each dataset in both OSM and OSW format, and save them in the repository's `data/` folder
- List them here with the city, area and source

## Option C: Pick an area from OSM
Duration: 5:00

1. Find your area on a map and draw a box around it.
2. Download the pedestrian data (sidewalks, crossings and footpaths) from OpenStreetMap for that box.
3. In the notebook, set `OPTION = "C"` and put the file link in `AREA_DATA_URL`.

Keep the area small, about a few neighborhoods, so the jobs in later modules finish quickly.

**TODO (workshop team):**
- Choose and test the OSM extraction tool (slice.openstreetmap.us was not working when last checked)
- Add a screenshot of the tool

## Look at your data on a map
Duration: 5:00

Back in the notebook:

1. Run every cell from **Choose your option** down, in order. Run the cells for the other two options too; they won't change your choice.
2. The cell under **Look at your data on a map** shows your data.

Zoom in and look at what is there: sidewalks, crossings, footpaths and roads.

When your data is converted to **OpenSidewalks (OSW)** in the next module, the map will look the same. OSW is a different format for the same data.

**TODO (workshop team):** add a screenshot of the map.

## You're done
Duration: 1:00

**You picked your data.** You now have the data you'll work with in the next modules.

Next, in **Module 2: Prepare**, you'll convert your data to OSW, check it and upload it to TDEI.
