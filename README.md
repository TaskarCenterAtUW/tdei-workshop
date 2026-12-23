# TDEI Developer Workshop

Codelabs and Google Colab notebooks for the TDEI developer workshop: from a place on the map to a connected, routable OpenSidewalks dataset.

- **Codelabs** (step-by-step guides) are written in Markdown in `codelabs/` and built into a website with [claat](https://github.com/googlecodelabs/tools/tree/main/claat).
- **Notebooks** in `notebooks/` are the hands-on part, opened in Google Colab from the codelab.
- **`tdei_helpers/`** is a small Python package the notebooks install: sign-in, API calls, milestones.

## Repository layout

```
codelabs/            one folder per module; _template/ is the starting point for new modules
notebooks/           one notebook per module; _template.ipynb is the starting point
tdei_helpers/        shared Python helpers + config.yaml (the ONE place for URLs and settings)
theme/               tdei-theme.css, applied to every page
site/                landing page template
data/                saved sample data for fallbacks
scripts/             build.py, check_notebooks.py, release.py
.github/             workflows, CODEOWNERS
```

## One-time setup

### 1. Create the repository

1. On GitHub, create a **public** repository named `tdei-workshop`. It must be public so Colab can open the notebooks and install the helpers without a login.
2. Do not add a README or license from GitHub (this folder has them).
3. Push this folder:

   ```bash
   cd tdei-workshop
   git init -b main
   git add .
   git commit -m "Initial workshop skeleton"
   git remote add origin https://github.com/<YOUR_ORG>/tdei-workshop.git
   git push -u origin main
   ```

### 2. Point the files at your GitHub org

```bash
pip install pyyaml
python scripts/release.py --org <YOUR_ORG>
```

Then edit `.github/CODEOWNERS` with real GitHub usernames, commit and push.

### 3. Fill in the TDEI values

Open `tdei_helpers/config.yaml` and replace every value marked `TODO`, using the TDEI Swagger docs and the workshop team:

- the GitHub org in `github_org` (set to `TaskarCenterAtUW`)

The workshop uses TDEI production only; its portal, API and docs addresses are already set.

### 4. Turn on GitHub Pages

**Settings → Pages → Build and deployment → Source: GitHub Actions.**
The next push to `main` publishes the site at `https://<YOUR_ORG>.github.io/tdei-workshop/`.

### 5. Add the test key for weekly runs

1. Create a dedicated TDEI test account for the workshop (not a personal account).
2. **Settings → Secrets and variables → Actions → New repository secret**, name `TDEI_API_KEY`.

### 6. Protect `main`

**Settings → Branches → Add rule** for `main`:
- Require a pull request before merging, with 1 approval
- Require review from Code Owners
- Require the **PR checks** status check to pass

## Before each workshop

Participants upload data to TDEI production, so set this up in the TDEI Portal first:

1. Create a project group used only for the workshop, with a service for OSW data.
2. Ask participants to register (Module 0) a few days ahead.
3. Add each participant to the project group with the `data_generator` role.
4. Decide who removes the test uploads afterwards.

## Day-to-day work

```bash
git checkout -b module-1-select
# edit codelabs/ and notebooks/
python scripts/check_notebooks.py
python scripts/build.py          # needs claat (see below)
git push -u origin module-1-select   # then open a pull request
```

Preview the built site locally:

```bash
python -m http.server -d build 8000   # open http://localhost:8000
```

Install claat (needs Go):

```bash
go install github.com/googlecodelabs/tools/claat@latest
```

## Automation

| Workflow | When | What it does |
| --- | --- | --- |
| PR checks | every pull request | checks notebooks, builds the site, checks links |
| Deploy site | push to `main`, `workshop-*` tags | builds and publishes to GitHub Pages |
| Weekly notebook run | Mondays, or by hand | runs every notebook against TDEI to catch API changes |

## Freeze a version for the live workshop

So nothing changes under attendees during the session:

```bash
python scripts/release.py --org <YOUR_ORG> --ref workshop-2027-01
git commit -am "Release workshop-2027-01"
git tag workshop-2027-01
git push && git push --tags
```

All "Open in Colab" buttons and helper installs now use that tag. To keep developing afterwards, run `release.py` again with `--ref main`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
