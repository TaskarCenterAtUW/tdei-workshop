summary: Choose the data you will work with: bring your own, explore one of ours, or pick an area from OpenStreetMap.
id: tdei-01-select
categories: tdei, opensidewalks
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 1: Select

## Overview
Duration: 2:00

In this module you get the data you'll work with in the next modules: **two separate datasets** for the same area, one with sidewalks and one with crossings. That is how many cities keep their data.

### What you'll do

- Pick one of three options
- Get a sidewalks dataset and a crossings dataset
- Look at both on a map

### New words in this module

| Word | What it means |
| --- | --- |
| **OpenStreetMap (OSM)** | A free map of the world that anyone can edit |
| **[OpenSidewalks (OSW)]({{WIKI_URL}}/opensidewalks/)** | The format TDEI uses for sidewalks, crossings and other walking paths |
| **Dataset** | One set of map data, such as the sidewalks in your area |
| **Latitude and longitude** | Two numbers that mark a place on Earth, such as `48.7500, -122.4780` for downtown Bellingham, Washington |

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

Everyone ends this module with a sidewalks file and a crossings file for one small area, about 1 km across. How you get it depends on what you bring.

| Option | Choose it if | What you do |
| --- | --- | --- |
| A. Bring your own datasets | You have your own sidewalks and crossings data | Add your two files to the notebook |
| B. Explore ours | You want to start straight away | Use two datasets the workshop team prepared |
| C. Pick an area from OSM | You have a place in mind, but no data | Get sidewalks and crossings for it from OpenStreetMap (OSM) |

If you're not sure, choose **B**. You can try the others after the workshop.

## Option A: Bring your own datasets
Duration: 5:00

You need two files for the same area: one with sidewalks and one with crossings.

### Check your file type

| Your files are | What to do |
| --- | --- |
| OSM (`.osm`, `.pbf` or `.xml`) | Ready to use |
| OpenSidewalks (`.zip`) | Ready to use |
| Anything else, such as a shapefile, GeoJSON or a spreadsheet | They need converting first. Ask a workshop helper, or see [Core Edges in OSW]({{WIKI_URL}}/opensidewalks/schema/core-edges-in-osw/) on the TCAT Wiki |

If the workshop team prepared your files and sent you links, download both files to your computer first.

### Add your files to the notebook

1. In the notebook, set `OPTION = "A"` and run the cell.
2. Select the **folder icon** in the left sidebar. The **Files** panel opens.
3. Select the **upload icon** at the top of the panel, or drag your files onto the panel.
4. Choose both files, and wait until both names appear in the list.
5. In the cell under **Option A**, change `SIDEWALKS_FILE` and `CROSSINGS_FILE` to your file names. They must match the list exactly.
6. Run the cell. It prints `Found` for each file.

The cell also saves your files in a **TDEI Workshop** folder in your Google Drive, so Module 2 can find them. If Colab asks to connect to Google Drive, select **Connect to Google Drive** and allow access. The workshop code only uses the **TDEI Workshop** folder, but Google's permission covers your whole Drive. If you'd rather not allow it, select **No thanks** and use the copies in your **Downloads** folder.

In Module 2, use the same two file names.

**TODO (workshop team):** how and by when participants send data that needs converting, and where the prepared copies are shared.

## Option B: Explore ours
Duration: 2:00

The workshop team prepared datasets you can use without bringing anything.

1. In the notebook, set `OPTION = "B"` and run the cell.
2. Run the cell under **Option B**. It downloads both datasets and saves them in a **TDEI Workshop** folder in your Google Drive, where Module 2 finds them. If Colab asks to connect to Google Drive, select **Connect to Google Drive** and allow access. It also downloads a spare copy of each to your computer.

**TODO (workshop team):**
- Choose the areas (candidates: Bellingham; see the OpenSidewalks datasets investigation)
- For each area, prepare two files, one with sidewalks and one with crossings, and save them in the repository's `data/` folder
- List them here with the city, area and source

## Option C: Pick an area from OSM
Duration: 8:00

**OpenStreetMap (OSM)** is a free map of the world that anyone can edit. You get sidewalks and crossings from it with **Overpass**, a service that answers queries about OSM data. First you look at an area in the browser, then you download it.

Keep the area small, about 1 km across, so the jobs in later modules finish quickly.

### Look at an area in Overpass Turbo

1. Open [Overpass Turbo](https://overpass-turbo.eu/) and move the map to your area. Zoom in until you see a few blocks.
2. Replace the query on the left with this one:

```
[out:xml][timeout:60];
way["highway"="footway"]["footway"~"^(sidewalk|crossing)$"]({{bbox}});
(._;>;);
out meta;
```

3. Select **Run**. The sidewalks and crossings appear on the map.

Check that you see both: sidewalks along the streets, and crossings across them. Many places don't have them in OSM yet. If yours doesn't, try another area.

How sidewalks and crossings are mapped in OSM: [OpenSidewalks in OpenStreetMap]({{WIKI_URL}}/opensidewalks/schema/osw-in-osm/) on the TCAT Wiki.

### Download it in the notebook

The notebook asks for sidewalks and crossings separately, and saves two datasets.

1. Find your area on [OpenStreetMap](https://www.openstreetmap.org/). The address bar ends with the zoom, latitude and longitude, for example `#map=17/48.7500/-122.4780`.
2. In the notebook, set `OPTION = "C"`.
3. Put the latitude and longitude in `AREA_CENTER`, for example `(48.7500, -122.4780)`.
4. Run the cell. It saves `sidewalks.osm` and `crossings.osm`, and tells you how many lines are in each.
5. If Colab asks to connect to Google Drive, select **Connect to Google Drive** and allow access. The cell saves both files in a **TDEI Workshop** folder there, and Module 2 finds them.
6. If your browser asks whether to allow several downloads, select **Allow**. These are spare copies.

The workshop code only uses the **TDEI Workshop** folder, but Google's permission covers your whole Drive. If you'd rather not allow it, select **No thanks** and use the copies in your **Downloads** folder.

### Or download it from Overpass Turbo

If the notebook download doesn't work, get the two files yourself:

1. In the query above, change `"^(sidewalk|crossing)$"` to `"^sidewalk$"` and select **Run**.
2. Select **Export** and download the **raw OSM data**. Rename the file to `sidewalks.osm`.
3. Do the same with `"^crossing$"`, and name that file `crossings.osm`.
4. In the notebook, set `OPTION = "A"` and follow **Option A** to add the two files.

**TODO (workshop team):** add a screenshot of Overpass Turbo with the results.

## Look at your data on a map
Duration: 5:00

Back in the notebook:

1. Run the cell under **Choose your option**, then the cell for your option. You can skip the other two options.
2. Run the cell under **Look at your data on a map**. It shows both datasets: sidewalks in purple and crossings in orange.

Use the layer control at the top right to turn each one off and on. They're two separate datasets, even though they share a map. Zoom in to a corner and see where they meet.

When your data is converted to **OpenSidewalks (OSW)** in the next module, the map will look the same. OSW is a different format for the same data.

What OSW is and why it exists: [OpenSidewalks]({{WIKI_URL}}/opensidewalks/) on the TCAT Wiki.

**TODO (workshop team):** add a screenshot of the map.

## You're done
Duration: 1:00

**You picked your data.** You now have two datasets, `sidewalks.osm` and `crossings.osm`, or your own two files.

### Close your Colab session

Each notebook uses its own session, and free Colab only lets you have a few at once. Before you open the next notebook, run the last code cell, **Close this session**, and type `yes`. It deletes the files in the session, so first check that you saw `Saved to Google Drive`, or that both files are in your **Downloads** folder.

If Colab still says you have too many sessions, select **Runtime**, then **Manage sessions**, and end the ones you've finished with.

Next, in **Module 2: Prepare**, you'll convert both datasets to OSW and check that they're valid.
