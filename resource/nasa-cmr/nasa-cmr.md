---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.earthdata.nasa.gov/about/esdis/eosdis/cmr
  label: NASA Earthdata / ESDIS Project
creation_date: '2026-11-30T00:00:00Z'
description: NASA's Common Metadata Repository (CMR) is the authoritative metadata management
  system for NASA's Earth Observing System Data and Information System (EOSDIS). It
  catalogs Earth science collection (dataset), granule, variable, service, and tool
  metadata from NASA Distributed Active Archive Centers (DAACs) and other providers.
  Metadata are registered, discovered, and accessed through programmatic search and
  ingest APIs, and CMR underpins NASA Earthdata Search.
domains:
- environment
- metadata
- information technology
homepage_url: https://www.earthdata.nasa.gov/about/esdis/eosdis/cmr
id: nasa-cmr
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.earthdata.nasa.gov/engage/open-data-services-software-policies
  label: NASA Open Data Policy (U.S. Government work, public domain)
name: NASA Common Metadata Repository (CMR)
products:
- category: ProgrammingInterface
  description: REST API for searching CMR collection, granule, variable, and service
    metadata, with results in JSON, UMM-JSON, ECHO10, ISO, and Atom formats.
  format: http
  id: nasa-cmr.search-api
  is_public: true
  name: CMR Search API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nasa-cmr
  product_url: https://cmr.earthdata.nasa.gov/search/
- category: DocumentationProduct
  description: Documentation for the CMR Search API.
  format: http
  id: nasa-cmr.docs
  name: CMR Search API Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nasa-cmr
  product_url: https://cmr.earthdata.nasa.gov/search/site/docs/search/api.html
- category: GraphicalInterface
  description: Web interface for discovering and downloading EOSDIS data, built on CMR.
  format: http
  id: nasa-cmr.earthdata-search
  name: Earthdata Search
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nasa-cmr
  product_url: https://search.earthdata.nasa.gov/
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
repository: https://github.com/nasa/Common-Metadata-Repository
---
# NASA Common Metadata Repository (CMR)

The Common Metadata Repository is the central metadata catalog for NASA's Earth
Observing System Data and Information System (EOSDIS), run by the Earth Science
Data and Information System (ESDIS) Project. Data providers, including the NASA
DAACs, register collection and granule metadata in CMR, and tools such as
Earthdata Search query it to find and retrieve data.

The NASA Earth Observation Knowledge Graph (`nasa-gesdisc-kg`) takes its dataset
nodes from CMR: every dataset node carries a CMR identifier and its DAAC.

The CMR software is open source under the Apache 2.0 license. The metadata follow
NASA's open data policy.
