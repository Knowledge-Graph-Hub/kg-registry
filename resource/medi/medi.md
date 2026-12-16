---
activity_status: inactive
category: DataSource
creation_date: '2025-10-30T00:00:00Z'
description: MeDI (also MEDI or medic) is a dataset of medicines, diseases, indications,
  and contraindications for drug repurposing. Indications and contraindications were
  extracted from drug labels with large language models and mapped to Mondo disease
  terms. The Every Cure MATRIX Indication List repository is archived but still serves
  its releases. The medic repository that replaced it is no longer public.
domains:
- pharmacology
- drug discovery
- clinical
- drug repositioning
homepage_url: https://github.com/everycure-org/matrix-indication-list
id: medi
infores_id: medi
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: MeDI
products:
- category: ProcessProduct
  description: Former GitHub repository for MeDI/medic medicines, diseases, indications,
    and contraindications data and processing code
  format: http
  id: medi.github
  name: medic GitHub Repository
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_url: https://github.com/marcello-deluca/medic
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dailymed
  - relation_type: prov:wasInformedBy
    source: mondo
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: Product
  description: Final known medic release of the MeDI dataset and related regulatory source
    extracts
  format: http
  id: medi.release
  name: MEDI Dataset Releases
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_url: https://github.com/marcello-deluca/medic/releases/tag/v1.0.1
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: Product
  description: Matrix indication list spreadsheet from the medic v1.0.1 release
  format: xlsx
  id: medi.matrix_indication_list
  latest_version: v1.0.1
  name: Matrix Indication List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 2173559
  product_url: https://github.com/marcello-deluca/medic/releases/download/v1.0.1/matrix_indication_list.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: dailymed
  - relation_type: prov:used
    source: mondo
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: Product
  description: Flexible drug list CSV from the medic v1.0.1 release
  format: csv
  id: medi.drug_list_flexible
  latest_version: v1.0.1
  name: MeDI Flexible Drug List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 4428523
  product_url: https://github.com/marcello-deluca/medic/releases/download/v1.0.1/drug_list_flexible.csv
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: dailymed
  - relation_type: prov:wasInformedBy
    source: rxnorm
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: Product
  description: Stringent drug list CSV from the medic v1.0.1 release
  format: csv
  id: medi.drug_list_stringent
  latest_version: v1.0.1
  name: MeDI Stringent Drug List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 3672087
  product_url: https://github.com/marcello-deluca/medic/releases/download/v1.0.1/drug_list_stringent.csv
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: dailymed
  - relation_type: prov:wasInformedBy
    source: rxnorm
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: Product
  description: EMA regulatory source extract from the medic v1.0.1 release
  format: xlsx
  id: medi.ema
  latest_version: v1.0.1
  name: MeDI EMA Extract
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 507869
  product_url: https://github.com/marcello-deluca/medic/releases/download/v1.0.1/ema.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: ema
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: Product
  description: PMDA regulatory source extract from the medic v1.0.1 release
  format: xlsx
  id: medi.pmda
  latest_version: v1.0.1
  name: MeDI PMDA Extract
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 569703
  product_url: https://github.com/marcello-deluca/medic/releases/download/v1.0.1/pmda.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: pmda
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: Product
  description: FDA Orange Book regulatory source extract from the medic v1.0.1 release
  format: xlsx
  id: medi.orangebook
  latest_version: v1.0.1
  name: MeDI Orange Book Extract
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 924266
  product_url: https://github.com/marcello-deluca/medic/releases/download/v1.0.1/orangebook.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: fda-orange-book
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link no
    longer works.
- category: ProcessProduct
  description: Archived Every Cure MATRIX Indication List repository. It holds the
    processing code and the releases up to v1.4.1, which can still be downloaded.
  format: http
  id: medi.legacy_github
  name: Archived MATRIX Indication List Repository
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_url: https://github.com/everycure-org/matrix-indication-list
  warnings:
  - The repository is archived. It points users to the medic repository, which is no
    longer public.
- category: Product
  description: Drug indications extracted from US, European, and Japanese regulatory
    sources and mapped to Mondo disease terms, from the v1.4.1 release of the archived
    MATRIX Indication List repository.
  format: xlsx
  id: medi.indication_list
  latest_version: v1.4.1
  name: MATRIX Indication List v1.4.1
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 2139846
  product_url: https://github.com/everycure-org/matrix-indication-list/releases/download/v1.4.1/indicationList.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: dailymed
  - relation_type: prov:wasDerivedFrom
    source: ema
  - relation_type: prov:wasDerivedFrom
    source: pmda
  - relation_type: prov:used
    source: mondo
- category: Product
  description: Drug contraindications extracted from DailyMed product labels and mapped
    to Mondo disease terms, from the v1.4.1 release of the archived MATRIX Indication
    List repository.
  format: xlsx
  id: medi.contraindication_list
  latest_version: v1.4.1
  name: MATRIX Contraindication List v1.4.1
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 759527
  product_url: https://github.com/everycure-org/matrix-indication-list/releases/download/v1.4.1/contraindicationList.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: dailymed
  - relation_type: prov:used
    source: mondo
- category: Product
  description: Curated TSV catalog of drug-disease indications classified as disease-modifying,
    symptomatic, or non-indications
  format: tsv
  id: pharmacotherapydb.indications
  name: PharmacotherapyDB Indications TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pharmacotherapydb
  product_file_size: 76754
  product_url: https://raw.githubusercontent.com/dhimmel/indications/gh-pages/catalog/indications.tsv
  secondary_source:
  - relation_type: prov:used
    source: doid
  - relation_type: prov:used
    source: drugbank
  - relation_type: prov:wasInformedBy
    source: labeledin
  - relation_type: prov:wasInformedBy
    source: medi
  - relation_type: prov:wasInformedBy
    source: ehrlink
  - relation_type: prov:wasInformedBy
    source: predict
repository: https://github.com/everycure-org/matrix-indication-list
taxon:
- NCBITaxon:9606
warnings:
- The medic repository returned HTTP 404 when checked on 2026-12-16, so the v1.0.1 files
  listed here cannot be downloaded from their original location.
---
# MeDI (MATRIX Indication List)

## Overview

MeDI (MATRIX Indication List) provides structured drug-indication and drug-contraindication relationships for drug repurposing research. It began in an Every Cure repository and later moved to a repository named `medic`.

## Availability

- **Every Cure repository:** [everycure-org/matrix-indication-list](https://github.com/everycure-org/matrix-indication-list) is archived and marked as deprecated. Its last release, v1.4.1 (2025-10-29), can still be downloaded. It has 10,224 indication rows, each marked with the agency it came from (FDA, EMA, or PMDA), and 3,981 contraindication rows.
- **medic repository:** `marcello-deluca/medic` returned HTTP 404 when checked on 2026-12-16, and no public replacement from its author or from Every Cure was found. Release v1.0.1 was published there.
- **Other copies:** an unofficial copy of the `medic` code and data is at [shiva-shk/medic](https://github.com/shiva-shk/medic). It carries the original CC0 1.0 license and commit history through July 2026. Five of its drug and regulatory files are the same size as the v1.0.1 release files listed above, but their contents were not compared.

Every Cure publishes a separate, manually curated indications list. See the [Every Cure Knowledge Graph](../everycure-kg/everycure-kg.html) page.

## Data Content

MEDI includes:
- Drug indications extracted from DailyMed product labels
- Drug contraindications identified from safety information
- Mappings to standardized disease ontology terms (MONDO)
- Ground truth datasets for training predictive models

## Extraction Methodology

The dataset is generated through:
- Automated extraction from FDA DailyMed using LLMs
- Integration with EMA (European Medicines Agency) and PMDA (Pharmaceuticals and Medical Devices Agency) indications data
- Systematic normalization and mapping to MONDO ontology terms
- Quality control and validation processes

## Use Cases

MEDI serves as:
- Training data for drug repurposing prediction models
- Reference dataset for validating computational drug repositioning approaches
- Source of structured drug-disease relationships for knowledge graphs
- Ground truth for evaluating machine learning models in pharmacology

## Technical Implementation

The project uses:
- Jupyter Notebooks for data processing pipelines
- Automated data ingestion from DailyMed, EMA, and PMDA sources
- MONDO ontology integration for disease term standardization
- Versioned releases on GitHub

## Developed By

Every Cure organization, with primary development by Marcello DeLuca and contributors.

## Access

The v1.4.1 release files can be downloaded from the archived Every Cure repository. No further releases are expected there.
