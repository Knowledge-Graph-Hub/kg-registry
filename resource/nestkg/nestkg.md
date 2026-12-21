---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: support@ndexbio.org
  label: Cytoscape and NDEx Team
creation_date: '2026-12-21T00:00:00Z'
description: The NeST (Nested Systems in Tumors) Knowledge Graph converts the NeST
  hierarchical map of cancer protein systems into RDF, together with the IAS (Integrated
  Association Stringency) protein-association network from which the map was derived.
  It captures the nested containment hierarchy of protein systems, their member proteins,
  per-system cancer-mutation statistics and MONDO-typed cancer associations, and ~210k
  scored protein-protein associations as reified statements.
domains:
- biomedical
- cancer
- proteomics
- protein interactions
homepage_url: https://www.ndexbio.org/viewer/networks/9a8f5326-aa6e-11ea-aaef-0ac135e8bacf
id: nestkg
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
name: NeST KG
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for NeST KG
  format: http
  id: nestkg.sparql
  name: NeST KG SPARQL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nestkg
  product_url: https://apps.okn.us/nestkg/sparql
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for NeST KG
  format: http
  id: nestkg.tpf
  name: NeST KG TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nestkg
  product_url: https://apps.okn.us/kgf/nestkg/latest/tpf
- category: GraphProduct
  description: NeST KG, as an HDT file from the Proto-OKN FRINK platform. The product
    URL always resolves to the latest release.
  format: hdt
  id: nestkg.graph
  name: NeST KG (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nestkg
  - relation_type: prov:wasInfluencedBy
    source: mondo
  product_file_size: 5576699
  product_url: https://apps.okn.us/kgf/nestkg/latest/export/data.hdt
---
NeST KG

## Description

The NeST (Nested Systems in Tumors) Knowledge Graph converts the NeST hierarchical map of cancer protein systems into RDF, together with the IAS (Integrated Association Stringency) protein-association network from which the map was derived. It captures the nested containment hierarchy of protein systems, their member proteins, per-system cancer-mutation statistics and MONDO-typed cancer associations, and ~210k scored protein-protein associations as reified statements.

*This resource was automatically synchronized from the FRINK OKN registry.*