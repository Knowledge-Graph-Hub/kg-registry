---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: jinlian.wang@uth.tmc.edu
  - contact_type: github
    value: wangjl99
  label: Jinlian Wang
creation_date: '2026-03-30T00:00:00Z'
description: RDKG is an open knowledge graph for rare diseases that integrates standardized
  disease identifiers and cross-references to support discovery and evidence synthesis.
domains:
- biomedical
- clinical
- rare disease
homepage_url: https://registry.okn.us/registry/kgs/rdkg/
id: rdkg
last_modified_date: '2026-12-21T00:00:00Z'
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
name: Rare Disease Knowledge Graph
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for RDKG
  format: http
  id: rdkg.sparql
  name: RDKG SPARQL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rdkg
  product_url: https://apps.okn.us/rdkg/sparql
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for RDKG
  format: http
  id: rdkg.tpf
  name: RDKG TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rdkg
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ordo
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: umls
  product_url: https://apps.okn.us/kgf/rdkg/latest/tpf
- category: GraphProduct
  description: RDF export of RDKG in HDT format, as hosted by the Proto-OKN FRINK
    platform. The graph integrates rare disease data from MONDO, ORDO, HPO annotations,
    ClinVar, MAxO annotations, and DrugBank.
  format: hdt
  id: rdkg.graph
  name: RDKG Graph (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rdkg
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ordo
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: maxo
  - relation_type: prov:hadPrimarySource
    source: drugbank
  product_file_size: 5952386
  product_url: https://apps.okn.us/kgf/rdkg/latest/export/data.hdt
- category: ProcessProduct
  description: Source code for building and deploying RDKG, including the integration
    pipeline, node and edge CSV releases, Docker Compose deployment (Neo4j, REST API,
    and Apache Jena Fuseki), a Model Context Protocol (MCP) server, and scripts that
    reproduce the published use cases.
  format: mixed
  id: rdkg.code
  license:
    id: https://github.com/wangjl99/RDKG/blob/main/LICENSE
    label: MIT
  name: RDKG Source Code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rdkg
  product_url: https://github.com/wangjl99/RDKG
publications:
- authors:
  - Wang J
  - Li X
  - Wang L
  - Li H
  - Liu H
  doi: doi:10.1093/database/baag075
  id: https://doi.org/10.1093/database/baag075
  journal: Database
  preferred: true
  title: 'RDKG: an ontology-based rare disease knowledge graph for federated querying
    and AI-assisted discovery'
  year: '2026'
---
Rare Disease Knowledge Graph

## Description

RDKG is an open knowledge graph for rare diseases that harmonizes disease entities and cross-references across major biomedical terminologies.

The current graph description emphasizes alignment to MONDO, ORDO, OMIM Phenotypic Series, and UMLS so that rare-disease concepts can be linked consistently across source systems and downstream analytic workflows.

This normalization-oriented design makes the graph useful for rare-disease entity reconciliation, knowledge discovery, and evidence synthesis tasks.

## Contents and Construction

As described by Wang et al. (2026), RDKG is an ontology-based knowledge graph that follows the Biolink Model. It integrates six sources: MONDO (the rare disease subset, used as the disease backbone), the Orphanet Rare Disease Ontology (ORDO), Human Phenotype Ontology annotations (HPOA), ClinVar, Medical Action Ontology (MAxO) annotations, and DrugBank. The release described in the paper contains 72,368 entities (diseases, phenotypes, genes, variants, and drugs) connected by 834,260 relationships spanning 15 Biolink predicate categories.

An automated pipeline normalizes identifiers, aligns ontologies, merges the sources into one graph, and runs quality checks. The graph is loaded into Neo4j and can be deployed with Docker Compose, which also provides a REST API and an Apache Jena Fuseki SPARQL service. A Model Context Protocol (MCP) server lets large language model agents query the graph. RDF and HDT exports are registered with the NSF Proto-OKN FRINK platform for federated SPARQL access.

The paper demonstrates phenotype-based disease prioritization on simulated patients, recovery of established therapies through phenotypic similarity, and graph-grounded exploration by LLM agents through the MCP interface.

Note that the source data carry differing licenses; DrugBank content is used under CC BY-NC 4.0.

*This resource was automatically synchronized from the FRINK OKN registry.*