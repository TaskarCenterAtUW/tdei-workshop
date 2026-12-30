# Contributing

Thanks for helping build the TDEI workshop. This guide keeps the modules consistent.

## Add a new module

1. Copy `codelabs/_template/module.md` to `codelabs/0N-short-name/0N_short_name.md`.
2. Copy `notebooks/_template.ipynb` to `notebooks/0N_short_name.ipynb`.
3. Give the codelab a unique `id:` (for example `tdei-03-retrieve`). The id becomes the page address.
4. [Check your work and rebuild the site](MAINTAINING.md#check-and-rebuild).
5. Open a pull request.

## Writing rules

- **One step, one idea.** Aim for 2–7 minutes per step. Set `Duration:` honestly, as minutes:seconds (for example `5:00`).
- **Codelab steps and notebook sections match** by name and order.
- **The notebook is the source of truth for code.** The codelab explains and shows short snippets only.
- **End every module with a milestone**: a short closing step in the codelab and `milestone(...)` in the notebook.
- **Every API step has a fallback** that loads saved data from `data/`, so nobody gets stuck.
- **Plain language.** Short sentences. Explain a term the first time it appears.

## Secrets

- Never write a key, password or token in a notebook, codelab or commit.
- Notebooks sign in only through `connect()` or `load_login()`, which read `TDEI_USERNAME` and `TDEI_PASSWORD` from Colab Secrets, or ask for them.
- Never print the login or the access token.
- Don't send an API key. TDEI rejects uploads and quality reports that come with one.
- Clear all outputs before committing (Colab: **Edit > Clear all outputs**). `scripts/check_notebooks.py` reports any that are left.

## Write for newcomers

- Assume the reader has never heard of TDEI. Explain each new term in one plain sentence, under **New words in this module**.
- When you ask for something from the portal, such as a Project Id, say what it is, where to find it and why it's needed.
- Link to the TCAT Wiki for more detail. Nobody should have to leave the page to finish a step.

## Values that change

- TDEI URLs and links live only in `tdei_helpers/config.yaml`.
- Notebooks call the TDEI API with the generated library, `tdei_client`. Above each call, a table names the function and the API address it uses.
- Never edit `tdei_client/` by hand. When the TDEI API changes, run `python scripts/generate_client.py` to create it again from TDEI's Swagger file. GitHub also checks every Monday and opens a pull request if something changed ([`update-client.yml`](.github/workflows/update-client.yml)).
- In codelab text, use tokens: `{{WIKI_URL}}`, `{{PORTAL_URL}}`, `{{USER_API_DOCS_URL}}`, `{{DATA_API_DOCS_URL}}`, `{{COLAB_BASE}}`.
- To change the GitHub org or freeze a release, run `scripts/release.py` (see [MAINTAINING.md](MAINTAINING.md)).

## Brand

Follow the TDEI Brand Guidelines (summary in `theme/README.md`): brand colors through the CSS variables in `theme/tdei-theme.css`, Montserrat for titles, Open Sans for body text, no gradients, no emojis in headings or buttons.

## Screenshots

- Save them as PNG in the module's `img/` folder, for example `codelabs/00-get-started/img/`.
- Start the file name with the step number, for example `04-dashboard.png`.
- Show one in a step with `![What the screenshot shows](img/04-dashboard.png)`.
- To replace a placeholder, save your screenshot over it with the same file name, then rebuild.
- Hide API keys, email addresses and names before you save the file.

## Accessibility

- Every screenshot has alt text describing what it shows.
- Do not rely on color alone; say "the green box" only if the box also has a label.
- Theme changes must keep text contrast at WCAG AA (4.5:1).
- Link text says where it goes ("TDEI API docs"), not "click here".

## Helper library

Shared code goes in `tdei_helpers/`, not copied between notebooks. Bump `__version__` and the `version` in `pyproject.toml` when you change behaviour.
