summary: Convert your data to OpenSidewalks, check it with the validator, and upload it to TDEI.
id: tdei-02-prepare
categories: tdei, opensidewalks
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 2: Prepare

## Overview
Duration: 2:00

TDEI stores pedestrian data in one format: **OpenSidewalks (OSW)**. In this module you get your data into that format and into TDEI.

### What you'll do

- Learn how TDEI jobs work
- Convert OSM data to OSW
- Check the OSW data with the validator
- Upload it to TDEI

### What you need

- Module 1 completed (you have data for one area)

**TODO (workshop team):** confirm with TCAT whether Module 3: Retrieve should come before this module.

## How TDEI jobs work
Duration: 3:00

Converting, validating and uploading can take a while, so TDEI runs them as **jobs** in the background:

1. **Submit** the job. TDEI replies straight away with a `job_id`.
2. **Wait**. Ask TDEI about the job every few seconds until it says it is finished.
3. **Get the result**, for example by downloading the output file.

The notebook does the waiting for you and prints the status as it goes.

Your API key stays in Colab Secrets the whole time. Never paste a key or password into a notebook cell.

## Convert OSM to OSW
Duration: 5:00

<button>[Open the Prepare notebook in Colab]({{COLAB_BASE}}/notebooks/02_prepare.ipynb)</button>

If your data is already OSW, skip this step.

The notebook sends your OSM file to the convert job, with OSM as the source format and OSW as the target.

API: `POST /osw/convert` ([data services API docs]({{DATA_API_DOCS_URL}}))

**TODO (workshop team):**
- Confirm the exact `source_format` and `target_format` values
- Confirm which OSM file types the convert job accepts
- Test with the workshop datasets and note how long it takes

## Download the result
Duration: 2:00

When the job is finished, the notebook downloads the OSW file. It is a zip file with `nodes`, `edges` and `points` files inside.

API: `GET /job/download/{job_id}`

## Check your data with the validator
Duration: 5:00

The validator checks that a dataset follows the OSW rules.

Data that came from the convert job should pass with no problems. If you bring your own OSW data, running the validator first is the quickest way to find what needs fixing.

API: `POST /osw/validate`

**TODO (workshop team):** show what a failed validation looks like, using a small broken example file.

## Upload your data to TDEI
Duration: 5:00

Uploading needs three things:

- The OSW zip file
- A **metadata** file that describes the data: who collected it, when and how
- Your **project group** and **service**, which say where the data belongs

API: `POST /osw/upload/{tdei_project_group_id}/{tdei_service_id}`

**TODO (workshop team):**
- Set up a workshop project group and service, and give participants a role that can upload
- Prepare a ready-to-use metadata file for each workshop dataset
- Add a screenshot of the uploaded dataset in the portal

## Who can see your data
Duration: 2:00

A new upload is **pre-release**. Only members of your project group can see it.

Publishing a dataset makes it visible to everyone who uses TDEI. You won't publish anything in this workshop.

**TODO (workshop team):** decide how to show the data viewer. Participants work on production, so a published dataset is visible to all TDEI users. One option is to demo the viewer with one dataset the team publishes.

## You're done
Duration: 1:00

**Your data is in TDEI.** You converted it, checked it and uploaded it, which is the same path real data providers follow.

Next, in **Module 3: Retrieve**, you'll search TDEI's data and decide which datasets to use.
