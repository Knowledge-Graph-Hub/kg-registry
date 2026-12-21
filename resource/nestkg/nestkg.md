---
id: nestkg
name: NeST KG
description: The NeST (Nested Systems in Tumors) Knowledge Graph converts the NeST
  hierarchical map of cancer protein systems into RDF, together with the IAS (Integrated
  Association Stringency) protein-association network from which the map was derived.
  It captures the nested containment hierarchy of protein systems, their member proteins,
  per-system cancer-mutation statistics and MONDO-typed cancer associations, and ~210k
  scored protein-protein associations as reified statements.
activity_status: active
homepage_url: https://www.ndexbio.org/viewer/networks/9a8f5326-aa6e-11ea-aaef-0ac135e8bacf
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
contacts:
- category: Individual
  label: Cytoscape and NDEx Team
  contact_details:
  - contact_type: email
    value: support@ndexbio.org
products:
- id: nestkg.sparql
  name: NeST KG SPARQL
  description: SPARQL endpoint for NeST KG
  category: ProgrammingInterface
  product_url: https://apps.okn.us/nestkg/sparql
  original_source:
  - source: nestkg
    relation_type: prov:hadPrimarySource
  format: http
- id: nestkg.tpf
  name: NeST KG TPF
  description: Triple Pattern Fragments endpoint for NeST KG
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/nestkg/latest/tpf
  original_source:
  - source: nestkg
    relation_type: prov:hadPrimarySource
  format: http
- id: nestkg.graph
  name: NeST KG (HDT)
  description: NeST KG, as an HDT file from the Proto-OKN FRINK platform. The product
    URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/nestkg/latest/export/data.hdt
  original_source:
  - source: nestkg
    relation_type: prov:hadPrimarySource
  - source: mondo
    relation_type: prov:wasInfluencedBy
collection:
- okn
domains:
- biomedical
- cancer
- proteomics
- protein interactions
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
NeST KG

## Description

The NeST (Nested Systems in Tumors) Knowledge Graph converts the NeST hierarchical map of cancer protein systems into RDF, together with the IAS (Integrated Association Stringency) protein-association network from which the map was derived. It captures the nested containment hierarchy of protein systems, their member proteins, per-system cancer-mutation statistics and MONDO-typed cancer associations, and ~210k scored protein-protein associations as reified statements.

*This resource was automatically synchronized from the FRINK OKN registry.*
