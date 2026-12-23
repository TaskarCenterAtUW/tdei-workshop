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

You use both ways of working with TDEI: a **notebook**, which calls the API, and the **TDEI Portal** in your browser. They use the same system, so work you start in one shows up in the other.

### What you'll do

- Convert OSM data to OSW in the notebook
- Find that same job in the portal
- Check the OSW data with the validator
- Upload it to TDEI in the portal

### What you need

- Module 1 completed (you have data for one area)
- The `data_generator` role in the workshop project group, which lets you upload. Check **Roles** on your Dashboard in the [TDEI Portal]({{PORTAL_URL}}). If it isn't there, tell a workshop helper.

**TODO (workshop team):** confirm with TCAT whether Module 3: Retrieve should come before this module.

## How TDEI jobs work
Duration: 3:00

Converting, validating and uploading can take a while, so TDEI runs them as **jobs** in the background:

1. **Submit** the job. TDEI replies straight away with a job ID.
2. **Wait**. Check on the job until it says it is finished.
3. **Get the result**, for example by downloading the output file.

You can do this in the notebook or in the portal. The notebook does the waiting for you and prints the status as it goes.

## Open the notebook in Colab
Duration: 3:00

<button>[Open the Prepare notebook in Colab]({{COLAB_BASE}}/notebooks/02_prepare.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. In the TDEI Portal, make sure the workshop project group is selected at the top right, then copy the **Project Id** from the Dashboard.
3. In the notebook, paste it into `PROJECT_GROUP_ID`, inside quotation marks.
4. Run the cells under **Setup**. If Colab asks for access to `TDEI_API_KEY`, select **Grant access**.

The Project Id is not a secret. Your API key is, so it stays in Colab Secrets. Never paste a key or password into a notebook cell.

## Convert OSM to OSW
Duration: 5:00

If your data is already OSW, skip to **Download the result**.

1. In Colab, open the **Files** panel on the left and upload your OSM file (`.osm`, `.pbf` or `.xml`).
2. Put the file name in `OSM_FILE`.
3. Run the cell and wait for the status `COMPLETED`.

Note the job ID the notebook prints. You need it in the next step.

API: `POST /osw/convert` ([data services API docs]({{DATA_API_DOCS_URL}}))

**TODO (workshop team):** test with the workshop datasets and note how long it takes.

## See your job in the portal
Duration: 3:00

1. In the [TDEI Portal]({{PORTAL_URL}}), select **Jobs** in the left menu.
2. Find the job ID from your notebook.

![Jobs page of the TDEI Portal listing the conversion job started from the notebook](img/05-portal-jobs.png)

You started this job from code, and the portal shows it too. You can also start a conversion here, which is handy when you only have one file and don't want to write code.

**TODO (workshop team):** add the screenshot and the exact steps for starting a conversion in the portal.

## Download the result
Duration: 2:00

Run the next cell to download the OSW file into Colab. It is a zip file with `nodes`, `edges` and `points` files inside.

If your data was already OSW, upload it in the **Files** panel and put its name in `OSW_ZIP` first.

API: `GET /job/download/{job_id}`

## Check your data with the validator
Duration: 5:00

The validator checks that a dataset follows the OSW rules. Run the validator cell in the notebook.

Data that came from the convert job should pass with no problems. If you bring your own OSW data, running the validator first is the quickest way to find what needs fixing.

API: `POST /osw/validate`

**TODO (workshop team):** show what a failed validation looks like, using a small broken example file.

## Upload your data in the portal
Duration: 7:00

Uploading needs three things:

- The OSW zip file
- **Metadata** that describes the data: who collected it, when and how
- A **service** in your project group, which says where the data belongs

1. In the notebook, run the cell under **Upload your data in the portal** to save the OSW file to your computer.
2. In the [TDEI Portal]({{PORTAL_URL}}), select **Datasets** in the left menu and start a new upload.
3. Choose the workshop service.
4. Add the OSW file and the metadata, then submit.

![Upload page of the TDEI Portal with the service, OSW file and metadata filled in](img/08-portal-upload.png)

Uploading is a job too. Watch it on the **Jobs** page. When it finishes, your dataset appears under **Datasets**.

![Datasets page of the TDEI Portal showing the newly uploaded pre-release dataset](img/08-portal-uploaded-dataset.png)

To upload from code instead, use the optional cell in the notebook. Choose one way, or you'll upload the data twice.

API: `POST /osw/upload/{tdei_project_group_id}/{tdei_service_id}`

**TODO (workshop team):**
- Create the workshop project group and service, and give participants the `data_generator` role before the workshop
- Prepare ready-to-use metadata for each workshop dataset
- Check these steps against the portal and add the screenshots

## Who can see your data
Duration: 2:00

A new upload is **pre-release**. Only members of your project group can see it.

Publishing a dataset makes it visible to everyone who uses TDEI. You won't publish anything in this workshop.

**TODO (workshop team):** decide how to show the data viewer. Participants work on production, so a published dataset is visible to all TDEI users. One option is to demo the viewer with one dataset the team publishes.

## You're done
Duration: 1:00

**Your data is in TDEI.** You converted it, checked it and uploaded it, which is the same path real data providers follow.

Next, in **Module 3: Retrieve**, you'll search TDEI's data and decide which datasets to use.
