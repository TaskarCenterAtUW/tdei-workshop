summary: Set up your TDEI account, find your API key, store it safely in Google Colab, and make your first TDEI API call.
id: tdei-00-get-started
categories: tdei, opensidewalks, getting-started
environments: Web
status: Draft
feedback link: {{FEEDBACK_URL}}
authors: TDEI Workshop Team

# TDEI Workshop 0: Get Started

## Overview
Duration: 0:03

Welcome to the TDEI developer workshop. In this first module you set up everything the later modules need.

### What you'll do

- Create a TDEI account and see your project group and role
- Find your TDEI API key
- Store the key safely in Google Colab, outside your notebook
- Make your first call to the TDEI API

### What you need

- A web browser
- A Google account, to use Google Colab
- An email address for your TDEI account

### The modules in this workshop

| Module | What you do |
| --- | --- |
| 0. Get started (this one) | Account, API key, first API call |
| 1. Select | Pick an area to work with |
| 2. Prepare | Convert, validate and upload data to TDEI |
| 3. Retrieve | Search for datasets and check their quality |
| 4. Apply | Combine sidewalks and crossings into one routable network |

Positive
: Each module ends with a milestone. Finish this one and you're ready for the rest.

## Why this workshop: routability
Duration: 0:03

Many cities publish **sidewalks** and **crossings** as two separate datasets. On their own, neither can be used to plan a walking route: a routing app can't tell which sidewalk connects to which crossing.

TDEI (Transportation Data Exchange Initiative) helps fix that. It stores pedestrian data in one standard format, **OpenSidewalks (OSW)**, and runs jobs that convert, validate and combine data.

Over the workshop you will take two separate datasets, find out what each one is missing, and combine them into a single network that can be routed on. That is what makes access analysis possible for people with different mobility needs.

## Create your TDEI account
Duration: 0:05

1. Open the TDEI Portal: {{PORTAL_URL}}
2. Select **Register** and fill in your details.
3. Confirm your email address using the link TDEI sends you.
4. Sign in to the portal.

Negative
: Use the portal link given by the workshop team. TDEI has separate environments (for example production and stage), and accounts in one do not work in another.

Positive
: **Congrats! You're now part of the community pushing accessibility forward.**

## Check your dashboard
Duration: 0:03

After you sign in, you land on the **Dashboard**. It shows:

- **Project Group**: the team your datasets belong to. Datasets you upload are visible only to members of your project group until they are released.
- **Role**: what you are allowed to do in that project group.
- **API Key**: the key your code uses to talk to TDEI.

If you were added to the workshop project group, you'll see it here. If you see no project group, tell a workshop helper in the chat.

## Keep your API key safe
Duration: 0:02

Your API key works like a password. Anyone who has it can act as you in TDEI.

- **Never** paste it into a notebook cell, a code file or a chat message.
- **Never** commit it to GitHub.
- **Do** store it in Colab's **Secrets** panel, which keeps it out of the notebook itself. The next step shows how.

Negative
: If you think your key has been exposed, tell the workshop team so it can be replaced.

## Open the setup notebook and add your key
Duration: 0:05

<button>[Open the setup notebook in Colab]({{COLAB_BASE}}/notebooks/00_setup.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. In the left sidebar, select the **key icon** (Secrets).
3. Select **Add new secret**.
4. Set **Name** to `TDEI_API_KEY`.
5. Copy your API key from the TDEI Dashboard and paste it into **Value**.
6. Turn on **Notebook access** for this secret.

Positive
: The key now lives in your Colab account, not in the notebook. If you share the notebook, your key is not shared with it.

## Make your first API call
Duration: 0:05

In the notebook, run the cells in order (select a cell and press **Shift+Enter**).

1. **Settings** chooses which TDEI environment to use.
2. **Load your key** reads `TDEI_API_KEY` from Secrets. It never prints the key.
3. **First call** asks TDEI for a list of datasets and shows how many it found, with a few names.

When it works, you'll see a short table of datasets and a milestone message.

Positive
: **You just talked to TDEI from code.** Everything in the next modules builds on this call.

## Troubleshooting
Duration: 0:02

| What you see | What to do |
| --- | --- |
| `TDEI_API_KEY not found` | Check the secret's name is exactly `TDEI_API_KEY` and that **Notebook access** is on. |
| `401` or `403` | The key is wrong or belongs to another environment. Copy it again from the Dashboard of the portal you signed in to. |
| Timeout or connection error | Run the cell again. If it keeps failing, tell a workshop helper. |
| Anything else | Copy the error message (never your key) into the workshop chat. |

## You're ready
Duration: 0:01

You have:

- A TDEI account and a project group
- An API key stored safely in Colab
- A working connection to the TDEI API

Next, in **Module 1: Select**, you'll choose the area you'll work with for the rest of the workshop.

### Learn more

- TDEI API documentation: {{API_DOCS_URL}}
- OpenSidewalks schema: https://github.com/OpenSidewalks/OpenSidewalks-Schema
- TCAT Wiki: https://taskarcenteratuw.github.io/tcat-wiki/
