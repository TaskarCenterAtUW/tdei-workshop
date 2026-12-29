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

You can do this in the notebook or in the portal. In the notebook, you make each of these calls yourself for the first job. After that, you still start each new kind of job yourself, and a helper waits for it to finish.

## Open the notebook in Colab
Duration: 3:00

<button>[Open the Prepare notebook in Colab]({{COLAB_BASE}}/notebooks/02_prepare.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. In the TDEI Portal, make sure the workshop project group is selected at the top right, then copy the **Project Id** from the Dashboard.
3. In the notebook, paste it into `PROJECT_GROUP_ID`, inside quotation marks.
4. Run the cells under **Setup**. If Colab asks for access to `TDEI_USERNAME` and `TDEI_PASSWORD`, select **Grant access**.

The Project Id is not a secret. Your password is, so it stays in Colab Secrets. Never type it into a notebook cell.

## Convert OSM to OSW
Duration: 5:00

If your data is already OSW, skip to **Download the result**.

1. In Colab, open the **Files** panel on the left and upload your OSM file (`.osm`, `.pbf` or `.xml`). If you chose Option C in Module 1, this is `my_area.osm`.
2. Put the file name in `OSM_FILE`.
3. **Start the job:** run the cell. TDEI replies with `202`, which means it accepted the job, and a job ID. Note the ID: you need it in the next step.
4. **Check on the job:** run the next cell a few times and watch the status.
5. **Wait for it to finish:** run the last cell. It keeps checking until the status is `COMPLETED`.

| Call | You send | You get |
| --- | --- | --- |
| `POST /osw/convert` | Your file, and the formats to convert from and to | A job ID |
| `GET /jobs` | The job ID and your Project Id | The job's status |

To see every option, open these calls in the [data services API docs]({{DATA_API_DOCS_URL}}).

The conversion usually takes about 3 minutes.

**TODO (workshop team):** test with the workshop datasets.

## See your job in the portal
Duration: 3:00

1. In the [TDEI Portal]({{PORTAL_URL}}), select **Jobs** in the left menu.
2. Check that the workshop project group is selected at the top right.
3. Type the job ID from your notebook into **Search Job Id**, or set **Job Type** to **Dataset Reformat**. That is the portal's name for a conversion.

![Jobs page of the TDEI Portal filtered to Dataset Reformat jobs, each with a job ID, status and Download Result link](img/05-portal-jobs.png)

You started this job from code, and the portal shows it too. When it is **Completed**, you can also get the output here with **Download Result**.

You can start jobs in the portal as well, with **Create Job** at the top right. That is handy when you only have one file and don't want to write code.

**TODO (workshop team):** add the steps for starting a conversion with **Create Job**.

## Download the result
Duration: 2:00

Run the next cell to download the OSW file into Colab. It is a zip file with `nodes`, `edges` and `points` files inside.

If your data was already OSW, upload it in the **Files** panel and put its name in `OSW_ZIP` first.

API: `GET /job/download/{job_id}`

## Check your data with the validator
Duration: 5:00

The validator checks that a dataset follows the OSW rules. Run the validator cell in the notebook.

Data that came from the convert job should pass with no problems. If you bring your own OSW data, running the validator first is the quickest way to find what needs fixing.

API: `POST /osw/validate`. You send the OSW zip as `dataset` and get back a job ID.

**TODO (workshop team):** show what a failed validation looks like, using a small broken example file.

## Upload your data in the portal
Duration: 4:00

In the notebook, run the cell under **Upload your data in the portal** to save the OSW file, `my_area_osw.zip`, to your computer. Keep it: you use it again in Module 4. Then upload it in the portal, which takes you through four screens: service, data file, metadata and changeset.

### Start the upload

In the [TDEI Portal]({{PORTAL_URL}}), select **Datasets** in the left menu, then **Upload Dataset**.

![Datasets page of the TDEI Portal with the Upload Dataset button at the top right](img/08-datasets-page.png)

### Choose the service

A **service** says where in your project group the data belongs. Select the workshop service and check that its type is **OSW**, then select **Next**.

![Select Service screen listing services with their type, with an OSW service selected](img/08-select-service.png)

### Attach the data file

Add your OSW `.zip` file under **Attach data file**. Leave **Derived from dataset Id** empty, then select **Next**.

![Data File screen with an optional dataset ID field and an area to attach a zip file](img/08-data-file.png)

## Describe your data
Duration: 5:00

**Metadata** tells others who collected the data, when and how. You can attach a `.json` metadata file or fill in the form.

To use the form, fill in the fields marked with a red asterisk. On **Dataset Details**:

| Field | What to enter |
| --- | --- |
| Dataset Name | A name you will recognize when you search for it in Module 3 |
| Dataset Version | A number such as `1.0` |
| Schema Version | The OSW version of your file |
| Collected By | Who collected the data |
| Collection Date | When it was collected |
| Data Source | Where it came from |

![Metadata File screen showing the Dataset Details form](img/09-metadata-details.png)

Then open **Data Provenance** and enter the **Full Dataset Name**.

![Metadata File screen showing the Data Provenance form with the Full Dataset Name field](img/09-metadata-provenance.png)

You can leave the other tabs empty. Select **Next**.

**TODO (workshop team):**
- Say which **Schema Version** and **Data Source** to choose for the workshop data
- Prepare a ready-to-use metadata file for each workshop dataset

## Submit and check the job
Duration: 5:00

A **changeset** records edits made to a dataset. You don't have one, so leave it empty and select **Submit**.

![Changeset screen with an area to attach a file and the Submit button](img/10-changeset.png)

TDEI confirms that it accepted the upload. The upload isn't finished yet: it runs as a job, like the conversion did.

![Success message saying the dataset upload job has been accepted, with a Go to Jobs page button](img/10-upload-accepted.png)

Select **Go to Jobs page** and find your **Dataset-Upload** job. Use the refresh button at the top right to update the status.

![Jobs page of the TDEI Portal filtered to completed Dataset Upload jobs](img/10-upload-job.png)

Uploads often take about 3 minutes, but some take much longer. You can go on to the next step while you wait. When the job is **Completed**, your dataset appears under **Datasets**, on the **My Project Datasets** tab.

### Upload from code instead

The notebook has an optional cell that does the same through the API. Choose one way, or you'll upload the data twice.

API: `POST /osw/upload/{tdei_project_group_id}/{tdei_service_id}`. You send the OSW zip as `dataset` and a JSON file as `metadata`, and get back a job ID.

**TODO (workshop team):** create the workshop project group and service, and give participants the `data_generator` role before the workshop.

## Who can see your data
Duration: 2:00

A new upload is **pre-release**. Only members of your project group can see it.

Publishing a dataset makes it visible to everyone who uses TDEI. You won't publish anything in this workshop.

**TODO (workshop team):** decide how to show the data viewer. Participants work on production, so a published dataset is visible to all TDEI users. One option is to demo the viewer with one dataset the team publishes.

## You're done
Duration: 1:00

**Your data is in TDEI.** You converted it, checked it and uploaded it, which is the same path real data providers follow.

Next, in **Module 3: Retrieve**, you'll search TDEI's data and decide which datasets to use.
