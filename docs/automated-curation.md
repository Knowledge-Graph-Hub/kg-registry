---
layout: intro_doc
title: Weekly Automated Curation
---

# Weekly Automated Curation

Every Monday at 12:23 UTC, the [Weekly curation](https://github.com/Knowledge-Graph-Hub/kg-registry/actions/workflows/weekly-curation.yml)
workflow chooses ten resource pages at random, has Claude check and update each
one, and opens a single pull request. A person reviews and merges it. The
workflow never merges.

## How it works

| Job | Model | What it does |
| --- | --- | --- |
| `select` | no | Checks both credentials, then chooses the pages. |
| `curate` | yes | One agent per page, up to three at once. Each checks one page against the resource's own sites, edits it, validates it, and writes a report. |
| `publish` | no | Checks every page again, generates product pages, runs the tests, and opens the pull request. |

The choice leaves out:

- resources in `reports/curation_problems.tsv`
- pages that an open pull request is changing
- pages changed by the last 60 weekly pull requests

If an earlier weekly pull request is still open, the scheduled run skips the
week. A run started by hand goes ahead.

## What the pull request holds

- The updated resource pages and their product pages, at most two new resource
  pages for each page curated, and the cached publication references.
- A row in `reports/curation_problems.tsv` for any resource that could not be
  curated.
- In the text: what changed and what it was checked against, points for a
  person to judge under "Please check", and possible new resources that were
  not added.

Copies of products on other resources' pages are not included. The registry
build refreshes them after merging.

## Safeguards

The agent reads web pages that nobody here controls, and a page could contain
text written to mislead it. So:

- The `curate` job has no credential that can write to GitHub. It can edit only
  under `resource/`, apart from its own report, and it cannot read outside the
  checkout. Besides simple read-only commands such as `cat`, it can run only the
  two in `util/curation_agent_tools.py`: check a URL, and validate a page.
- `util/weekly_curation.py` leaves out, and names in the pull request, any page
  that fails validation, changes `id`, `category`, `creation_date`, `curators`
  or `layout`, changes a product that another page or a sync maintains, names a
  source that is not in the registry, or adds script or template code.
- Each new link is requested again by the `publish` job. Any that does not
  return 200 is listed under "Please check".
- If the tests fail, the pull request is opened as a draft.

These checks cannot tell whether a fact is right. That is what the review is for.

## Settings

Both secrets belong to the repository:

| Secret | Used for |
| --- | --- |
| `ANTHROPIC_API_KEY` | Running the agent. Usage is billed to this key. |
| `PAT_FOR_PR` | Pushing the branch and opening the pull request. It needs write access to contents and pull requests. The built-in token would not start the QC checks. |

The schedule starts as soon as the workflow file is on `main`. The schedule, the default model (`opus`) and the spending limit
(`MAX_USD_PER_PAGE`, 5 US dollars a page, so 50 for a full run of ten) are at
the top of `.github/workflows/weekly-curation.yml`. Each run's summary shows
what every page cost. The agent's instructions are in
`.github/prompts/weekly-curation.md`.

## Running it by hand

Before relying on the schedule, or after replacing a secret, try it in two steps.
First one page with no pull request, which tests the agent and its key:

```bash
gh workflow run weekly-curation.yml -f ids=chmo -f dry_run=true
```

Then one page for real, which also tests `PAT_FOR_PR`:

```bash
gh workflow run weekly-curation.yml -f ids=chmo
```

The result is in the run summary. Other inputs are `count`, for a random batch
of another size, and `model`. To stop the weekly run:

```bash
gh workflow disable weekly-curation.yml
```
