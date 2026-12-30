summary: Set up your TDEI account, save your login safely in Google Colab, and make your first TDEI API calls.
id: tdei-00-get-started
categories: tdei, opensidewalks, getting-started
environments: Web
status: Draft
authors: TDEI Workshop Team

# TDEI Workshop 0: Get Started

## Overview
Duration: 3:00

Welcome to the TDEI developer workshop. You don't need to know anything about TDEI to start. We explain new words the first time they come up.

In this first module you create an account and check that your code can talk to TDEI. The later modules build on that.

You do the hands-on work in **Google Colab**, a free service that runs notebooks in your browser. A notebook is a page of text and code cells that you run one at a time. The code is already written, and there is nothing to install on your computer.

### What you'll do

- Create a TDEI account and see your project group and role
- Save your TDEI login safely in Google Colab, outside your notebook
- Sign in to TDEI from code
- Ask TDEI for a list of datasets

### What you need

- A web browser. TDEI ecosystem works best with Microsoft Edge, Chrome, Firefox browsers
- A Google account, to use Google Colab. No Google account? Tell a workshop helper. We're also considering **[Kaggle](https://www.kaggle.com/code)**, a similar free service that doesn't need a Google account. The notebooks haven't been tested there yet, so please use Colab for now.
- An email address for your TDEI account

**TODO (workshop team):** test every notebook (Modules 0 to 4) on Kaggle. Check installing the helpers, saving your login, adding and downloading files, and showing the maps. Then decide whether to offer it.

### The modules in this workshop

| Module | What you do |
| --- | --- |
| 0. Get started (this one) | Create your account and connect to TDEI from code |
| 1. Select | Get two datasets for one area, sidewalks and crossings, and see them on a map |
| 2. Prepare | Put your data in the format TDEI uses, check it for mistakes, and upload it |
| 3. Retrieve | Find data other people have shared, and check how good it is |
| 4. Apply | Join separate sidewalks and crossings into one network you can plan a route on |
| 5. Workspaces | Fix the map by hand in your browser |

## What is TDEI
Duration: 3:00

The **Transportation Data Exchange Initiative (TDEI)** is a shared home for data about how people get around, including people who use a wheelchair, a cane or another mobility aid. It is a project of the Taskar Center for Accessible Technology (TCAT) at the University of Washington.

Most maps are made for drivers. They rarely say where the sidewalks are, how steep they are, or whether a curb has a ramp. Where that data exists, each city keeps it in its own way. TDEI brings it together in shared formats, so one app can work in many places.

### How data moves through TDEI

| Step | What happens | Examples |
| --- | --- | --- |
| 1. Collect | People map sidewalks, crossings and curbs | Rapid, AVIV ScoutRoute |
| 2. Share | TDEI checks the data, stores it, and lets you combine it with other data | TDEI Portal, TDEI API |
| 3. Use | Apps and planners use it to plan routes and find gaps | AccessMap, Walksheds |

This workshop is mostly about step 2. In Module 5 you try step 1.

### The data TDEI holds

- **OpenSidewalks (OSW)**: sidewalks, crossings, curbs and other walking paths. This workshop uses OSW.
- **GTFS-Pathways**: how to get around inside a transit station.
- **GTFS-Flex**: transit you book when you need it, instead of a bus on a fixed route.

### Ways to work with TDEI

- **TDEI Portal**: a website for managing data without code.
- **TDEI API**: a way for your code to talk to TDEI. Your code sends a request, and TDEI sends back an answer.
- **TDEI Workspaces**: a map editor in your browser.

You use all three in this workshop.

Want more? See [TDEI]({{WIKI_URL}}/tdei/#architecture) on the TCAT Wiki, which has a diagram of how the tools fit together.

## Why this workshop: routability
Duration: 3:00

Many cities publish **sidewalks** and **crossings** as two separate datasets. On their own, neither can be used to plan a walking route: a routing app can't tell which sidewalk connects to which crossing.

TDEI helps fix that. It stores pedestrian data in one standard format, OSW, and can convert data to that format, check it for mistakes, and combine it.

Over the workshop you use two separate datasets, one with sidewalks and one with crossings. You check that both are valid, see what each one is missing, and combine them into a single network that can be routed on. That is what makes access analysis possible for people with different mobility needs.

New to these ideas? [Quick concepts]({{WIKI_URL}}/#quick-concepts) on the TCAT Wiki explains connected networks in a few minutes.

## Create your TDEI account
Duration: 5:00

1. Open the [TDEI Portal]({{PORTAL_URL}}) and select **Register Now**.
2. Fill in your details, agree to the terms and conditions, and select **Create Account**. Choose a password you don't use anywhere else, because you'll save it in Google Colab. It needs at least 8 characters, with an uppercase letter, a lowercase letter, a number and a special character.
3. Open the verification email from TDEI and select **Verify My Email**. It can take a few minutes, so check your spam folder too. Your code can't sign in until you do.
4. Sign in to the [TDEI Portal]({{PORTAL_URL}}) with **TDEI Login**.

You're done when you see your **Dashboard**.

Stuck, or no email? See [Account registration]({{WIKI_URL}}/tdei/portal/user-manual/account-registration/#registering-a-new-account) on the TCAT Wiki.

## How TDEI is organized
Duration: 3:00

Many cities, agencies and teams use TDEI, so each one gets its own space. You'll see these four words in the portal and in the notebooks:

| Word | What it means | In this workshop |
| --- | --- | --- |
| **Project group** | A team's own space in TDEI, like a shared team folder. It holds the team's people and data. | Everyone shares one group. The workshop team adds you to it. |
| **Role** | What you're allowed to do in a project group. | You need `data_generator`, which lets you upload data. |
| **Service** | A section of a project group for one kind of data. | You upload into a service for sidewalk data. |
| **Dataset** | One set of map data, such as a city's sidewalks. Only your project group can see it until it's published. | You make and upload your own. |

For example, a city could have a **project group** with a **service** for sidewalk data. A mapper with the `data_generator` **role** uploads a **dataset** to it, called "Sidewalks 2026".

More about [project groups]({{WIKI_URL}}/tdei/portal/user-manual/project-groups/#overview) and [roles]({{WIKI_URL}}/tdei/#roles) on the TCAT Wiki.

## Check your project group and role
Duration: 4:00

Sign in to the [TDEI Portal]({{PORTAL_URL}}). The first page you see is your **Dashboard**. Check three things:

1. **Project Group:** this is the team you're working in right now. It should be the workshop group. If it isn't, select the group name at the top right and choose the workshop group. The other portal pages then change to match.
2. **Roles:** this should include `data_generator`.
3. **Project Id:** this is a long code that identifies your project group. In later modules you copy it into the notebooks, so TDEI knows which team your code is working for. It isn't a secret.

![TDEI Portal Dashboard showing the project group, roles, project ID and hidden API key](img/04-dashboard.png)

Your group name, role and ID will be different from the ones in this picture.

### No project group, or a different role?

That's normal for a new account. You can't add yourself, so tell a workshop helper. They either add you, using the email address you registered with, or give you a **referral code**. To use a code, select the user icon at the top right, then **Join With Referral Code**.

You can still do the rest of this module while you wait.

More about this screen: [switching project groups]({{WIKI_URL}}/tdei/portal/user-manual/project-groups/#switching-project-groups) and [referral codes]({{WIKI_URL}}/tdei/portal/user-manual/dashboard/#join-with-referral-code) on the TCAT Wiki.

**TODO (workshop team):** add the name of the workshop project group, and decide how people join it: added by a helper, or with a referral code.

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

1. **Install the workshop helpers** adds the Python code the notebooks use. Most of it is a **client library**: ready-made functions, one for each thing TDEI can do. It's generated from TDEI's own API description, so you don't have to write web requests yourself.
2. **Sign in to the API** sends your username and password to TDEI. TDEI replies with an **access token**, a temporary pass for your other calls.
3. **Ask for datasets** sends that token with a second call, and shows what TDEI returns.
4. **Let the helper do it** signs in with one line and asks again. The later notebooks use this.

Each function makes one call to TDEI:

| Function | Call it makes | You send | You get |
| --- | --- | --- | --- |
| `authenticate()` | `POST /authenticate` | Your username and password | An access token |
| `list_dataset_files()` | `GET /datasets` | The token, in the `Authorization` header | A list of datasets |

After you use `connect()`, each call also prints its address and a status code. `200` means it worked.

Every call the library can make is in the [data services API docs]({{DATA_API_DOCS_URL}}).

An access token doesn't last long. The sign-in call also returns a **refresh token**, which the helper uses to get a new access token without sending your password again. After a longer break the refresh token runs out too, and the helper signs in again.

When everything works, you'll see a short table of datasets and a milestone message.

### Close your Colab session

Each notebook uses its own session, and free Colab only lets you have a few at once. Before you open the next notebook, run the last code cell, **Close this session**, and type `yes`.

If Colab still says you have too many sessions, select **Runtime**, then **Manage sessions**, and end the ones you've finished with.

## Troubleshooting
Duration: 2:00

| What you see | What to do |
| --- | --- |
| A box asking for your email or password | Colab can't read your secrets. Check that the names are exactly `TDEI_USERNAME` and `TDEI_PASSWORD` and that **Notebook access** is on, or type your login in the box. |
| `400`, `401` or `404` when you sign in | The username or password is wrong. Try the same login on the [TDEI Portal]({{PORTAL_URL}}). |
| Any other error when you sign in | Check that you selected **Verify My Email** in the email from TDEI. |
| `401` when you ask for datasets | Your token expired. Run the sign-in cell again. The later notebooks do this for you. |
| `403` | Your account may not have the role this needs. See the step **Check your project group and role**. |
| Timeout or connection error | Run the cell again. If it keeps failing, tell a workshop helper. |
| Anything else | Copy the error message (never your password or token) into the workshop chat. |

## You're ready
Duration: 1:00

You have:

- A TDEI account, and a project group or a request to join one
- Your login saved safely in Colab
- A working connection to the TDEI API

Next, in **Module 1: Select**, you'll choose the data you'll work with.

### Learn more

- [TDEI user management API docs]({{USER_API_DOCS_URL}})
- [TDEI data services API docs]({{DATA_API_DOCS_URL}})
- [OpenSidewalks schema](https://github.com/OpenSidewalks/OpenSidewalks-Schema)
- [TCAT Wiki]({{WIKI_URL}}/)
