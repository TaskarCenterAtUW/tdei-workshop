# Workshop review notes

**From:** Suresh Devalapalli
**Date:** December 24, 2026
**Status:** Draft. The work requested of the workshop team is still being refined.

## Purpose

The workshop should be self-serve, end with a certificate, and introduce the TDEI ecosystem and how to use its APIs. These notes look at it as a new developer with little knowledge of TDEI would.

**How it was reviewed:** a read-through of the six guides, the notebooks, the helper code and the certificate script, then a comparison with the [TCAT Wiki](https://taskarcenteratuw.github.io/tcat-wiki/). The notebooks were not run and the portal was not used, so live behavior is untested.

**Done so far:** Module 0 has been changed to link to the wiki, explain Google Colab, define project group, service, dataset and role, and drop screenshots the wiki already has.

## Using the TCAT Wiki

Rule: a participant should never have to leave the workshop page to finish a step. They go to the wiki only when stuck or curious.

| The workshop page has | The wiki has |
| --- | --- |
| Why the step matters, in a sentence or two | Concepts and background |
| The actions, one line each | Screenshots, every field and button |
| Workshop values (service, schema version, sample area) | General reference and troubleshooting |
| What success looks like | Variations and edge cases |

Use at most one or two links per step, each to the exact section. Module 0 is the example to follow. Addresses below are under `https://taskarcenteratuw.github.io/tcat-wiki/`.

| Module | Wiki pages to link |
| --- | --- |
| 1 | `opensidewalks/`, `opensidewalks/schema/` |
| 2 | `tdei/portal/user-manual/jobs/`, `.../jobs/osw-convert/`, `.../jobs/osw-validate/` |
| 3 | `tdei/portal/user-manual/datasets/#filtering-datasets`, `.../jobs/quality-report/` |
| 4 | `tdei/portal/user-manual/jobs/dataset-union/` |
| 5 | `workspaces/user-manual/create/`, `.../export/`, `.../review/` |

### What the wiki doesn't cover yet

General explanations for these belong in the wiki.

| ID | Gap |
| --- | --- |
| W1 | API use: no API references found in the TDEI, Workspaces, OpenSidewalks or OS-CONNECT pages. |
| W2 | Rapid and TDEI Core: both pages say "Coming soon". |
| W3 | Quality report: how to run it, but not how to read it. |
| W4 | Portal upload: no general walkthrough found, so the workshop keeps its own for now. |
| W5 | Union: the wiki describes a `Proximity` setting, while the notebook uses `snap`, `dedup` and `connect`. |
| W6 | Role name is spelled three ways: `data_generator` (Members page), `osw_data_generator` (workspace export page) and `osw-data-generator` (TDEI page). Confirm which is right. |

## Summary

The workshop can't yet be completed self-serve. A newcomer would get through Module 0 only if someone had already given them access, and would get stuck soon after.

## Blockers

| ID | Where | What stops the participant | What's needed |
| --- | --- | --- | --- |
| B1 | Module 0 | Uploading needs a project group and the `data_generator` role, which an organizer adds by hand. | Automatic enrollment. TDEI appears to have referral codes that might do this (untested). |
| B2 | Module 1 | Option B is the recommended default, but there are no datasets (`data/` is empty). Option A needs a link from the team. | At least one sample area. |
| B3 | Modules 1 and 2 | Only Option C saves a file for Module 2. A and B don't say what to carry forward. | A download step for every option, with one fixed file name. |
| B4 | Module 2 | No guidance on which service to choose, or what to enter for Schema Version and Data Source. | Exact values, or a ready-made metadata file. |
| B5 | Module 3 | "Read the quality report" is empty, and the download is commented out in the notebook. | A download step, an annotated sample report and how to interpret it. |
| B6 | Module 5 | No Workspaces link, exact steps or save instructions. | Short steps that link to the wiki, which covers creating, reviewing and exporting a workspace. Editing in Rapid still needs writing (W2). |
| B7 | Modules 4 and 5 | Module 5 suggests editing the combined network, but Module 4 only downloads it. | A step that creates the workspace from the downloaded file. The wiki documents **From File**; test it with the union output. |
| B8 | Certificate | Participants "tell a workshop helper", and the team checks completion by hand. | An automatic completion check and a way to submit the participant's name. |

The published pages also show the "TODO (workshop team)" notes to participants.

## Ambiguities by module

### 0. Get started
- "Tell a workshop helper in the chat": which chat? Self-serve needs a support address.
- Colab may warn that the notebook isn't from Google. Say that this is expected.

### 1. Select
- "Run every cell... run the cells for the other two options too" is confusing. Say "Run all".
- The map draws everything alike, so sidewalks and crossings can't be told apart. Add colors and a legend.
- "You picked your data!" appears even if no data loaded.

### 2. Prepare
- Upload can be done in the portal or from code, with no recommendation.
- No example of a successful and a failed validation.
- "Changeset" is explained only as something the participant doesn't have.
- "Your data is in TDEI!" appears whether or not anything was uploaded.

### 3. Retrieve
- The `bbox` format is missing.
- "Usually the latest one is the best" gives no way to decide when it isn't.
- Unclear which dataset to run the report on, and how long it takes.

### 4. Apply
- One connected OpenStreetMap extract is split and then rejoined. Say plainly that this simulates two sources.
- The notebook expects `my_area_osw.zip`, which may not be the file name for someone who brought OSW data.
- The "71 and 202 pieces" figures aren't for the participant's area. Say what result counts as success.
- Confirm that the participant's role can see the Services page to copy the service ID.
- What `snap`, `dedup` and `connect` change is hard to see. Have participants alter one and compare.

### 5. Workspaces
- How a workspace, a dataset and a project group relate is not explained, nor which role is needed.
- "Go to a known gap" won't work if everyone has a different area.

## Gaps against the goal (ecosystem and APIs)

| ID | Gap | Suggestion |
| --- | --- | --- |
| G1 | The workshop has no ecosystem overview. | Link to the wiki's [TDEI page](https://taskarcenteratuw.github.io/tcat-wiki/tdei/), which has role descriptions and an architecture diagram. Module 0 now does. |
| G2 | The APIs are mostly hidden behind `submit_job` and `run_job`. | For each call, show the method, parameters, a sample response and common errors, perhaps with a `curl` version. |
| G3 | No exercises. | One small task per module, such as "find a dataset in another city". These could also feed the completion check. |
| G4 | API docs are linked but not taught. The user management API is never used. | Show how to authorize and try one call in Swagger. |
| G5 | Terms arrive undefined. The README word list isn't on the site. | A glossary covering node, edge, kerb, POI, job, service, metadata and pre-release. |
| G6 | No time or prerequisites up front. | State that the steps add up to about 3 hours, and how much Python is needed. |

## Suggested order of work

1. Automatic access and a sample dataset (B1 to B3).
2. Finish Modules 3 and 5, and connect Module 4 to 5 (B5 to B7). Fill in the Module 2 values (B4).
3. Link Modules 1 to 5 to the wiki, and fill the wiki gaps (W1 to W6).
4. Build the self-serve completion check (B8).
5. Add the overview, API examples, glossary and screenshots (G1 to G6).
