---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: jeetvora@gwu.edu
  - contact_type: github
    value: jeet-vora
  label: Jeet Vora
- category: Individual
  contact_details:
  - contact_type: email
    value: pmcneely@gwu.edu
  - contact_type: github
    value: pmcneely
  label: Patrick McNeely
- category: Individual
  contact_details:
  - contact_type: email
    value: sbhuiyan28@email.gwu.edu
  - contact_type: github
    value: ubhuiyan
  label: Urnisha Bhuiyan
- category: Individual
  contact_details:
  - contact_type: email
    value: mazumder@gwu.edu
  - contact_type: github
    value: rajamazumder
  label: Raja Mazumder
creation_date: '2026-12-21T00:00:00Z'
description: A knowledge graph of glycans, glycoproteins, genes that code for these
  proteins and glycosylation sites integrated with protein, gene, disease and publication
  data.
domains:
- biomedical
- chemistry and biochemistry
- glycomics
- proteomics
homepage_url: https://www.glygen.org/
id: glygenkg
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
name: GlyGen KG
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for GlyGen KG
  format: http
  id: glygenkg.sparql
  name: GlyGen KG SPARQL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: glygenkg
  product_url: https://apps.okn.us/glygenkg/sparql
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for GlyGen KG
  format: http
  id: glygenkg.tpf
  name: GlyGen KG TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: glygenkg
  product_url: https://apps.okn.us/kgf/glygenkg/latest/tpf
- category: GraphProduct
  description: GlyGen KG, as an HDT file from the Proto-OKN FRINK platform. The product
    URL always resolves to the latest release.
  format: hdt
  id: glygenkg.graph
  name: GlyGen KG (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: glygenkg
  - relation_type: prov:wasDerivedFrom
    source: glygen
  - relation_type: prov:hadPrimarySource
    source: uniprot
  product_file_size: 13117377
  product_url: https://apps.okn.us/kgf/glygenkg/latest/export/data.hdt
---
GlyGen KG

## Description

A knowledge graph of glycans, glycoproteins, genes that code for these proteins and glycosylation sites integrated with protein, gene, disease and publication data.

*This resource was automatically synchronized from the FRINK OKN registry.*