---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://gcmd.earthdata.nasa.gov/
  label: NASA Earth Science Data Systems (GCMD)
creation_date: '2026-07-03T00:00:00Z'
description: The Global Change Master Directory (GCMD) Keywords are NASA's hierarchical
  controlled vocabulary of Earth science keywords, covering science topics, instruments,
  platforms, data centers, locations, and related concepts. GCMD Keywords are widely
  used to describe and discover Earth science datasets and serve as the taxonomic
  backbone for climate metadata.
domains:
- environment
- information technology
homepage_url: https://gcmd.earthdata.nasa.gov/
id: gcmd
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
name: NASA Global Change Master Directory (GCMD) Keywords
products:
- category: Product
  description: The GCMD Keyword Viewer provides browsable access to NASA's hierarchical
    Earth science controlled vocabulary, including science keywords, instruments,
    platforms, providers, and locations.
  format: http
  id: gcmd.keywords
  name: GCMD Keyword Viewer
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gcmd
  product_url: https://gcmd.earthdata.nasa.gov/KeywordViewer/
  warnings: []
- category: GraphProduct
  description: RDF knowledge graph integrating climate model and dataset metadata
    (from ESGF, CMIP controlled vocabularies, and the NASA GCMD keyword taxonomy)
    with entities and relationships extracted from climate-science publications. Also
    served through the FRINK SPARQL and TPF endpoints. Distributed by the Proto-OKN
    FRINK platform as an HDT file; the product URL always resolves to the latest release.
  format: hdt
  id: climatemodelskg.graph
  name: Climate Models KG Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: climatemodelskg
  - relation_type: prov:hadPrimarySource
    source: esgf
  - relation_type: prov:hadPrimarySource
    source: cmip
  - relation_type: prov:hadPrimarySource
    source: gcmd
  product_file_size: 77018329
  product_url: https://apps.okn.us/kgf/climatemodelskg/latest/export/data.hdt
- category: GraphProduct
  description: The NASA Knowledge Graph Dataset (NASA-GESDISC-KG), an RDF knowledge
    graph integrating NASA satellite datasets, scientific publications, instruments,
    platforms, projects, data centers, and science keywords, derived from NASA GES
    DISC data holdings and the NASA Common Metadata Repository, with authors, institutions,
    and citations from OpenAlex. Distributed by the Proto-OKN FRINK platform as an
    HDT file (release v0.0.7); the product URL always resolves to the latest release.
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
---
## Description

The Global Change Master Directory (GCMD) Keywords are NASA's hierarchical
controlled vocabulary for describing Earth science data. The vocabulary spans
science keywords, instruments, platforms, data centers/providers, locations, and
related concepts, and is maintained by NASA's Earth Science Data Systems program
through its Keyword Management System. GCMD Keywords are a standard basis for
tagging and discovering Earth science and climate datasets.

## Products

### GCMD Keyword Viewer

Browsable interface to NASA's hierarchical Earth science controlled vocabulary.

**URL**: [https://gcmd.earthdata.nasa.gov/KeywordViewer/](https://gcmd.earthdata.nasa.gov/KeywordViewer/)

**Format**: http
</content>
</invoke>