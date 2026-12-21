---
layout: intro_doc
title: Data Sources
---

# Data Sources

KG-Registry is curated by hand, but it would be much thinner without the
registries, catalogs and release feeds listed here. Scripts read metadata from
each of them and fold it into our Resource pages. This page credits those
projects, says what we take from each one and where it shows up, and gives
the license and preferred citation for that metadata.

If you reuse KG-Registry content that came from one of these sources, please
credit the source as well as KG-Registry.

## At a glance

| Source | What we take | Where it shows up | When it runs |
| --- | --- | --- | --- |
| [OBO Foundry](#obo-foundry) | Ontology metadata | Whole Resource pages in the `obo-foundry` collection | Every build |
| [FRINK / Proto-OKN registry](#frink--proto-okn-registry) | Knowledge graph metadata and query endpoints | Whole Resource pages for OKN graphs, plus SPARQL and TPF products | Every build |
| [KG-Bioportal](#kg-bioportal) | KGX transforms of BioPortal ontologies | One graph Product on each matching ontology page | Every build |
| [Monarch Initiative](#monarch-initiative) | QC counts for the Monarch KG | Node/edge counts, predicates and node categories on the `kg-monarch` page | Every build |
| [Biolink Information Resource Registry](#biolink-information-resource-registry-infores) | Infores identifiers and provenance links | `infores_id`, `original_source`, and stub pages for missing resources | Every build (stubs on demand) |
| [PKS resource mappings](#pks-resource-mappings) | KG-Registry ↔ infores mappings | Which `infores_id` goes on which page | Every build |
| [NCATS Biomedical Data Translator](#ncats-biomedical-data-translator) | KGX release listings | Products on the `translator` page | On demand |
| [Semantic Farm](#semantic-farm) | Identifier prefixes | `semantic_farm_prefixes` and links in the External IDs card | On demand |
| [SciCrunch / RRID](#scicrunch-resource-identification-portal) | Research Resource Identifiers | `rrid` and links in the External IDs card | On demand |
| [OBO Community Health](#obo-community-health) | GitHub-to-ORCID mappings | `orcid` on contacts | On demand |
| [Publication metadata](#publication-metadata) | Titles, authors, journals, years | Checked and filled-in `publications` entries | On demand |
| [NCBI Taxonomy](#ncbi-taxonomy) | Taxon hierarchy | Taxon filter on the home page | Optional, off by default |

"Every build" means the step runs in `make all`, which rebuilds the registry
after changes reach `main`. "On demand" steps are run by a maintainer.

## What the syncs never do

- **Overwrite local curation silently.** The page-creating syncs merge
  conservatively. The OBO Foundry and FRINK syncs record what they last wrote,
  so local edits win over upstream changes, and clashes are reported.
- **Write to `registry/` directly.** They edit the source pages under
  `resource/`; the files in `registry/` are rebuilt from those.
- **Remove what curators added.** A sync may drop or replace only what it wrote
  itself, such as a KG-Bioportal product whose transform has failed, or the
  Translator release list.

---

## OBO Foundry

- **Homepage:** <https://obofoundry.org>
- **Maintained by:** the [OBO Foundry](https://obofoundry.org) operations committee and community ([repository](https://github.com/OBOFoundry/OBOFoundry.github.io))
- **We read:** <https://obofoundry.org/registry/ontologies.yml>
- **What we take:** for every active ontology, its name, description, homepage,
  repository, license, activity status, contacts, domain, dependencies and
  download products. Each
  becomes (or updates) a Resource page in the `obo-foundry` collection.
  Inactive, orphaned and obsolete ontologies are skipped.
- **License of this metadata:** [CC0 1.0](https://github.com/OBOFoundry/OBOFoundry.github.io/blob/master/LICENSE.md) (the registry data; the site code is BSD-3-Clause). Each ontology keeps its own license, which we record on its page.
- **How to cite:** no single citation is requested for the registry. The project overview papers are Smith et al. (2007), *Nat Biotechnol*, [doi:10.1038/nbt1346](https://doi.org/10.1038/nbt1346), and Jackson et al. (2021), "OBO Foundry in 2021", *Database*, [doi:10.1093/database/baab069](https://doi.org/10.1093/database/baab069). Cite individual ontologies as their own pages ask.
- **Cache:** `cache/obo_foundry_cache.yml` records when it was fetched (`fetched_at`) and is refetched after 24 hours. The file's own date is not used, because a fresh checkout resets it.
- **Maintainers:** `util/sync_obo_foundry.py`, `make sync-obo-foundry`.
  Details in [OBO Foundry Synchronization](obo-foundry-sync.html).

## FRINK / Proto-OKN registry

- **Homepage:** <https://registry.okn.us> (registry), <https://www.proto-okn.net> (Proto-OKN program)
- **Maintained by:** the FRINK team at [RENCI](https://renci.org), as part of the NSF-led Proto-OKN program ([repository](https://github.com/frink-okn/okn-registry))
- **We read:** <https://raw.githubusercontent.com/frink-okn/okn-registry/main/docs/registry/kgs.yaml>
- **What we take:** for each registered graph, its name, description, homepage,
  contacts and domains, plus its SPARQL and Triple Pattern Fragments endpoints
  as products. Graphs become Resource pages of category
  `KnowledgeGraph` in the `okn` collection. Existing pages are merged
  conservatively, so hand-curated products and fields stay: the sync records
  what FRINK said last time in `cache/frink_sync_state.yml`, and a field takes
  the FRINK value only when FRINK changed it since then. Fields that differ on
  both sides keep the local value and are listed in
  `reports/frink_sync_conflicts.tsv`. Contacts already on a page (matched by
  name or email) are kept as they are. A graph with no homepage in FRINK gets
  its OKN registry page (`https://registry.okn.us/registry/kgs/<FRINK shortname>/`), which
  also replaces the old `frink.renci.org` fallback the sync used to write.
- **License of this metadata:** none stated for the registry. Each graph entry carries its own `license` URL. The sync does not copy it yet; curators add it to the page's `license` block.
- **How to cite:** none requested. Cite the individual graphs as their pages describe.
- **Cache:** `cache/frink_registry_cache.yaml` records when it was fetched (`fetched_at`) and is refetched after 24 hours. The file's own date is not used, because a fresh checkout resets it.
- **Maintainers:** `util/sync_frink.py`, `make sync-frink` (`make sync-frink-seed-state` to reset the baseline).

## KG-Bioportal

- **Homepage:** <https://ncbo.github.io/kg-bioportal/graphs/>
- **Maintained by:** Lawrence Berkeley National Laboratory with the [National Center for Biomedical Ontology](https://www.bioontology.org) (NCBO), whose [BioPortal](https://bioportal.bioontology.org) supplies the ontologies
- **We read:** the `onto_stats.yaml` manifest attached to the latest release of
  <https://github.com/ncbo/kg-bioportal>.
- **What we take:** for each ontology that was transformed successfully *and*
  already has a KG-Registry page, one graph Product pointing at its KGX archive.
  We never create pages from this source; KG-Bioportal itself draws on
  KG-Registry, so that would be circular.
- **License of this metadata:** none for the manifest as a whole. Each ontology's license is passed through from BioPortal or the ontology itself ([README](https://github.com/ncbo/kg-bioportal#readme)); the code is BSD-3-Clause. BioPortal content is also subject to the [BioPortal terms of use](https://www.bioontology.org/terms/).
- **How to cite:** none requested for KG-Bioportal. For BioPortal, see [NCBO's citation guidance](https://www.bioontology.org/citing-ncbo/).
- **Cache:** `cache/kg_bioportal_cache.yaml` records when it was fetched (`fetched_at`) and is refetched after 24 hours. The file's own date is not used, because a fresh checkout resets it.
- **Maintainers:** `util/sync_kg_bioportal.py`, `make sync-kg-bioportal`.
  Details in [KG-Bioportal Synchronization](kg-bioportal-sync.html).

## Monarch Initiative

- **Homepage:** <https://monarchinitiative.org>
- **We read:** the Monarch KG QC reports,
  <https://data.monarchinitiative.org/monarch-kg/latest/qc/node_report.parquet>
  and `edge_report.parquet`.
- **What we take:** total node and edge counts, the distinct predicates, and the
  distinct node categories, written onto the graph products of the
  [`kg-monarch`](../resource/kg-monarch/kg-monarch.html) page. The reports are
  re-read only when they change upstream.
- **License of this metadata:** none stated for the QC reports themselves. Monarch KG data keep the licenses of their original sources; see the [Monarch data terms](https://monarchinitiative.org/kg/terms).
- **How to cite:** Putman et al. (2024), "The Monarch Initiative in 2024: an analytic platform integrating phenotypes, genes and diseases across species", *Nucleic Acids Res* 52(D1):D938–D949, [doi:10.1093/nar/gkad1082](https://doi.org/10.1093/nar/gkad1082) ([Monarch citation guidance](https://monarchinitiative.org/kg/citation)).
- **Maintainers:** `src/kg_registry/ingests/kg-monarch/kg-monarch.py`,
  `make ingest-kg-monarch`.

## Biolink Information Resource Registry (infores)

- **Homepage:** <https://biolink.github.io/information-resource-registry/>
- **Maintained by:** the Biolink Model team, for the NCATS Biomedical Data Translator ([repository](https://github.com/biolink/information-resource-registry))
- **We read:** <https://biolink.github.io/information-resource-registry/infores_catalog.yaml>
- **What we take:** the infores identifier for each matched Resource and Product
  (`infores_id`), and the catalog's "consumes" relationships, which become
  `original_source` links. On request, catalog entries with no KG-Registry page
  can be turned into stub pages.
- **License of this metadata:** [Apache-2.0](https://github.com/biolink/information-resource-registry/blob/main/LICENSE) (the repository license; no separate data license is given).
- **How to cite:** none requested.
- **Maintainers:** `util/populate_infores_ids.py` (runs inside the registry
  build; `make populate-infores-ids`), `util/create_infores_stubs.py`
  (`make create-infores-stubs`).

## PKS resource mappings

- **Homepage:** <https://github.com/matentzn/pks-resource>
- **Maintained by:** Nico Matentzoglu. The repository describes itself as a provisional home that will move.
- **We read:** <https://raw.githubusercontent.com/matentzn/pks-resource/refs/heads/main/mappings/kgregistry-infores.sssom.tsv>
- **What we take:** the SSSOM mapping table that says which infores identifier
  corresponds to which KG-Registry id. It decides where the infores values above
  are written.
- **License of this metadata:** CC-BY-4.0, as stated in the mapping file's SSSOM header.
- **Maintainers:** read by `util/populate_infores_ids.py` and
  `util/create_infores_stubs.py`.

## NCATS Biomedical Data Translator

- **Homepage:** <https://ncats.nih.gov/research/research-activities/translator>
- **Maintained by:** the Translator data ingest working group; the release listings are served by [KGX Storage](https://github.com/NCATSTranslator/translator-ingests-ui)
- **We read:** <https://kgx-storage.ci.transltr.io/releases/latest-release-summary.json>
  and the `graph-metadata.json` file of each release.
- **What we take:** the current Translator KGX releases, as products on the
  [`translator`](../resource/translator/translator.html) page, each with the
  description, version and license given in its release metadata. This sync
  owns the `translator.*.graph` products and rebuilds them on each run; products
  that belong to other resources are kept as they are.
- **License of this metadata:** none stated for the release listing. Each release's `graph-metadata.json` describes the terms of each upstream source. We record a license on a single-source product when the file gives both a name and a URL for it, and none on the aggregate graphs.
- **How to cite:** none requested for the release feed. The program's public-release paper is Fecho et al. (2025), "Announcing the Biomedical Data Translator: Initial Public Release", *Clin Transl Sci*, [doi:10.1111/cts.70284](https://doi.org/10.1111/cts.70284).
- **Cache:** `cache/translator_release_cache.json` records when it was fetched (`fetched_at`) and is refetched after 24 hours. The file's own date is not used, because a fresh checkout resets it.
- **Maintainers:** `util/sync_translator.py`, `make sync-translator`.

## Semantic Farm

- **Homepage:** <https://semantic.farm>
- **Maintained by:** the Institute of Inorganic Chemistry at RWTH Aachen University (contact: Charles Tapley Hoyt), on the [Bioregistry](https://github.com/biopragmatics/bioregistry) codebase
- **We read:** <https://semantic.farm/api/registry>
- **What we take:** the identifier prefixes Semantic Farm registers for each
  resource, recorded as `semantic_farm_prefixes` and linked from each page's
  External IDs card. Semantic Farm currently shares its prefixes with the
  [Bioregistry](https://bioregistry.io). A prefix often differs from our id,
  because our ids name pages, not namespaces.
- **License of this metadata:** the manually curated parts are [CC0 1.0](https://semantic.farm/download); parts aggregated from other registries keep their original licenses (listed on Semantic Farm's [acknowledgements page](https://semantic.farm/acknowledgements)). The prefixes we record come from the curated part.
- **How to cite:** Hoyt et al. (2022), "Unifying the identification of biomedical entities with the Bioregistry", *Sci Data* 9:714, [doi:10.1038/s41597-022-01807-3](https://doi.org/10.1038/s41597-022-01807-3) ([as requested](https://semantic.farm/acknowledgements)).
- **Maintainers:** `util/populate_semantic_farm_prefixes.py`,
  `make populate-semantic-farm`. Details in
  [Semantic Farm Synchronization](semantic-farm-sync.html).

## SciCrunch Resource Identification Portal

- **Homepage:** <https://rrid.site> (RRID Portal), <https://rrids.org>
- **Maintained by:** [RRIDs.org](https://rrids.org), a nonprofit that owns the identifiers; SciCrunch runs the portal and resolver under agreement with it
- **We read:** the open RRID resolver (`https://scicrunch.org/resolver/RRID:<id>.json`)
  and, with an API key, the SciCrunch search API.
- **What we take:** the RRID of each matched resource (`rrid`), written only when
  the resolver's landing page and name agree with our page. Unconfirmed
  candidates are listed for review instead.
- **License of this metadata:** RRIDs are free to cite, resolve and reuse ([RRIDs.org](https://rrids.org)); the portal's records fall under the [SciCrunch terms](https://scicrunch.org/page/terms).
- **How to cite:** cite a resource by name with its RRID, e.g. "ImageJ (RRID:SCR_003070)" ([RRID citation guidance](https://rrids.org/find-and-cite)).
- **Maintainers:** `util/populate_rrids.py`, `make populate-rrids`.

## OBO Community Health

- **Homepage:** <https://github.com/cthoyt/obo-community-health>
- **Maintained by:** Charles Tapley Hoyt ([site](https://cthoyt.github.io/obo-community-health))
- **We read:** <https://raw.githubusercontent.com/cthoyt/obo-community-health/main/data/contacts_table.tsv>
- **What we take:** a mapping from GitHub handles to ORCID identifiers, used to
  add `orcid` to contacts that list a GitHub handle.
- **License of this metadata:** [MIT](https://github.com/cthoyt/obo-community-health/blob/main/LICENSE) (the repository license; the table is derived from OBO Foundry metadata and GitHub).
- **Maintainers:** `util/populate_orcid.py`.

## Publication metadata

- **Tool:** [linkml-reference-validator](https://github.com/linkml/linkml-reference-validator)
- **Services it reads:** the [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) for DOIs, falling back to [DataCite](https://datacite.org) (and Zenodo for Zenodo records), and [NCBI E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/) for PubMed IDs
- **What we take:** title, authors, journal and year for each publication DOI or
  PMID on a Resource page, plus the abstract or open-access text where available.
  These are cached in `references_cache/`, used to check the page's
  `publications` entries, and used to fill in missing fields.
- **License of this metadata:** Crossref bibliographic metadata (titles, authors, journals, dates) is [CC0](https://www.crossref.org/documentation/retrieve-metadata/), and NCBI [places no restrictions](https://www.ncbi.nlm.nih.gov/home/about/policies/) on its own data. The cache in `references_cache/` also holds abstracts and, for some open-access papers, full text; those remain under their publishers' or authors' copyright and are not covered by KG-Registry's CC0 waiver. Please cite the publications themselves, not this cache.
- **Maintainers:** `make cache-publication-references`,
  `util/populate_publication_citations.py`. Details in
  [Reference Validation](reference-validation.html).

## NCBI Taxonomy

- **Homepage:** <https://www.ncbi.nlm.nih.gov/taxonomy>
- **What we take:** when the build is run with `TAXON_MAPPING_USE_OAKLIB=yes`,
  the NCBI Taxonomy hierarchy (through the NCBITaxon ontology and
  [OAK](https://github.com/INCATools/ontology-access-kit)) is used to work out
  which taxa fall under the home page's taxon filters. This is off by default.
- **License of this metadata:** NCBI [places no restrictions](https://www.ncbi.nlm.nih.gov/home/about/policies/) on its data; the [NCBITaxon ontology](https://obofoundry.org/ontology/ncbitaxon.html) is listed as CC0 1.0.
- **How to cite:** Schoch et al. (2020), "NCBI Taxonomy: a comprehensive update on curation, resources and tools", *Database* baaa062, [doi:10.1093/database/baaa062](https://doi.org/10.1093/database/baaa062).

---

## Adding a source

When a new sync or ingest is added, add a section here: who maintains the
source, what we take, where it shows up, its license and citation, and the
script and make target. Add a row to the table at the top as well.
