summary: Convert your sidewalks and crossings to OpenSidewalks, check both with the validator, and upload data to TDEI.
id: tdei-02-prepare
categories: tdei, opensidewalks
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 2: Prepare

## Overview
Duration: 2:00

TDEI stores pedestrian data in one format: **OpenSidewalks (OSW)**. In this module you get your data into that format and into TDEI.

OSW describes walking paths as a **network**. **Edges** are the lines you travel along, such as a sidewalk or a crossing. **Nodes** are the points where edges meet, such as a curb. More about the format: [OpenSidewalks Schema]({{WIKI_URL}}/opensidewalks/schema/#entity-categories) on the TCAT Wiki.

You use both ways of working with TDEI: a **notebook**, which calls the API, and the **TDEI Portal** in your browser. They use the same system, so work you start in one shows up in the other.

### What you'll do

- Add your two datasets, sidewalks and crossings, to the notebook
- Convert both to OSW, and find those jobs in the portal
- Check both with the validator before you use them
- Upload the sidewalks to TDEI in the portal

### New words in this module

| Word | What it means |
| --- | --- |
| **[Job]({{WIKI_URL}}/tdei/portal/user-manual/jobs/#overview)** | A task TDEI runs for you in the background, such as converting a file |
| **Convert** | Change a file from one format to another. Here, from OSM to OSW |
| **Validate** | Check a file for mistakes, such as a sidewalk with a missing end point |
| **[Service]({{WIKI_URL}}/tdei/portal/user-manual/services/#overview)** | The section of your project group that you upload one kind of data into |
| **Metadata** | Information about your data, such as who collected it and when |
| **Pre-release** | Uploaded but not published, so only your project group can see it |

### What you need

- Your two files from Module 1: `sidewalks.osm` and `crossings.osm`, or your own two files
- The `data_generator` role in the workshop project group, which lets you upload. Module 0 explains this in **Check your project group and role**. If you don't have it, tell a workshop helper.

**TODO (workshop team):** confirm with TCAT whether Module 3: Retrieve should come before this module.

## How TDEI jobs work
Duration: 3:00

Converting, validating and uploading can take a while, so TDEI runs them as **jobs** in the background:

1. **Submit** the job. TDEI replies straight away with a job ID.
2. **Wait**. Check on the job until it says it is finished.
3. **Get the result**, for example by downloading the output file.

The kinds of jobs you can run: [Job types]({{WIKI_URL}}/tdei/portal/user-manual/jobs/#job-types) on the TCAT Wiki.

You can do this in the notebook or in the portal. In the notebook, you make each of these calls yourself for the first job. After that, you still start each new kind of job yourself, and `wait_for_job()` waits for it to finish.

## Open the notebook in Colab
Duration: 3:00

<button>[Open the Prepare notebook in Colab]({{COLAB_BASE}}/notebooks/02_prepare.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. In the TDEI Portal, make sure the workshop project group (your team's space in TDEI) is selected at the top right. Then copy the **Project Id** from the Dashboard.
3. In the notebook, paste it into `PROJECT_GROUP_ID`, inside quotation marks.
4. Run the cells under **Setup** (select a cell and press **Shift+Enter**). If Colab asks for access to `TDEI_USERNAME` and `TDEI_PASSWORD`, select **Grant access**.

The Project Id tells TDEI which team your code is working for. It is not a secret. Your password is, so it stays in Colab Secrets. Never type it into a notebook cell.

## Add your datasets to the notebook
Duration: 3:00

Each notebook starts empty, so it needs a copy of your files from Module 1: `sidewalks.osm` and `crossings.osm`.

1. Run the cell under **Add your datasets here**. It looks for them in your **TDEI Workshop** folder in Google Drive.
2. If Colab asks to connect to Google Drive, select **Connect to Google Drive** and allow access.
3. Check that it prints `Found` for each file, and that the saved date looks right. An old date means the files are from an earlier try.

If your files have other names, change `SIDEWALKS_FILE` and `CROSSINGS_FILE` in the cell first.

### If it says `Not found`

Add the files yourself. They should be in the **Downloads** folder on your computer.

1. Select the **folder icon** in the left sidebar. The **Files** panel opens.
2. Select the **upload icon** at the top of the panel, or drag your files onto the panel.
3. Choose both files, and wait until both names appear in the list.
4. Run the cell again. The names in the cell must match the list exactly.

Files you add this way are used first, even if Google Drive has files with the same names.

## Convert OSM to OSW
Duration: 5:00

You have two datasets, so TDEI runs two jobs. They stay separate the whole time.

1. **Start the jobs:** run the cell. For each file, TDEI replies with `202`, which means it accepted the job, and a job ID. Note the IDs: you need them in the next step.
2. **Check on the jobs:** run the next cell a few times and watch the status.
3. **Wait for them to finish:** run the last cell. It keeps checking until both are `COMPLETED`.

If your files are already OSW (`.zip`), run the cells anyway. They skip files that don't need converting.

| Call | You send | You get |
| --- | --- | --- |
| `POST /osw/convert` | Your file, and the formats to convert from and to | A job ID |
| `GET /jobs` | The job ID and your Project Id | The job's status |

To see every option, open these calls in the [data services API docs]({{DATA_API_DOCS_URL}}).

The conversion usually takes about 3 minutes.

More about this job: [OSW - Convert]({{WIKI_URL}}/tdei/portal/user-manual/jobs/osw-convert/) on the TCAT Wiki.

**TODO (workshop team):** test with the workshop datasets.

## See your jobs in the portal
Duration: 3:00

1. In the [TDEI Portal]({{PORTAL_URL}}), select **Jobs** in the left menu.
2. Check that the workshop project group is selected at the top right.
3. Type a job ID from your notebook into **Search Job Id**, or set **Job Type** to **Dataset Reformat**. That is the portal's name for a conversion.

![Jobs page of the TDEI Portal filtered to Dataset Reformat jobs, each with a job ID, status and Download Result link](img/05-portal-jobs.png)

You started these jobs from code, and the portal shows them too. When a job is **Completed**, you can also get the output here with **Download Result**.

You can start jobs in the portal as well, with **Create Job** at the top right. That is handy when you only have one file and don't want to write code.

How to do that: [Creating a job]({{WIKI_URL}}/tdei/portal/user-manual/jobs/#creating-a-job) on the TCAT Wiki.

**TODO (workshop team):** add the steps for starting a conversion with **Create Job**.

## Download the results
Duration: 2:00

Run the next cell to download both OSW files into Colab: `sidewalks_osw.zip` and `crossings_osw.zip`. Each is a zip file with separate files inside for the nodes and the edges. More about the files: [OSW file format]({{WIKI_URL}}/tdei/portal/user-manual/jobs/osw-convert/#osw-file-format) on the TCAT Wiki.

API: `GET /job/download/{job_id}`

## Validate both datasets
Duration: 5:00

**Always validate data before you use it.** The validator checks that a dataset follows the OSW rules. TDEI rejects data that doesn't, and a mistake in either file would spoil the network you build in Module 4.

Run the validator cell. It checks both files and prints the result for each:

| What you see | What to do |
| --- | --- |
| `passed` for both, then `Both datasets are ready to use` | Go to the next step |
| `did not pass` | Read the reason next to it. Fix that file, add it again and validate again, or ask a workshop helper |

The next steps stop with a message if you haven't validated both files.

Data that came from the convert job should pass. Your own OSW files are more likely to need a fix.

API: `POST /osw/validate`. You send an OSW zip as `dataset` and get back a job ID.

More about this job: [OSW - Validate]({{WIKI_URL}}/tdei/portal/user-manual/jobs/osw-validate/) on the TCAT Wiki.

**TODO (workshop team):** show what a failed validation looks like, using a small broken example file.

## Upload your sidewalks in the portal
Duration: 4:00

In the notebook, run the cell under **Upload your sidewalks in the portal**. It saves `sidewalks_osw.zip` and `crossings_osw.zip` in your **TDEI Workshop** folder in Google Drive, where Module 4 finds them. It also downloads both to your computer, so you can upload one here.

Then upload the **sidewalks** file in the portal. You upload the crossings from code in Module 4, so you try both ways. The portal takes you through four screens: service, data file, metadata and changeset.

### Start the upload

In the [TDEI Portal]({{PORTAL_URL}}), select **Datasets** in the left menu, then **Upload Dataset**.

![Datasets page of the TDEI Portal with the Upload Dataset button at the top right](img/08-datasets-page.png)

### Choose the service

A **service** says where in your project group the data belongs (see [Services]({{WIKI_URL}}/tdei/portal/user-manual/services/#overview) on the TCAT Wiki). Select the workshop service and check that its type is **OSW**, then select **Next**.

![Select Service screen listing services with their type, with an OSW service selected](img/08-select-service.png)

### Attach the data file

Add `sidewalks_osw.zip` under **Attach data file**. Leave **Derived from dataset Id** empty, then select **Next**.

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

Uploads often take about 3 minutes, but some take much longer. You can go on to the next step while you wait. When the job is **Completed**, your dataset appears under **Datasets**, on the **My Project Datasets** tab. Copy its **Id** and save it: in Module 4 you paste it in, so you don't upload the sidewalks twice.

### Upload from code instead

The notebook has an optional cell that does the same through the API. Choose one way, or you'll upload the data twice.

API: `POST /osw/upload/{tdei_project_group_id}/{tdei_service_id}`. You send the OSW zip as `dataset` and a JSON file as `metadata`, and get back a job ID.

**TODO (workshop team):** create the workshop project group and service, and give participants the `data_generator` role before the workshop.

## Who can see your data
Duration: 2:00

A new upload is **pre-release**. Only members of your project group can see it.

Publishing a dataset makes it visible to everyone who uses TDEI. In the portal, it then appears under **All Released Datasets**: see [Datasets]({{WIKI_URL}}/tdei/portal/user-manual/datasets/#overview) on the TCAT Wiki. You won't publish anything in this workshop.

**TODO (workshop team):** decide how to show the data viewer. Participants work on production, so a published dataset is visible to all TDEI users. One option is to demo the viewer with one dataset the team publishes.

## You're done
Duration: 1:00

**Your sidewalks are in TDEI.** You converted and validated both datasets and uploaded the first one, which is the same path real data providers follow. Module 4 uses both files again.

### Close your Colab session

Each notebook uses its own session, and free Colab only lets you have a few at once. Before you open the next notebook, run the last code cell, **Close this session**, and type `yes`. It deletes the files in the session, so first check that you saw `Saved to Google Drive`, or that both `_osw.zip` files are in your **Downloads** folder.

If Colab still says you have too many sessions, select **Runtime**, then **Manage sessions**, and end the ones you've finished with.

Next, in **Module 3: Retrieve**, you'll search TDEI's data and decide which datasets to use.
