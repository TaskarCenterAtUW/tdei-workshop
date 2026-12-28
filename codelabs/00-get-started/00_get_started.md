summary: Set up your TDEI account, save your login safely in Google Colab, and make your first TDEI API calls.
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
- Save your TDEI login safely in Google Colab, outside your notebook
- Sign in to the TDEI API from code
- Ask TDEI for a list of datasets

### What you need

- A web browser. TDEI ecosystem works best with Microsoft Edge, Chrome, Firefox browsers
- A Google account, to use Google Colab. No Google account? Tell a workshop helper.
- An email address for your TDEI account

### The modules in this workshop

| Module | What you do |
| --- | --- |
| 0. Get started (this one) | Account, sign in from code, first API calls |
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
2. Fill in your details, agree to the terms and conditions, and select **Create Account**. Choose a password you don't use anywhere else, because you'll save it in Google Colab.
3. Open the verification email from TDEI and select **Verify My Email**. Your code can't sign in until you do.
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

## Keep your login safe
Duration: 2:00

Your code signs in with the same username and password you use for the TDEI Portal. Anyone who has them can act as you in TDEI.

- **Never** type your password into a notebook cell, a code file or a chat message.
- **Never** commit it to GitHub.
- **Do** save it in Colab's **Secrets** panel, which keeps it out of the notebook itself. The next step shows how.

### What about the API key?

Your Dashboard also shows an **API key**. It works for reading data, but TDEI doesn't accept it for uploads or quality reports, so this workshop doesn't use it. More about it: [API key]({{WIKI_URL}}/tdei/portal/user-manual/dashboard/#api-key) on the TCAT Wiki.

## Open the setup notebook and save your login
Duration: 5:00

<button>[Open the setup notebook in Colab]({{COLAB_BASE}}/notebooks/00_setup.ipynb)</button>

1. Select **File > Save a copy in Drive** so your changes are saved.
2. In the left sidebar, select the **key icon** (Secrets).
3. Select **Add new secret**, then add these two:

| Name | Value |
| --- | --- |
| `TDEI_USERNAME` | The email address you registered with |
| `TDEI_PASSWORD` | Your TDEI password |

4. Turn on **Notebook access** for both.

You only do this once. The secrets are private to you, and the later notebooks can use them too.

If you'd rather not save your password, skip this. Each notebook then asks for your login when it connects, and again after a long break. It hides the password as you type.

## Make your first API calls
Duration: 7:00

In the notebook, run the cells in order (select a cell and press **Shift+Enter**).

1. **Install the workshop helpers** adds the small Python package the notebooks use.
2. **Sign in to the API** sends your username and password to TDEI. TDEI replies with an **access token**, a temporary pass for your other calls.
3. **Ask for datasets** sends that token with a second call, and shows what TDEI returns.
4. **Let the helper do it** does both with one line. The later notebooks use this.

The two calls look like this:

| Call | You send | You get |
| --- | --- | --- |
| `POST /authenticate` | Your username and password | An access token |
| `GET /datasets` | The token, in the `Authorization` header | A list of datasets |

Each call prints its address and a status code. `200` means it worked.

An access token doesn't last long. The sign-in call also returns a **refresh token**, which the helper uses to get a new access token without sending your password again. After a longer break the refresh token runs out too, and the helper signs in again.

When everything works, you'll see a short table of datasets and a milestone message.

## Troubleshooting
Duration: 2:00

| What you see | What to do |
| --- | --- |
| A box asking for your email or password | Colab can't read your secrets. Check that the names are exactly `TDEI_USERNAME` and `TDEI_PASSWORD` and that **Notebook access** is on, or type your login in the box. |
| `400`, `401` or `404` when you sign in | The username or password is wrong. Try the same login on the [TDEI Portal]({{PORTAL_URL}}). |
| Any other error when you sign in | Check that you selected **Verify My Email** in the email from TDEI. |
| `401` when you ask for datasets | Your token expired. Run the sign-in cell again. The later notebooks do this for you. |
| `403` | Your account may not have the role this needs. Check **Roles** on the Dashboard, then tell a workshop helper. |
| Timeout or connection error | Run the cell again. If it keeps failing, tell a workshop helper. |
| Anything else | Copy the error message (never your password or token) into the workshop chat. |

## You're ready
Duration: 1:00

You have:

- A TDEI account and a project group
- Your login saved safely in Colab
- A working connection to the TDEI API

Next, in **Module 1: Select**, you'll choose the data you'll work with.

### Learn more

- [TDEI user management API docs]({{USER_API_DOCS_URL}})
- [TDEI data services API docs]({{DATA_API_DOCS_URL}})
- [OpenSidewalks schema](https://github.com/OpenSidewalks/OpenSidewalks-Schema)
- [TCAT Wiki]({{WIKI_URL}}/)
