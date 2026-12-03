---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://ourresearch.org/
  label: OurResearch
creation_date: '2026-07-01T00:00:00Z'
description: OpenAlex is a free, open catalog of the global research system. It indexes
  scholarly works together with their authors, sources (venues such as journals and
  repositories), institutions, publishers, funders, and concepts/topics, and captures
  the relationships among them. Built and maintained by the nonprofit OurResearch,
  it is the successor to the discontinued Microsoft Academic Graph and is available
  through an open API and a full downloadable data snapshot.
domains:
- literature
- research funding
- information technology
- general
- scholarly communication
homepage_url: https://openalex.org/
id: openalex
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: OpenAlex
products:
- category: ProgrammingInterface
  description: The OpenAlex REST API provides open programmatic access to the full
    OpenAlex catalog of works, authors, sources, institutions, publishers, funders,
    and concepts/topics.
  format: http
  id: openalex.api
  name: OpenAlex API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openalex
  product_url: https://docs.openalex.org/
- category: Product
  description: The OpenAlex data snapshot is a complete downloadable copy of the OpenAlex
    dataset, updated regularly and distributed as JSON Lines files via a public Amazon
    S3 bucket for bulk use.
  format: mixed
  id: openalex.snapshot
  name: OpenAlex Data Snapshot
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openalex
  product_url: https://docs.openalex.org/download-all-data/openalex-snapshot
- category: GraphProduct
  description: RDF graph representation of the OpenAlex scholarly data as Linked Open
    Data, distributed as Turtle (TTL) snapshots via the SemOpenAlex code and data
    repository.
  format: ttl
  id: semopenalex.graph
  name: SemOpenAlex RDF Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: semopenalex
  - relation_type: prov:wasDerivedFrom
    source: openalex
  product_url: https://github.com/metaphacts/semopenalex
- category: GraphProduct
  description: Every OnCo record in one JSON file, each with its plain-English summary,
    technical summary, dated facts, relationship fields and source links.
  format: json
  id: onco.all_json
  name: OnCo full corpus (JSON)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: onco
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: europepmc
  - relation_type: prov:hadPrimarySource
    source: openalex
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: wikidata
  - relation_type: prov:hadPrimarySource
    source: openfda
  product_file_size: 31490277
  product_url: https://onco.cc/api/v1/all.json
- category: GraphProduct
  description: The NASA Knowledge Graph Dataset (NASA-GESDISC-KG), an RDF knowledge
    graph integrating NASA satellite datasets, scientific publications, instruments,
    platforms, projects, data centers, and science keywords, derived from NASA GES DISC
    data holdings and the NASA Common Metadata Repository, with authors, institutions,
    and citations from OpenAlex. Distributed by the Proto-OKN FRINK platform as an HDT
    file (release v0.0.7); the product URL always resolves to the latest release.
  format: hdt
  id: nasa-gesdisc-kg.graph
  latest_version: v0.0.7
  name: NASA-GESDISC-KG Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nasa-gesdisc-kg
  - relation_type: prov:wasDerivedFrom
    source: nasa-gesdisc
  - relation_type: prov:wasDerivedFrom
    source: nasa-cmr
  - relation_type: prov:wasDerivedFrom
    source: openalex
  - relation_type: prov:wasDerivedFrom
    source: gcmd
  product_file_size: 469515691
  product_url: https://apps.okn.us/kgf/nasa-gesdisc-kg/latest/export/data.hdt
- category: GraphProduct
  description: Line-delimited JSON export (v2.0.0) of all nodes and relationships
    of the NASA Earth Observation Knowledge Graph, one object per line.
  format: json
  id: nasa-gesdisc-kg.json
  name: NASA EO Knowledge Graph JSON
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nasa-gesdisc-kg
  - relation_type: prov:wasDerivedFrom
    source: nasa-gesdisc
  - relation_type: prov:wasDerivedFrom
    source: nasa-cmr
  - relation_type: prov:wasDerivedFrom
    source: openalex
  - relation_type: prov:wasDerivedFrom
    source: gcmd
  product_file_size: 9276931157
  product_url: https://huggingface.co/datasets/nasa-gesdisc/nasa-eo-knowledge-graph/resolve/main/graph.json
- category: GraphProduct
  description: GraphML export (v2.0.0) of the NASA Earth Observation Knowledge Graph,
    for import into tools such as Gephi, Cytoscape, or Neo4j.
  format: mixed
  id: nasa-gesdisc-kg.graphml
  name: NASA EO Knowledge Graph GraphML
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nasa-gesdisc-kg
  - relation_type: prov:wasDerivedFrom
    source: nasa-gesdisc
  - relation_type: prov:wasDerivedFrom
    source: nasa-cmr
  - relation_type: prov:wasDerivedFrom
    source: openalex
  - relation_type: prov:wasDerivedFrom
    source: gcmd
  product_file_size: 1515260120
  product_url: https://huggingface.co/datasets/nasa-gesdisc/nasa-eo-knowledge-graph/resolve/main/graph.graphml
- category: GraphProduct
  description: Cypher script (v2.0.0) that recreates the NASA Earth Observation Knowledge
    Graph in a Cypher-compatible database such as Neo4j.
  format: neo4j
  id: nasa-gesdisc-kg.cypher
  name: NASA EO Knowledge Graph Cypher
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nasa-gesdisc-kg
  - relation_type: prov:wasDerivedFrom
    source: nasa-gesdisc
  - relation_type: prov:wasDerivedFrom
    source: nasa-cmr
  - relation_type: prov:wasDerivedFrom
    source: openalex
  - relation_type: prov:wasDerivedFrom
    source: gcmd
  product_file_size: 1385885135
  product_url: https://huggingface.co/datasets/nasa-gesdisc/nasa-eo-knowledge-graph/resolve/main/graph.cypher
publications:
- authors:
  - Jason Priem
  - Heather Piwowar
  - Richard Orr
  doi: 10.48550/arXiv.2205.01833
  id: doi:10.48550/arXiv.2205.01833
  journal: arXiv
  preferred: true
  title: 'OpenAlex: A fully-open index of scholarly works, authors, venues, institutions,
    and concepts'
  year: '2022'
rrid: SCR_022787
semantic_farm_prefixes:
- openalex
---
## Description

OpenAlex is a free and open catalog of the global research system, built and
maintained by the nonprofit OurResearch. It describes scholarly works and the
entities connected to them, including authors, sources (venues such as journals
and repositories), institutions, publishers, funders, and concepts/topics, along
with the relationships among them. OpenAlex is the successor to the discontinued
Microsoft Academic Graph and is offered through a fully open REST API and a
complete downloadable data snapshot, all released under a CC0 public-domain
dedication.

## Products

### OpenAlex API

Open REST API providing programmatic access to the full OpenAlex catalog.

**URL**: [https://docs.openalex.org/](https://docs.openalex.org/)

**Format**: http

### OpenAlex Data Snapshot

Complete downloadable copy of the OpenAlex dataset, distributed as JSON Lines
files via a public Amazon S3 bucket.

**URL**: [https://docs.openalex.org/download-all-data/openalex-snapshot](https://docs.openalex.org/download-all-data/openalex-snapshot)

**Format**: mixed
</content>
</invoke>