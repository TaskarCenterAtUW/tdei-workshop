summary: Set up your TDEI account, find your API key, store it safely in Google Colab, and make your first TDEI API call.
id: tdei-00-get-started
categories: tdei, opensidewalks, getting-started
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 0: Get Started

## Overview
Duration: 3:00

Welcome to the TDEI developer workshop. In this first module you set up the working environment and install the required tools needed to complete the later modules.

You do the hands-on work in **Google Colab**, a free service that runs notebooks in your browser. A notebook is a page of text and code cells that you run one at a time. The code is already written, and there is nothing to install on your computer.

### What you'll do

- Create a TDEI account and see your project group and role
- Find your TDEI API key
- Store the key safely in Google Colab, outside your notebook
- Make your first call to the TDEI API

### What you need

- A web browser. TDEI ecosystem works best with Microsoft Edge, Chrome, Firefox browsers
- A Google account, to use Google Colab. No Google account? Tell a workshop helper.
- An email address for your TDEI account

### The modules in this workshop

| Module | What you do |
| --- | --- |
| 0. Get started (this one) | Account, API key, first API call |
| 1. Select | Bring your own data, explore one of ours, or pick an area from OSM |
| 2. Prepare | Convert, validate and upload data to TDEI |
| 3. Retrieve | Search for datasets and generate a quality report |
| 4. Apply | Split an area into sidewalks and crossings, then join them into one routable network |
| 5. Workspaces | Make mapping changes to a dataset in the browser |

## Why this workshop: routability
Duration: 3:00

Many cities publish **sidewalks** and **crossings** as two separate datasets. On their own, neither can be used to plan a walking route: a routing app can't tell which sidewalk connects to which crossing.

TDEI (Transportation Data Exchange Initiative) helps fix that. It stores pedestrian data in one standard format, **OpenSidewalks (OSW)**, and runs jobs that convert, validate and combine data.

Over the workshop you will take two separate datasets, find out what each one is missing, and combine them into a single network that can be routed on. That is what makes access analysis possible for people with different mobility needs.

## Create your TDEI account
Duration: 5:00

1. Open the [TDEI Portal]({{PORTAL_URL}}) and select **Register Now**.
2. Fill in your details, agree to the terms and conditions, and select **Create Account**.
3. Open the verification email from TDEI and select **Verify My Email**.
4. Sign in to the [TDEI Portal]({{PORTAL_URL}}) with **TDEI Login**.

You're done when you see your **Dashboard**.

Stuck, or no email? See [Account registration]({{WIKI_URL}}/tdei/portal/user-manual/account-registration/#registering-a-new-account) on the TCAT Wiki.

## How TDEI is organized
Duration: 2:00

- **Project group**: a team, such as an agency or this workshop. Every dataset belongs to one.
- **Service**: a place in a project group for one kind of data, such as OpenSidewalks. You upload data into a service.
- **Dataset**: data you've uploaded. Only your project group can see it until it's published.
- **Role**: what you're allowed to do in a project group. To upload in this workshop, you need `data_generator`.

More about roles and how TDEI fits together: [TDEI]({{WIKI_URL}}/tdei/) on the TCAT Wiki.

## Check your dashboard
Duration: 3:00

For this workshop, check these on your **Dashboard**:

- **Project Group**: it should be the workshop group. If you belong to more than one group, choose it at the top right.
- **Roles**: you need `data_generator`, which lets you upload data.
- **Project Id**: you'll copy it into the notebooks in later modules.

![TDEI Portal Dashboard showing the project group, roles, project ID and hidden API key](img/04-dashboard.png)

If you see no project group, or your role isn't `data_generator`, tell a workshop helper in the chat.

More about this screen: [Dashboard]({{WIKI_URL}}/tdei/portal/user-manual/dashboard/#overview) on the TCAT Wiki.

## Keep your API key safe
Duration: 2:00

Your API key works like a password. Anyone who has it can act as you in TDEI.

- **Never** paste it into a notebook cell, a code file or a chat message.
- **Never** commit it to GitHub.
- **Do** store it in Colab's **Secrets** panel, which keeps it out of the notebook itself. The next step shows how.

## Open the setup notebook and add your key
Duration: 5:00

<button>[Open the setup notebook in Colab]({{COLAB_BASE}}/notebooks/00_setup.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. In the left sidebar, select the **key icon** (Secrets).
3. Select **Add new secret**.
4. Set **Name** to `TDEI_API_KEY`.
5. On your TDEI Dashboard, select **Copy** next to **My API Key**, then paste it into **Value**.
6. Turn on **Notebook access** for this secret.

More about the key: [API key]({{WIKI_URL}}/tdei/portal/user-manual/dashboard/#api-key) on the TCAT Wiki.

## Make your first API call
Duration: 5:00

In the notebook, run the cells in order (select a cell and press **Shift+Enter**).

1. **Install the workshop helpers** adds the small Python package the notebooks use.
2. **Connect to TDEI** reads `TDEI_API_KEY` from Secrets. It never prints the key.
3. **First call** asks TDEI for a list of datasets and shows how many it found, with a few names.

When it works, you'll see a short table of datasets and a milestone message.

## Troubleshooting
Duration: 2:00

| What you see | What to do |
| --- | --- |
| `TDEI_API_KEY not found` | Check the secret's name is exactly `TDEI_API_KEY` and that **Notebook access** is on. |
| `401` | The key is wrong or incomplete. Copy it again from the Dashboard of the [TDEI Portal]({{PORTAL_URL}}). |
| `403` | Your account may not have the role this needs. Check **Roles** on the Dashboard, then tell a workshop helper. |
| Timeout or connection error | Run the cell again. If it keeps failing, tell a workshop helper. |
| Anything else | Copy the error message (never your key) into the workshop chat. |

## You're ready
Duration: 1:00

You have:

- A TDEI account and a project group
- An API key stored safely in Colab
- A working connection to the TDEI API

Next, in **Module 1: Select**, you'll choose the data you'll work with.

### Learn more

- [TDEI user management API docs]({{USER_API_DOCS_URL}})
- [TDEI data services API docs]({{DATA_API_DOCS_URL}})
- [OpenSidewalks schema](https://github.com/OpenSidewalks/OpenSidewalks-Schema)
- [TCAT Wiki]({{WIKI_URL}}/)
