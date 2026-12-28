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

- Module 0 completed (TDEI account and login saved in Colab Secrets)
- The Select notebook, which you open in Google Colab in the next step

## Open the notebook in Colab
Duration: 2:00

You do the hands-on part of this module in a Google Colab notebook. Keep it open next to this page.

<button>[Open the Select notebook in Colab]({{COLAB_BASE}}/notebooks/01_select.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. Run the cells under **Setup** (select a cell and press **Shift+Enter**).
3. If Colab asks for access to `TDEI_USERNAME` and `TDEI_PASSWORD`, select **Grant access**.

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
Duration: 8:00

You get streets, sidewalks and crossings from OpenStreetMap with **Overpass**, a service that answers queries about OSM data. First you look at an area in the browser, then you download it.

Keep the area small, about 1 km across, so the jobs in later modules finish quickly.

### Look at an area in Overpass Turbo

1. Open [Overpass Turbo](https://overpass-turbo.eu/) and move the map to your area. Zoom in until you see a few blocks.
2. Replace the query on the left with this one:

```
[out:xml][timeout:60];
(
  way["highway"~"^(footway|path|pedestrian|steps|living_street|residential|service|unclassified|tertiary|secondary|primary)$"]({{bbox}});
  node["kerb"]({{bbox}});
);
(._;>;);
out meta;
```

3. Select **Run**. The streets and footpaths appear on the map.

Check that sidewalks are drawn as their own lines next to the streets. Many places don't have them in OSM yet. If yours doesn't, try another area.

### Download it in the notebook

The notebook runs the same query for you.

1. Find your area on [OpenStreetMap](https://www.openstreetmap.org/). The address bar ends with the zoom, latitude and longitude, for example `#map=17/48.7500/-122.4780`.
2. In the notebook, set `OPTION = "C"`.
3. Put the latitude and longitude in `AREA_CENTER`, for example `(48.7500, -122.4780)`.
4. Run the cell. It saves `my_area.osm`, tells you how many sidewalks and crossings it found, and downloads a copy to your computer. You need that copy in Module 2.

### Or download it from Overpass Turbo

If the notebook download doesn't work, select **Export** in Overpass Turbo and download the **raw OSM data**. Rename the file to `my_area.osm`, upload it in Colab's **Files** panel, and leave `AREA_CENTER = None`.

**TODO (workshop team):** add a screenshot of Overpass Turbo with the results.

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
