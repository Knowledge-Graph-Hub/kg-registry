---
activity_status: active
category: KnowledgeGraph
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: kfecho@renci.org
  - contact_type: github
    value: karafecho
  label: Kara Fecho
  orcid: 0000-0002-6704-9306
creation_date: '2025-11-05T00:00:00Z'
description: The Integrated Clinical and Environmental Exposures Service Knowledge
  Graph (ICEES KG) is a Translator Knowledge Provider that integrates patient-level
  clinical data from electronic health records with environmental exposures data including
  airborne pollutants, landfills, concentrated animal feeding operations, and socio-economic
  indicators. ICEES KG provides regulatory-compliant open access to integrated clinical
  and environmental data to support translational research on exposure-driven disease
  mechanisms and health disparities.
domains:
- biomedical
- clinical
- public health
- electronic health records
- environment
- environmental exposure
homepage_url: https://robokop.renci.org/api-docs/docs/automat/icees-kg
id: icees-kg
infores_id: icees-kg
last_modified_date: '2026-09-23T00:00:00Z'
layout: resource_detail
license:
  display_note: 'No license is declared for this resource. This is the most restrictive
    license (custom) among its sources: umls.'
  id: https://uts.nlm.nih.gov/uts/
  inferred_from:
  - umls
  label: UMLS License (free for individuals)
  restrictiveness: custom
  status: inferred
  unresolved_sources: []
name: Exposures KP (icees-kg)
products:
- category: GraphProduct
  description: KGX distribution of the ICEES Exposures KP in Knowledge Graph Exchange
    (KGX) format, containing integrated clinical and environmental exposures data
    as a knowledge graph with 226 nodes and 14,342 edges
  format: kgx-jsonl
  id: icees-kg.graph
  name: KGX distribution of the ICEES Exposures KP
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/icees-kg/1.5.0/
- category: ProgrammingInterface
  description: Translator Reasoner API (TRAPI) endpoint for querying ICEES KG using
    standardized Translator protocols
  format: http
  id: icees-kg.trapi
  name: ICEES KG TRAPI API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://robokop.renci.org/api-docs/docs/automat/icees-kg-trapi
- category: Product
  description: Meta knowledge graph and metadata describing the data sources, node
    types, edge types, and predicates available in ICEES KG
  format: json
  id: icees-kg.metadata
  name: ICEES KG Metadata
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://robokop.renci.org/api-docs/docs/automat/metadata-metadata-get-icees-kg
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for ICEES distributed via the NCATS Translator
    release site (release 1.0.2; source version 2024-08-20; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 13972
  format: kgx-jsonl
  id: translator.icees.graph
  latest_version: 1.0.2
  name: Translator ICEES KGX Graph
  node_count: 224
  original_source:
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/icees/latest/
  versions:
  - 1.0.2
  - icees_2024-08-20_8cf7649a_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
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
- category: GraphicalInterface
  description: JSON index of the ARS production relay server and its registered agent
    endpoints.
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
  description: Source code and templates implementing Curated Query Service inference
    logic.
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
  - As of 2026-10-04 no CQS deployment responded (the transltr.io production host
    was unreachable; ci, test and RENCI dev hosts returned HTTP 404) and the repository
    had no commits since 2024-11-15, although the ARS production configuration still
    lists ara-cqs as an active agent.
- category: ProgrammingInterface
  description: RENCI-hosted TRAPI endpoint (/query, /asyncquery) for the ARAGORN ARA,
    with Swagger documentation. Queries are answered by Strider over the knowledge
    providers it has registered (here including the Automat ROBOKOP KG, CAM-KP, ICEES,
    Ubergraph, GeLiNEA, Genetics KP, MolePro, OpenPredict and Text Mining KP co-occurrence),
    plus direct ROBOKOP KG lookups for inferred queries, SRI Node Normalizer identifier
    normalization and OmniCorp literature co-occurrence overlays for scoring.
  format: http
  id: aragorn.api
  name: ARAGORN API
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
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: gelinea
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: openpredict
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: strider
  product_url: https://aragorn.renci.org/docs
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
publications:
- authors:
  - Karamarie Fecho
  - Emily Pfaff
  - Hao Xu
  - James Champion
  - Steve Cox
  - Lisa Stillwell
  - David B Peden
  - Chris Bizon
  - Ashok Krishnamurthy
  - Alexander Tropsha
  - Stanley C Ahalt
  doi: 10.1093/jamia/ocz042
  id: https://doi.org/10.1093/jamia/ocz042
  journal: Journal of the American Medical Informatics Association
  title: 'A novel approach for exposing and sharing clinical data: the Translator
    Integrated Clinical and Environmental Exposures Service'
  year: '2019'
- authors:
  - Steven Cox
  - Stanley C Ahalt
  - James Balhoff
  - Chris Bizon
  - Karamarie Fecho
  - Yaphet Kebede
  - Kenneth Morton
  - Alexander Tropsha
  - Patrick Wang
  - Hao Xu
  doi: 10.2196/17964
  id: https://doi.org/10.2196/17964
  journal: JMIR Medical Informatics
  title: 'Visualization Environment for Federated Knowledge Graphs: Development of
    an Interactive Biomedical Query Language and Web Application Interface'
  year: '2020'
repository: https://github.com/NCATSTranslator/Translator-All/wiki/Exposures-Provider-ICEES
tags:
- translator
taxon:
- NCBITaxon:9606
---
## Overview

The Integrated Clinical and Environmental Exposures Service Knowledge Graph (ICEES KG) is a Translator Knowledge Provider that provides regulatory-compliant open access to integrated clinical and environmental exposures data. ICEES KG integrates patient-level clinical data derived from electronic health records, survey data, and clinical research data with environmental exposures data including airborne pollutants, landfills, concentrated animal feeding operations, and various socio-economic indicators.

ICEES KG serves as the knowledge graph representation of the Integrated Clinical and Environmental Exposures Service (ICEES), making this valuable integrated dataset available for computational reasoning and federated query within the NCATS Biomedical Data Translator ecosystem. The knowledge graph provides associations between clinical phenotypes, diseases, medications, and environmental exposures that can be used to investigate exposure-driven disease mechanisms and health disparities.

## Key Features

- **Patient-Level Integration**: Links clinical data from electronic health records with environmental exposures data at the individual patient level
- **Environmental Coverage**: Includes airborne pollutants, landfills, concentrated animal feeding operations, and socio-economic indicators
- **Regulatory Compliance**: Provides open access while maintaining regulatory compliance with patient privacy requirements
- **Translator Integration**: Implements TRAPI (Translator Reasoner API) for standardized query and integration with other Translator Knowledge Providers
- **Federated Querying**: Supports federated queries spanning clinical and environmental knowledge sources via tools like TranQL
- **Statistical Associations**: Provides statistically significant associations between exposures and clinical outcomes
- **Current Version**: Version 8-20-2024 with 226 nodes and 14,342 edges

## Data Sources

ICEES KG integrates data from multiple authoritative sources including:
- **Clinical Data**: Electronic health records from UNC Health and other clinical sources
- **Environmental Data**: EPA air quality data, geographical exposure indicators
- **Terminologies**: MeSH, PubChem, ChEMBL, MONDO, ChEBI, Human Phenotype Ontology, UMLS, HMDB

## Use Cases

ICEES KG has been validated in translational research use cases including:

1. **Sex Differences in Disease**: Identifying diseases differentially associated with males and females, and associated genes and chemical substances for potential therapeutic discovery
2. **Geographic Health Disparities**: Examining diseases differentially expressed in patients living in rural versus urban regions and identifying associated environmental exposures and biomarkers
3. **Exposure-Disease Relationships**: Investigating relationships between environmental exposures (e.g., air pollution, hazardous substances) and pediatric conditions like croup
4. **Drug Repurposing**: Supporting exploratory drug discovery by linking exposure-associated diseases with genes and chemical substances

## Technical Access

ICEES KG is accessible through multiple interfaces:
- **TRAPI Endpoint**: Standard Translator Reasoner API for programmatic access
- **KGX Distribution**: Downloadable knowledge graph in KGX format
- **Cypher Queries**: Direct Neo4j cypher query capability
- **One-Hop Queries**: Simplified interface for single-hop traversals
- **Metadata API**: Machine-readable metadata about the knowledge graph structure

## Translator Ecosystem Role

ICEES KG functions as an Exposures Knowledge Provider within the NCATS Biomedical Data Translator program, enabling researchers to pose translational questions that span clinical observations and environmental factors. The knowledge graph can be queried independently or in federation with other Translator resources like ROBOKOP (Reasoning Over Biomedical Objects linked in Knowledge Oriented Pathways) to generate mechanistic hypotheses about exposure-driven disease mechanisms.

## Automated Evaluation

- View the automated evaluation: [icees-kg automated evaluation](icees-kg_eval_automated.html)