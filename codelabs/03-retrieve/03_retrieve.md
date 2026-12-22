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

- See how much data TDEI has
- Search by name, by dataset ID and by area
- Compare versions and metadata
- Generate a quality report for a dataset and read it

### What you need

- Module 0 completed (TDEI account and API key in Colab Secrets)
- Optional: the dataset you uploaded in Module 2

## See how much data TDEI has
Duration: 2:00

<button>[Open the Retrieve notebook in Colab]({{COLAB_BASE}}/notebooks/03_retrieve.ipynb)</button>

The first cells ask TDEI for an overview of the data it holds.

API: `GET /data-metrics` ([data services API docs]({{DATA_API_DOCS_URL}}))

**TODO (workshop team):** confirm what `/data-metrics` returns and which numbers are worth showing.

## Search for datasets
Duration: 5:00

You can search in several ways. Text searches match part of a value, so `seattle` also finds `Seattle Sidewalks 2024`.

| Search by | Parameter | Example |
| --- | --- | --- |
| Name | `name` | `sidewalks` |
| Dataset ID | `tdei_dataset_id` | the ID from your upload |
| Area | `bbox` | a box around your city |
| Data type | `data_type` | `osw` |

You see every **released** dataset, plus pre-release datasets in your own project group.

API: `GET /datasets`

**TODO (workshop team):** confirm the `bbox` format and add a bounding box for the workshop city.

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

The **quality report** job checks a dataset and summarizes how complete and usable it is. It can also look at how well the network reaches places people need to get to, such as transit stops, healthcare and schools.

1. Choose a dataset ID from your search.
2. Choose the kinds of places to include, or leave the list empty to include all of them.
3. Submit the job and wait for it to finish.

You can run one quality report at a time.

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

Next, in **Module 4: Apply**, you'll get sidewalks and crossings for an area and combine them into one network you can route on.
