# Semantic Farm Synchronization

This document describes how KG-Registry records the prefixes that
[Semantic Farm](https://semantic.farm/registry/) assigns to its resources.

## Overview

Semantic Farm is a prefix registry and metaregistry built on the Bioregistry
codebase, with a scope wider than the life sciences. At present it carries
the same prefixes as the [Bioregistry](https://bioregistry.io), so every value
recorded here is also a Bioregistry prefix.

The sync is an annotation pass over existing Resource pages. For each match it
adds a `semantic_farm_prefixes` list to the page's frontmatter. The resource
page shows each prefix in its External IDs card as a link to
`https://semantic.farm/registry/<prefix>`, and the Turtle export emits the same
links as `rdfs:seeAlso`.

## KG-Registry ids are not prefixes

A Resource `id` names its KG-Registry page and nothing more. It is not a
namespace for the resource's own identifiers, so it often differs from the
resource's prefix elsewhere: `mgd` has the prefix `mgi`, `orphanet` has
`orpha`, and `ctd` has `ctd.chemical`, `ctd.disease` and `ctd.gene`. A
resource may have several prefixes, one per identifier space it mints.

The reverse also happens. An id can equal an unrelated Semantic Farm prefix:
our `geo` is the Geographical Entity Ontology, while Semantic Farm's `geo` is
NCBI GEO (recorded here on `gene-expression-omnibus`). So an equal id is never
enough on its own.

## Files

- `util/populate_semantic_farm_prefixes.py`: the sync script
- `util/semantic_farm_overrides.yaml`: curated include/exclude decisions
- `reports/semantic_farm_candidates.tsv`: review worklist written after every full run
- `cache/semantic_farm_registry.json`: cached registry download (not committed, about 11 MB)

## Usage

```bash
# Download the current registry and sync
make populate-semantic-farm

# Preview with the cached registry, without writing pages
make populate-semantic-farm-dry-run

# One resource only
uv run python util/populate_semantic_farm_prefixes.py --resource ctd
```

The source is the API endpoint `https://semantic.farm/api/registry`. It returns
raw records: top-level `homepage` and `name` are often empty, and the values
sit in each source's sub-record (`obofoundry`, `miriam`, `fairsharing` and so
on), so the script reads all of them.

## Matching

A prefix is written automatically when one of these holds:

- **Same id**, and at least one of: a shared homepage host (generic hosts such
  as `github.com` are ignored), the same repository URL, an OBO Foundry record
  with the same id on an `obo-foundry` page, a shared FAIRsharing ID, or one of
  the entry's names or synonyms equal to the resource's name or a synonym.
  The bare prefix spelling does not count as a name here, because acronyms
  collide.
- **Family prefix** `<id>.<something>` (e.g. `civic.gid`), with a shared
  homepage host, repository, or name.
- **Shared FAIRsharing ID**, for any prefix.

Everything else goes to the review report with one of these statuses:

| Status | Meaning |
| --- | --- |
| `likely` | Homepage host and name agree, but the prefix differs from the id. Usually right; review and add to `include`. |
| `candidate` | Weaker evidence, such as a shared host alone. |
| `deprecated` | Would match, but Semantic Farm marks the prefix deprecated. Not written. |
| `existing_not_in_registry` / `override_not_in_registry` | A recorded or curated prefix is no longer in the registry. |

To accept a reported row, add the pair under `include:` in
`util/semantic_farm_overrides.yaml`. To silence a wrong match, add it under
`exclude:` with a comment that says why. Then run the sync again.

## Re-running

The sync only adds. Prefixes already on a page are kept, including hand-curated
ones, and new prefixes are appended to the existing list. Each page that gains a
prefix has its `last_modified_date` set to the day of the run. Pages are edited
by text splice, so no other line changes.
