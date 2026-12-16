---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: http://people.dbmi.columbia.edu/~chw7007/
  label: Columbia University Department of Biomedical Informatics - Weng Lab
creation_date: '2025-11-04T00:00:00Z'
description: The Columbia Open Health Data (COHD) API provides access to observed
  clinical frequencies and co-occurrence frequencies from electronic health records
  at Columbia University Medical Center. The database contains counts and frequencies
  of conditions, procedures, drug exposures, and patient demographics from the OHDSI
  common data model, along with statistical associations between clinical concepts.
  To protect patient privacy, all concepts where count ≤10 were excluded and counts
  were randomized using Poisson distribution. COHD offers multiple datasets including
  5-year (2013-2017) and lifetime data, both in hierarchical and non-hierarchical
  forms, plus beta temporal co-occurrence data.
domains:
- clinical
- biomedical
- public health
- precision medicine
- electronic health records
homepage_url: https://cohd-api.ci.transltr.io/
id: cohd
infores_id: cohd
last_modified_date: '2026-09-23T00:00:00Z'
layout: resource_detail
name: Columbia Open Health Data (COHD)
products:
- category: ProgrammingInterface
  connection_url: https://cohd-api.ci.transltr.io/api
  description: RESTful API providing programmatic access to clinical concept frequencies,
    co-occurrences, and associations with JSON output
  format: http
  id: cohd.api
  name: COHD API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cohd
  product_url: https://cohd-api.ci.transltr.io/
- category: GraphicalInterface
  description: Interactive web interface for exploring clinical concept frequencies
    and associations
  format: http
  id: cohd.portal
  name: COHD Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cohd
  product_url: https://cohd-api.ci.transltr.io/
- category: ProcessProduct
  description: Python Jupyter notebooks demonstrating COHD API usage and analysis
    workflows
  format: http
  id: cohd.notebooks
  name: COHD API Examples
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cohd
  product_file_size: 2834847
  product_url: https://github.com/WengLab-InformaticsResearch/cohd_api/blob/master/notebooks/COHD_API_Example.ipynb
- category: DocumentationProduct
  description: COHD about page describing the datasets, privacy-preserving counts,
    OMOP standard concepts, and collaborating groups
  format: http
  id: cohd.docs
  name: COHD Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cohd
  product_url: https://cohd-api.ci.transltr.io/about.html
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Columbia Open Health Data (COHD) distributed
    via the NCATS Translator release site (release 1.0.2; source version 2024-11-25;
    Biolink 4.4.4; Node Normalizer data 2025sep1).
  edge_count: 84
  format: kgx-jsonl
  id: translator.cohd.graph
  latest_version: 1.0.2
  name: Translator COHD KGX Graph
  node_count: 86
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/cohd/latest/
  versions:
  - 1.0.2
  - cohd_2024-11-25_18c67695_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: Aggregated KGX JSONL graph package combining 29 Translator release sources
    (release 1.0.4; Biolink 4.4.4; Node Normalizer data 2025sep1).
  edge_count: 28935121
  format: kgx-jsonl
  id: translator.translator_kg.graph
  latest_version: 1.0.4
  name: Translator Aggregate KGX Graph
  node_count: 1791278
  original_source:
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: go-cam
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: pathbank
  - relation_type: prov:hadPrimarySource
    source: semmeddb
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/translator_kg/latest/
  versions:
  - 1.0.4
  - 1bc59421ea9c
- category: GraphProduct
  description: 'COHD Automat: per-source KGX knowledge graph download (Biolink 4.2.1).'
  format: kgx-jsonl
  id: automat.cohd
  name: COHD_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/COHD_Automat/
- category: GraphicalInterface
  description: JSON index of the ARS production relay server and its registered agent endpoints.
  format: http
  id: ars.portal
  name: ARS Production Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ars
  - relation_type: prov:wasInformedBy
    source: aragorn
  - relation_type: prov:wasInformedBy
    source: arax
  - relation_type: prov:wasInformedBy
    source: cqs
  - relation_type: prov:wasInformedBy
    source: molepro
  - relation_type: prov:wasInformedBy
    source: cam-kp
  - relation_type: prov:wasInformedBy
    source: openpredict
  - relation_type: prov:wasInformedBy
    source: cohd
  - relation_type: prov:wasInformedBy
    source: icees-kg
  - relation_type: prov:wasInformedBy
    source: genetics-kp
  - relation_type: prov:wasInformedBy
    source: connections-hypothesis-kp
  - relation_type: prov:wasInformedBy
    source: biothings-explorer
  product_url: https://ars-prod.transltr.io/
- category: ProgrammingInterface
  connection_url: https://ars-prod.transltr.io/ars/api
  description: TRAPI-compatible ARS endpoint for asynchronous query submission.
  format: http
  id: ars.api
  is_public: true
  name: ARS API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ars
  - relation_type: prov:wasInformedBy
    source: aragorn
  - relation_type: prov:wasInformedBy
    source: arax
  - relation_type: prov:wasInformedBy
    source: cqs
  - relation_type: prov:wasInformedBy
    source: molepro
  - relation_type: prov:wasInformedBy
    source: cam-kp
  - relation_type: prov:wasInformedBy
    source: openpredict
  - relation_type: prov:wasInformedBy
    source: cohd
  - relation_type: prov:wasInformedBy
    source: icees-kg
  - relation_type: prov:wasInformedBy
    source: genetics-kp
  - relation_type: prov:wasInformedBy
    source: connections-hypothesis-kp
  - relation_type: prov:wasInformedBy
    source: biothings-explorer
  product_url: https://ars-prod.transltr.io/ars/api/
- category: ProcessProduct
  description: Source code and templates implementing Curated Query Service inference logic.
  format: http
  id: cqs.code
  name: CQS Source Repository
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cqs
  - relation_type: prov:wasInformedBy
    source: aragorn
  - relation_type: prov:wasInformedBy
    source: cohd
  - relation_type: prov:wasInformedBy
    source: molepro
  - relation_type: prov:wasInformedBy
    source: openpredict
  - relation_type: prov:wasInformedBy
    source: rtx-kg2
  - relation_type: prov:wasInformedBy
    source: cam-kp
  - relation_type: prov:wasInformedBy
    source: icees-kg
  - relation_type: prov:wasInformedBy
    source: text-mining-kp
  - relation_type: prov:wasInformedBy
    source: service-kp
  - relation_type: prov:wasInformedBy
    source: ctkp
  - relation_type: prov:wasInformedBy
    source: multiomics-kp
  product_url: https://github.com/TranslatorSRI/CQS
  warnings:
  - As of 2026-10-04 no CQS deployment responded (the transltr.io production host was unreachable;
    ci, test and RENCI dev hosts returned HTTP 404) and the repository had no commits since
    2024-11-15, although the ARS production configuration still lists ara-cqs as an active
    agent.
- category: ProgrammingInterface
  description: Production (NCATS ITRB) deployment of the ARAGORN TRAPI endpoint, with
    Swagger documentation. Like the RENCI deployment it queries knowledge providers
    through Strider, looks up the ROBOKOP KG via Automat, normalizes identifiers with
    the SRI Node Normalizer and scores answers with OmniCorp literature co-occurrence.
  format: http
  id: aragorn.api.itrb
  is_public: true
  name: ARAGORN Production API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: aragorn
  - relation_type: prov:hadPrimarySource
    source: robokop
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: omnicorp
  - relation_type: prov:hadPrimarySource
    source: node-normalizer
  - relation_type: prov:hadPrimarySource
    source: cam-kp
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: connections-hypothesis-kp
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: microbiomekg
  - relation_type: prov:hadPrimarySource
    source: service-kp
  - relation_type: prov:hadPrimarySource
    source: strider
  product_url: https://aragorn.transltr.io/aragorn/docs
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: Aggregated KGX JSONL graph package combining 22 Translator release sources,
    leaving out sources with restrictive licenses (release 1.0.4; Biolink 4.4.4; Node
    Normalizer data 2025sep1).
  edge_count: 19778056
  format: kgx-jsonl
  id: translator.translator_kg_open.graph
  latest_version: 1.0.4
  name: Translator Open Aggregate KGX Graph
  node_count: 1694033
  original_source:
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: go-cam
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/translator_kg_open/latest/
  versions:
  - 1.0.4
  - 102050731dd0
repository: https://github.com/WengLab-InformaticsResearch/cohd_api
publications:
- authors:
  - Casey N. Ta
  - Michel Dumontier
  - George Hripcsak
  - Nicholas P. Tatonetti
  - Chunhua Weng
  doi: 10.1038/sdata.2018.273
  id: doi:10.1038/sdata.2018.273
  journal: Scientific Data
  preferred: true
  title: Columbia Open Health Data, clinical concept prevalence and co-occurrence
    from electronic health records
  year: '2018'
taxon:
- NCBITaxon:9606
---
# Columbia Open Health Data (COHD)

## Overview

The Columbia Open Health Data (COHD) project provides an API for accessing observed clinical frequencies and co-occurrence patterns from electronic health records at Columbia University Medical Center. The database is built on the OHDSI (Observational Health Data Sciences and Informatics) common data model and provides valuable real-world evidence about the prevalence of medical conditions, procedures, and drug exposures in clinical practice.

## Data Content

### Available Datasets

**1. 5-Year Non-Hierarchical Dataset (2013-2017)**
- Clinical data from a 5-year window
- Counts at the specified concept level only
- Better underlying data consistency

**2. Lifetime Non-Hierarchical Dataset**
- Clinical data from all available dates
- Larger patient population
- Broader concept coverage

**3. 5-Year Hierarchical Dataset (2013-2017)**
- Counts include patients from descendant concepts
- Example: Ibuprofen includes all specific formulations (600mg tablets, 400mg tablets, oral suspensions, etc.)
- Clinical data from 2013-2017

**4. Temporal Co-occurrence Data (BETA)**
- Time-aware co-occurrence patterns
- Still under active development

### Data Elements

COHD provides access to:
- **Concept Counts**: Number of patients associated with each clinical concept
- **Concept Frequencies**: Prevalence (count / total patients) in EHR
- **Co-occurrence Counts**: Number of patients with pairs of concepts
- **Co-occurrence Frequencies**: Joint prevalence of concept pairs
- **Statistical Associations**: Chi-square, relative frequency, and observed-to-expected ratios

### Vocabulary Standards

All clinical concepts are coded using standard concept IDs from the OMOP Common Data Model:
- Conditions (e.g., SNOMED CT)
- Procedures (e.g., CPT, HCPCS)
- Drugs (e.g., RxNorm)
- Demographics

The API includes mapping functionality to translate between vocabularies and other ontologies using the EMBL-EBI Ontology Xref Service (OxO).

## Privacy Protection

To protect patient privacy:
- All concepts and concept pairs with count ≤10 are excluded
- Counts are randomized using Poisson distribution
- No patient-level data is exposed
- Aggregate statistics only

## API Resources

### 1. Metadata
Dataset descriptions, concept counts, and database statistics

### 2. OMOP Vocabulary
Common vocabulary for name and concept identifier mapping between standard terminologies

### 3. Clinical Frequencies
Access to counts and frequencies of:
- Conditions
- Procedures  
- Drug exposures
- Patient demographics

### 4. Concept Associations
Inferred associations between concepts using:
- **Chi-square analysis**: Statistical significance of association
- **Relative frequency**: Ratio of observed to expected co-occurrence
- **Observed-to-expected ratio**: Strength of association

## Use Cases

1. **Hypothesis Generation**: Discovering potential drug-disease associations
2. **Comorbidity Analysis**: Understanding disease co-occurrence patterns
3. **Drug Safety**: Identifying adverse event signals
4. **Clinical Decision Support**: Providing EHR-based prevalence estimates
5. **Phenotype Definition**: Understanding clinical manifestations
6. **Drug Repurposing**: Finding new therapeutic applications
7. **Resource Annotation**: Enriching knowledge graphs with EHR frequencies

## Development Team

COHD was developed at the Columbia University Department of Biomedical Informatics through collaboration between:
- **Weng Lab**: Chunhua Weng, PhD
- **Tatonetti Lab**: Nicholas Tatonetti, PhD  
- **NCATS Biomedical Data Translator Program** (Red Team)

## Funding Support

- NCATS OT3TR002027
- NLM R01LM009886-08A1
- NIGMS R01GM107145

## External Resources

- [OHDSI](https://www.ohdsi.org/) - Observational Health Data Sciences and Informatics
- [OMOP Common Data Model](https://github.com/OHDSI/CommonDataModel/wiki) - Standardized data model
- [Athena](http://athena.ohdsi.org) - OMOP vocabulary browser
- [Atlas](http://www.ohdsi.org/web/atlas/) - OMOP analysis tools

## Information Resource ID

This resource has the Information Resource identifier: `infores:cohd`

## Technical Details

- **Data Source**: Columbia University Medical Center EHR
- **Data Model**: OHDSI OMOP CDM
- **Update Frequency**: Static snapshots from specified time periods
- **API Format**: REST with JSON responses
- **Authentication**: No authentication required
