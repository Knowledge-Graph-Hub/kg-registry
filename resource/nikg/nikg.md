---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: jinggao@purdue.edu
  label: Jing Gao
description: Neighborhood Information KG (NIKG) is a knowledge graph warehouse for
  neighborhood information.
domains:
- public health
- social determinants of health
homepage_url: https://frink.renci.org/registry/kgs/neighborhood-kg/
id: nikg
layout: resource_detail
license:
  display_note: 'No license is declared for this resource. This is the most restrictive
    license (public domain) among its sources: us-census.'
  id: ''
  inferred_from:
  - us-census
  label: U.S. Government Work (public domain)
  restrictiveness: public domain
  status: inferred
  unresolved_sources: []
name: Neighborhood Information KG
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for Neighborhood Information KG
  format: http
  id: nikg.sparql
  name: Neighborhood Information KG SPARQL
  original_source:
  - source: nikg
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/nikg/sparql
- id: nikg.tpf
  name: Neighborhood Information KG TPF
  description: Triple Pattern Fragments endpoint for Neighborhood Information KG
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/nikg/latest/tpf
  original_source:
  - source: nikg
    relation_type: prov:hadPrimarySource
- category: GraphProduct
  description: The Neighborhood Information KG (NIKG) RDF graph, a knowledge graph warehouse
    integrating neighborhood-level information such as demographics, land use, local
    incidents and injuries, and proximity to trauma centers. Built from census data
    and other neighborhood-level records, the graph is served through the NIKG SPARQL
    and Triple Pattern Fragments endpoints hosted on the FRINK / Proto-OKN
    infrastructure. Distributed by the Proto-OKN FRINK platform as an HDT file;
    the product URL always resolves to the latest release.
  format: hdt
  id: nikg.graph
  is_public: true
  name: Neighborhood Information KG RDF Graph
  original_source:
  - source: nikg
    relation_type: prov:hadPrimarySource
  - source: us-census
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/kgf/nikg/latest/export/data.hdt
  secondary_source:
  - source: nij
    relation_type: prov:wasInfluencedBy
creation_date: '2025-12-08T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
Neighborhood Information KG

## Automated Evaluation

- View the automated evaluation: [nikg automated evaluation](nikg_eval_automated.html)
