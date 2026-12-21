---
id: fda-substance-kg
name: FDA Substance Knowledge Graph
description: FDA's Global Substance Registration System (GSRS) and UNII substance
  identifiers as RDF, with CAS, PubChem, DSSTox, RxCUI and other cross-references
  for linking drugs, foods, cosmetics, devices and chemical-safety graphs.
activity_status: active
homepage_url: https://github.com/medical-device-design/FDA-kg
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
contacts:
- category: Individual
  label: Roche de Guzman
  contact_details:
  - contact_type: email
    value: roche0619@outlook.com
  - contact_type: github
    value: Roche619
products:
- id: fda-substance-kg.tpf
  name: FDA Substance Knowledge Graph TPF
  description: Triple Pattern Fragments endpoint for FDA Substance Knowledge Graph
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/fda-substance-kg/latest/tpf
  original_source:
  - source: fda-substance-kg
    relation_type: prov:hadPrimarySource
  format: http
- id: fda-substance-kg.graph
  name: FDA Substance Knowledge Graph (HDT)
  description: FDA Substance Knowledge Graph, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/fda-substance-kg/latest/export/data.hdt
  original_source:
  - source: fda-substance-kg
    relation_type: prov:hadPrimarySource
  - source: unii
    relation_type: prov:hadPrimarySource
  - source: pubchem
    relation_type: prov:wasInfluencedBy
  - source: dsstoxdb
    relation_type: prov:wasInfluencedBy
  - source: rxnorm
    relation_type: prov:wasInfluencedBy
collection:
- okn
domains:
- chemistry and biochemistry
- cheminformatics
- pharmacology
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
FDA Substance Knowledge Graph

## Description

FDA's Global Substance Registration System (GSRS) and UNII substance identifiers as RDF, with CAS, PubChem, DSSTox, RxCUI and other cross-references for linking drugs, foods, cosmetics, devices and chemical-safety graphs.

*This resource was automatically synchronized from the FRINK OKN registry.*
