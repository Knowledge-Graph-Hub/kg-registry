---
activity_status: active
category: KnowledgeGraph
collection:
- okn
- ber
contacts:
- category: Individual
  label: Lisa Stillwell
  contact_details:
  - contact_type: email
    value: lisa@renci.org
  - contact_type: github
    value: lstillwe
- category: Individual
  label: Armin Mehrabian
  contact_details:
  - contact_type: email
    value: armin.mehrabian@nasa.gov
- category: Individual
  label: Irina Gerasimov
  contact_details:
  - contact_type: email
    value: irina.gerasimov@nasa.gov
- category: Individual
  label: Kendall Gilbert
  contact_details:
  - contact_type: email
    value: kendall.c.gilbert@nasa.gov
description: The NASA Knowledge Graph Dataset is an expansive graph-based dataset
  designed to integrate and interconnect information about satellite datasets, scientific
  publications, instruments, platforms, projects, data centers, and science keywords.
  This knowledge graph is particularly focused on datasets managed by NASA's Distributed
  Active Archive Centers (DAACs), which are NASA's data repositories responsible for
  archiving and distributing scientific data. In addition to NASA DAACs, the graph
  includes datasets from 184 data providers worldwide, including various government
  agencies and academic institutions. As of v2.0.0 (June 2026) the graph also models
  the authorship and citation network around these publications, adding about 905,000
  authors and 35,000 institutions from OpenAlex, an expanded citation network, and
  derived dataset co-usage and author and institution data-usage edges.
domains:
- environment
- literature
- scholarly communication
homepage_url: https://disc.gsfc.nasa.gov
id: nasa-gesdisc-kg
layout: resource_detail
license:
  id: https://opensource.org/licenses/Apache-2.0
  label: Apache-2.0
name: NASA-GESDISC-KG
repository: https://huggingface.co/datasets/nasa-gesdisc/nasa-eo-knowledge-graph
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for NASA-GESDISC-KG
  format: http
  id: nasa-gesdisc-kg.sparql
  name: NASA-GESDISC-KG SPARQL
  original_source:
  - source: nasa-gesdisc-kg
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/nasa-gesdisc-kg/sparql
- id: nasa-gesdisc-kg.tpf
  name: NASA-GESDISC-KG TPF
  description: Triple Pattern Fragments endpoint for NASA-GESDISC-KG
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/nasa-gesdisc-kg/latest/tpf
  original_source:
  - source: nasa-gesdisc-kg
    relation_type: prov:hadPrimarySource
- category: GraphProduct
  description: The NASA Knowledge Graph Dataset (NASA-GESDISC-KG), an RDF knowledge
    graph integrating NASA satellite datasets, scientific publications, instruments,
    platforms, projects, data centers, and science keywords, derived from NASA GES
    DISC data holdings and the NASA Common Metadata Repository, with authors, institutions,
    and citations from OpenAlex. Distributed by the Proto-OKN FRINK platform as an HDT
    file (release v0.0.7); the product URL always resolves to the latest release.
  format: hdt
  id: nasa-gesdisc-kg.graph
  name: NASA-GESDISC-KG Graph
  original_source:
  - source: nasa-gesdisc-kg
    relation_type: prov:hadPrimarySource
  - source: nasa-gesdisc
    relation_type: prov:wasDerivedFrom
  - source: nasa-cmr
    relation_type: prov:wasDerivedFrom
  - source: openalex
    relation_type: prov:wasDerivedFrom
  - source: gcmd
    relation_type: prov:wasDerivedFrom
  latest_version: v0.0.7
  product_file_size: 469515691
  product_url: https://apps.okn.us/kgf/nasa-gesdisc-kg/latest/export/data.hdt
- category: GraphProduct
  description: Line-delimited JSON export (v2.0.0) of all nodes and relationships of the NASA Earth Observation Knowledge Graph, one object per line.
  format: json
  id: nasa-gesdisc-kg.json
  name: NASA EO Knowledge Graph JSON
  original_source:
  - source: nasa-gesdisc-kg
    relation_type: prov:hadPrimarySource
  - source: nasa-gesdisc
    relation_type: prov:wasDerivedFrom
  - source: nasa-cmr
    relation_type: prov:wasDerivedFrom
  - source: openalex
    relation_type: prov:wasDerivedFrom
  - source: gcmd
    relation_type: prov:wasDerivedFrom
  product_file_size: 9276931157
  product_url: https://huggingface.co/datasets/nasa-gesdisc/nasa-eo-knowledge-graph/resolve/main/graph.json
- category: GraphProduct
  description: GraphML export (v2.0.0) of the NASA Earth Observation Knowledge Graph, for import into tools such as Gephi, Cytoscape, or Neo4j.
  format: mixed
  id: nasa-gesdisc-kg.graphml
  name: NASA EO Knowledge Graph GraphML
  original_source:
  - source: nasa-gesdisc-kg
    relation_type: prov:hadPrimarySource
  - source: nasa-gesdisc
    relation_type: prov:wasDerivedFrom
  - source: nasa-cmr
    relation_type: prov:wasDerivedFrom
  - source: openalex
    relation_type: prov:wasDerivedFrom
  - source: gcmd
    relation_type: prov:wasDerivedFrom
  product_file_size: 1515260120
  product_url: https://huggingface.co/datasets/nasa-gesdisc/nasa-eo-knowledge-graph/resolve/main/graph.graphml
- category: GraphProduct
  description: Cypher script (v2.0.0) that recreates the NASA Earth Observation Knowledge Graph in a Cypher-compatible database such as Neo4j.
  format: neo4j
  id: nasa-gesdisc-kg.cypher
  name: NASA EO Knowledge Graph Cypher
  original_source:
  - source: nasa-gesdisc-kg
    relation_type: prov:hadPrimarySource
  - source: nasa-gesdisc
    relation_type: prov:wasDerivedFrom
  - source: nasa-cmr
    relation_type: prov:wasDerivedFrom
  - source: openalex
    relation_type: prov:wasDerivedFrom
  - source: gcmd
    relation_type: prov:wasDerivedFrom
  product_file_size: 1385885135
  product_url: https://huggingface.co/datasets/nasa-gesdisc/nasa-eo-knowledge-graph/resolve/main/graph.cypher
publications:
- id: doi:10.5334/dsj-2024-001
  authors:
  - Irina Gerasimov
  - Andrey Savtchenko
  - Jerome Alfred
  - James Acker
  - Jennifer Wei
  - Binita Kc
  doi: 10.5334/dsj-2024-001
  journal: Data Science Journal
  preferred: true
  title: 'Bridging the Gap: Enhancing Prominence and Provenance of NASA Datasets in
    Research Publications'
  year: '2024'
creation_date: '2025-12-08T00:00:00Z'
last_modified_date: '2026-11-30T00:00:00Z'
---
NASA-GESDISC-KG

## Description

The NASA Earth Observation Knowledge Graph, from the NASA Goddard Earth Sciences
Data and Information Services Center (GES DISC), links NASA Earth science datasets
to the publications that use them, along with instruments, platforms, projects,
data centers, and GCMD science keywords. Dataset nodes carry their NASA Common
Metadata Repository (CMR) identifiers and DAAC. Version 2.0.0 (June 2026) added
authors, institutions, affiliations, and an expanded citation network from
OpenAlex, plus derived dataset co-usage edges.

Version 2.0.0 has 1,409,253 nodes and 5,836,702 relationships, including 8,058
datasets, 457,085 publications, 905,086 authors, and 35,435 institutions. It is
distributed on Hugging Face as JSON, GraphML, and Cypher files (dataset DOI
10.57967/hf/3463), and as RDF (an HDT file, SPARQL, and TPF) through the Proto-OKN
FRINK platform.

The Hugging Face dataset card releases the combined dataset under Apache 2.0; the
Proto-OKN registry lists CC0 for the FRINK copy. This page follows the data
owner's declaration.

## Automated Evaluation

- View the automated evaluation: [nasa-gesdisc-kg automated evaluation](nasa-gesdisc-kg_eval_automated.html)
