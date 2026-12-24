# Maintaining the workshop

Technical steps for the people who build, publish and release the workshop. If you're organizing a workshop or changing some text, start with the [README](README.md).

- [Set up your computer](#set-up-your-computer)
- [Check and rebuild](#check-and-rebuild)
- [Update the live site](#update-the-live-site)
- [Freeze a version for a workshop](#freeze-a-version-for-a-workshop)
- [Issue certificates](#issue-certificates)
- [Still to set up](#still-to-set-up)
- [What each folder is for](#what-each-folder-is-for)

Run all commands from the main folder of the repo.

## Set up your computer

You need Python and [Go](https://go.dev/dl/). Do this once:

```bash
python3 -m venv ~/.venvs/tdei
```

```bash
~/.venvs/tdei/bin/pip install pyyaml
```

```bash
go install github.com/googlecodelabs/tools/claat@latest
```

`claat` is the tool that turns the guide text into web pages.

## Check and rebuild

1. Check the notebooks for broken code, saved outputs and anything that looks like a key:

   ```bash
   ~/.venvs/tdei/bin/python scripts/check_notebooks.py
   ```

2. Rebuild the site:

   ```bash
   ~/.venvs/tdei/bin/python scripts/build.py --claat ~/go/bin/claat
   ```

3. Look at the result. Run this, then open `http://localhost:8000`:

   ```bash
   python3 -m http.server 8000 --directory build
   ```

4. Commit your change together with the `build/` folder.

You can skip the rebuild if you only changed `notebooks/` or the Python code in `tdei_helpers/`. Those changes reach participants as soon as they are on `main`, so try them in Colab first.

## Update the live site

The site is at [taskarcenteratuw.github.io/tdei-workshop](https://taskarcenteratuw.github.io/tdei-workshop/). It updates by itself when a change to `build/` reaches `main`. You don't need to start anything.

1. [Rebuild the site](#check-and-rebuild) and commit `build/` with your change. GitHub publishes that folder as it is and doesn't rebuild it for you.
2. Get the commit onto `main`.
3. Wait for a green tick next to the latest **Publish site** run in the [Actions tab](https://github.com/TaskarCenterAtUW/tdei-workshop/actions/workflows/publish.yml). It usually takes under a minute.
4. Refresh the page with **Cmd + Shift + R** (Mac) or **Ctrl + Shift + R** (Windows). It can take a few minutes for the new version to appear.

**If a run fails,** open it to read the error. To try again without a new commit, choose **Run workflow** on the same page.

The publishing steps are in `.github/workflows/publish.yml`.

## Freeze a version for a workshop

This makes the Colab buttons and notebooks use a fixed copy, so changes to `main` don't affect a live workshop. Replace `workshop-2027-01` with your own name.

1. Point everything to the new version:

   ```bash
   ~/.venvs/tdei/bin/python scripts/release.py --org TaskarCenterAtUW --ref workshop-2027-01
   ```

   For now, this ends with an error about a missing `CODEOWNERS` file. The changes are made before the error, so you can continue.

2. [Rebuild the site](#check-and-rebuild), then commit the changes.

3. Create the tag and push it:

   ```bash
   git tag workshop-2027-01
   ```

   ```bash
   git push origin workshop-2027-01
   ```

4. Get the commit onto `main` too, so the published guide pages open the frozen notebooks.

After the workshop, run step 1 again with `--ref main`, rebuild and commit.

## Issue certificates

Only the workshop team can create certificates that pass verification. You also need Google Chrome.

1. Copy `certificates/names.example.csv` to `certificates/private/names.csv`. Fill in each person's name and the date they finished.
2. Create the PDFs:

   ```bash
   ~/.venvs/tdei/bin/python scripts/issue_certificates.py certificates/private/names.csv
   ```

3. [Rebuild the site](#check-and-rebuild), then commit and push `certificates/issued.json` and `build/`.
4. When the site is updated, check one certificate on the verification page.
5. Send the PDFs from `certificates/private/`.

**Keep `certificates/private/` safe.** It holds names and PDFs, and Git ignores it. Back it up somewhere private, because `issued.csv` in that folder is the only record of who has which certificate. The public `issued.json` has no names.

**To cancel a certificate,** get its hash with the command below, delete the entry with that `id_hash` from `certificates/issued.json`, then rebuild and push.

```bash
printf 'id:<CERTIFICATE_ID>' | shasum -a 256
```

## Still to set up

These aren't in place yet:

- **Automatic checks.** Nothing runs on pull requests yet, so run the checks yourself.
- **Protection for `main`.** Ask for a review before merging. Anyone who can push to `main` can also add certificates to the public list.

## What each folder is for

| Folder | What's in it |
| --- | --- |
| `codelabs/` | The guide pages, one folder per module. `_template/` is the starting point for a new one |
| `notebooks/` | The Colab notebooks. `_template.ipynb` is the starting point for a new one |
| `tdei_helpers/` | Code shared by the notebooks, and `config.yaml` for web addresses and settings |
| `theme/` | Colors, fonts and logos |
| `site/` | Templates for the home page and the certificate verification page |
| `certificates/` | The certificate design and the public list used to verify certificates |
| `scripts/` | Tools to check, build, release and issue certificates |
| `data/` | A place for sample data. It's empty for now |
| `build/` | The finished site, created by `scripts/build.py`. Don't edit it |
| `.github/workflows/` | The steps GitHub runs to publish the site |

To add a module, see [CONTRIBUTING.md](CONTRIBUTING.md#add-a-new-module).
