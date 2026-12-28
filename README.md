# TDEI Developer Workshop

This repo holds everything for the TDEI developer workshop. Participants start with a place on the map and end with a connected sidewalk network that can be used to plan walking routes.

**Start here:**

- [I want to see the workshop](https://taskarcenteratuw.github.io/tdei-workshop/) (the live site)
- [I want to see the files for each module](#the-modules)
- [I want to change something](#change-something)
- [I'm running a workshop](#run-a-workshop)
- [I look after the technical side](MAINTAINING.md)

## How it works

Each module has two parts:

1. **A guide page** that participants read. It tells them what to do, step by step.
2. **A notebook** that participants run in Google Colab. The code is already written.

A button on the guide page opens the notebook. Everything runs in the browser, so participants have nothing to install.

## The modules

| Module | What participants do | Guide | Notebook |
| --- | --- | --- | --- |
| 0. Get started | Create an account and connect to TDEI | [Guide](codelabs/00-get-started/00_get_started.md) | [Notebook](notebooks/00_setup.ipynb) |
| 1. Select | Choose an area to work on | [Guide](codelabs/01-select/01_select.md) | [Notebook](notebooks/01_select.ipynb) |
| 2. Prepare | Convert, check and upload the data | [Guide](codelabs/02-prepare/02_prepare.md) | [Notebook](notebooks/02_prepare.ipynb) |
| 3. Retrieve | Find other data and check its quality | [Guide](codelabs/03-retrieve/03_retrieve.md) | [Notebook](notebooks/03_retrieve.ipynb) |
| 4. Apply | Join sidewalks and crossings into one network | [Guide](codelabs/04-apply/04_apply.md) | [Notebook](notebooks/04_apply.ipynb) |
| 5. Workspaces | Fix the remaining gaps on a map | [Guide](codelabs/05-workspaces/05_workspaces.md) | None. It happens on the TDEI website |

**TODO** in a guide marks something the team still needs to add or decide.

## Change something

**Not used to GitHub?** [Open an issue](https://github.com/TaskarCenterAtUW/tdei-workshop/issues/new) and describe what you'd like changed. Someone on the team can make the change.

**Making the change yourself?** Find the right place here:

| To change | Go to |
| --- | --- |
| Instructions, steps or times | [`codelabs/`](codelabs/), then the module's `.md` file |
| A screenshot | [`codelabs/`](codelabs/), then the module's `img/` folder |
| The code participants run | [`notebooks/`](notebooks/) |
| A web address, such as the TDEI portal | [`tdei_helpers/config.yaml`](tdei_helpers/config.yaml) |
| Colors, fonts or logos | [`theme/`](theme/) |
| The certificate design | [`certificates/certificate.template.html`](certificates/certificate.template.html) |

Then:

1. Make the change on a new branch.
2. [Check your work and rebuild the site](MAINTAINING.md#check-and-rebuild).
3. Open a pull request so someone can review it.

Once your change is on `main`, the [live site updates by itself](MAINTAINING.md#update-the-live-site).

Two rules to remember:

- **Never put an API key or password in this repo.** Anyone can see it.
- **Don't edit the `build/` folder.** It's created from the other files, so your changes would be lost.

For writing style and screenshots, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Run a workshop

### Before

- [ ] In the [TDEI Portal](https://portal.tdei.us), create a project group just for the workshop, with a service for OpenSidewalks (OSW) data.
- [ ] A few days ahead, ask participants to create a TDEI account (Module 0).
- [ ] Add each participant to the project group with the `data_generator` role. Without it, they can't upload data.
- [ ] Decide who removes the test data afterwards. Participants use the real TDEI system, not a test copy.
- [ ] Go through every module yourself.
- [ ] [Freeze the workshop version](MAINTAINING.md#freeze-a-version-for-a-workshop), so nothing changes while people are using it.

### During

- Ask participants to keep the guide page and the notebook open side by side.
- If someone gets stuck in Module 0, check the **Troubleshooting** step in the guide.
- Remind people not to share their password, even when they ask for help.

### After

- [ ] Decide who finished. The **Jobs** page in the TDEI Portal shows who converted, checked and uploaded data.
- [ ] [Create and send the certificates](MAINTAINING.md#issue-certificates).
- [ ] Remove the test data.

## Words you'll see

| Word | What it means |
| --- | --- |
| TDEI | Transportation Data Exchange Initiative. It stores and shares data about sidewalks, crossings and transit |
| OSW | OpenSidewalks, the format TDEI uses for sidewalks and crossings |
| OSM | OpenStreetMap, a free map of the world that anyone can edit |
| Codelab | Another name for a guide page |
| Project group | A team in TDEI. Every dataset belongs to one |
| Access token | A temporary pass TDEI gives a notebook after it signs in with a username and password |
| API key | A personal code for reading TDEI data. It can't upload, so the workshop doesn't use it |
