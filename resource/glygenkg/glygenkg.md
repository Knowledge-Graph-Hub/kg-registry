---
id: glygenkg
name: GlyGen KG
description: A knowledge graph of glycans, glycoproteins, genes that code for these
  proteins and glycosylation sites integrated with protein, gene, disease and publication
  data.
activity_status: active
homepage_url: https://www.glygen.org/
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
contacts:
- category: Individual
  label: Jeet Vora
  contact_details:
  - contact_type: email
    value: jeetvora@gwu.edu
  - contact_type: github
    value: jeet-vora
- category: Individual
  label: Patrick McNeely
  contact_details:
  - contact_type: email
    value: pmcneely@gwu.edu
  - contact_type: github
    value: pmcneely
- category: Individual
  label: Urnisha Bhuiyan
  contact_details:
  - contact_type: email
    value: sbhuiyan28@email.gwu.edu
  - contact_type: github
    value: ubhuiyan
- category: Individual
  label: Raja Mazumder
  contact_details:
  - contact_type: email
    value: mazumder@gwu.edu
  - contact_type: github
    value: rajamazumder
products:
- id: glygenkg.sparql
  name: GlyGen KG SPARQL
  description: SPARQL endpoint for GlyGen KG
  category: ProgrammingInterface
  product_url: https://apps.okn.us/glygenkg/sparql
  original_source:
  - source: glygenkg
    relation_type: prov:hadPrimarySource
  format: http
- id: glygenkg.tpf
  name: GlyGen KG TPF
  description: Triple Pattern Fragments endpoint for GlyGen KG
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/glygenkg/latest/tpf
  original_source:
  - source: glygenkg
    relation_type: prov:hadPrimarySource
  format: http
- id: glygenkg.graph
  name: GlyGen KG (HDT)
  description: GlyGen KG, as an HDT file from the Proto-OKN FRINK platform. The product
    URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/glygenkg/latest/export/data.hdt
  original_source:
  - source: glygenkg
    relation_type: prov:hadPrimarySource
  - source: glygen
    relation_type: prov:wasDerivedFrom
  - source: uniprot
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- biomedical
- chemistry and biochemistry
- glycomics
- proteomics
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
GlyGen KG

## Description

A knowledge graph of glycans, glycoproteins, genes that code for these proteins and glycosylation sites integrated with protein, gene, disease and publication data.

*This resource was automatically synchronized from the FRINK OKN registry.*
