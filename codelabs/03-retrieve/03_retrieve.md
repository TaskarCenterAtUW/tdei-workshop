summary: Search TDEI for datasets, compare versions, and generate a quality report to decide which dataset to use.
id: tdei-03-retrieve
categories: tdei, opensidewalks
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 3: Retrieve

## Overview
Duration: 2:00

TDEI holds data from many places. In this module you learn to find datasets and check how good they are.

### What you'll do

- Search by name, by dataset ID and by area
- Compare versions and metadata
- Generate a quality report for a dataset and read it

### New words in this module

| Word | What it means |
| --- | --- |
| **Released** | Published, so everyone who uses TDEI can see it |
| **Version** | One edition of a dataset. A newer version usually has fixes or newer data |
| **Bounding box (`bbox`)** | A rectangle on the map, used to search one area |
| **[Quality report]({{WIKI_URL}}/tdei/portal/user-manual/jobs/quality-report/)** | A check TDEI runs to show how complete and useful a dataset is |
| **[Point of interest (POI)]({{WIKI_URL}}/#quick-concepts)** | A place people want to get to, such as a bus stop or a clinic |

### What you need

- Module 0 completed (TDEI account and login saved in Colab Secrets)
- Optional: the dataset you uploaded in Module 2

## Search for datasets
Duration: 5:00

<button>[Open the Retrieve notebook in Colab]({{COLAB_BASE}}/notebooks/03_retrieve.ipynb)</button>

In the notebook's **Setup** section, paste the **Project Id** from your TDEI Portal Dashboard into `PROJECT_GROUP_ID`. It's the code for your project group, your team's space in TDEI. TDEI needs it to show you the status of your jobs.

You can search in several ways. Text searches match part of a value, so `seattle` also finds `Seattle Sidewalks 2024`.

| Search by | Parameter | Example |
| --- | --- | --- |
| Name | `name` | `sidewalks` |
| Dataset ID | `tdei_dataset_id` | the ID from your upload |
| Area | `bbox` | a box around your city |
| Data type | `data_type` | `osw` |

You see every **released** dataset, plus pre-release datasets in your own project group.

You can search in the portal too: see [Filtering datasets]({{WIKI_URL}}/tdei/portal/user-manual/datasets/#filtering-datasets) on the TCAT Wiki.

API: `GET /datasets` ([data services API docs]({{DATA_API_DOCS_URL}}))

To search an area, set `CITY_BBOX` to its west, south, east and north edges, in that order. For example, `[-122.52, 48.71, -122.44, 48.78]` covers Bellingham.

**TODO (workshop team):** add a bounding box for the workshop city.

## Pick the right version
Duration: 3:00

A dataset can have several **versions**. Usually the latest one is the best, but check its metadata first:

- `version`: which version this is
- `collection_date`: when the data was collected
- `last_updated`: when the dataset last changed
- `status`: pre-release or released

**TODO (workshop team):** find a dataset with more than one version to use as an example.

## Generate a quality report
Duration: 5:00

The **quality report** job checks a dataset and summarizes how complete and usable it is. It can also look at how well the network reaches places people need to get to, such as transit stops, healthcare and schools. These places are called points of interest (POIs).

1. Choose a dataset ID from your search.
2. Choose the kinds of places to include, or leave the list empty to include all of them.
3. Submit the job and wait for it to finish.

You can run one quality report at a time. It has many steps, and the portal shows how far it has got: see [Tracking progress]({{WIKI_URL}}/tdei/portal/user-manual/jobs/quality-report/#tracking-progress) on the TCAT Wiki.

API: `POST /osw/quality-report/{tdei_dataset_id}`, with optional `poi_types` such as `transit`, `healthcare` and `education`

**TODO (workshop team):**
- Run the report on a workshop dataset and note how long it takes
- Confirm how to download the finished report

## Read the quality report
Duration: 5:00

Use the report to decide whether a dataset is good enough for what you need.

**TODO (workshop team):**
- Explain the main sections of the report, with a screenshot
- Give one example of choosing between two datasets based on their reports

## You're done
Duration: 1:00

**You found the right data.** You can now search TDEI and judge which dataset to trust.

### Close your Colab session

Each notebook uses its own session, and free Colab only lets you have a few at once. Before you open the next notebook, run the last code cell, **Close this session**, and type `yes`.

If Colab still says you have too many sessions, select **Runtime**, then **Manage sessions**, and end the ones you've finished with.

Next, in **Module 4: Apply**, you'll use your sidewalks and crossings datasets, and join them into one network you can route on.
