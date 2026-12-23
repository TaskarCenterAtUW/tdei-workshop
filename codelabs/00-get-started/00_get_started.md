summary: Set up your TDEI account, find your API key, store it safely in Google Colab, and make your first TDEI API call.
id: tdei-00-get-started
categories: tdei, opensidewalks, getting-started
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 0: Get Started

## Overview
Duration: 3:00

Welcome to the TDEI developer workshop. In this first module you set up everything the later modules need.

### What you'll do

- Create a TDEI account and see your project group and role
- Find your TDEI API key
- Store the key safely in Google Colab, outside your notebook
- Make your first call to the TDEI API

### What you need

- A web browser
- A Google account, to use Google Colab. No Google account? We're considering an alternative, such as [Kaggle](https://www.kaggle.com/code), but it isn't supported yet. For now, tell a workshop helper.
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

### Register

1. Open the [TDEI Portal]({{PORTAL_URL}}) and select **Register Now**.

![TDEI Portal welcome page with the TDEI Login button and the Register Now link](img/03-portal-sign-in.png)

2. Fill in your details, agree to the terms and conditions, and select **Create Account**.

![TDEI Portal registration form with name, email, phone number and password fields](img/03-register-form.png)

3. Confirm your email address using the link TDEI sends you.

### Sign in

1. Go back to the [TDEI Portal]({{PORTAL_URL}}) and select **TDEI Login**. This opens the TDEI single sign-on (SSO) page.
2. Enter your username or email and your password, then select **Sign In**.

![TDEI single sign-on page with username or email and password fields and a Sign In button](img/03-portal-sso-sign-in.png)

## Check your dashboard
Duration: 3:00

After you sign in, you land on the **Dashboard**. It shows:

- **Project Group**: the team your datasets belong to. Datasets you upload are visible only to members of your project group until they are released.
- **Roles**: what you are allowed to do in that project group. For this workshop you need `data_generator`, which lets you upload data.
- **Project Id**: the ID of your project group. You'll copy it into the notebooks in later modules.
- **API Key**: the key your code uses to talk to TDEI.

![TDEI Portal Dashboard showing the project group, roles, project ID and hidden API key](img/04-dashboard.png)

If you were added to the workshop project group, you'll see it here. If you belong to more than one group, choose the workshop group at the top right. If you see no project group, or your role isn't `data_generator`, tell a workshop helper in the chat.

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
5. Copy your API key from the TDEI Dashboard and paste it into **Value**.
6. Turn on **Notebook access** for this secret.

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
- [TCAT Wiki](https://taskarcenteratuw.github.io/tcat-wiki/)
