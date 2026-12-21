---
id: medical-device-kg
name: Medical Device Knowledge Graph
description: Public FDA medical-device data in one linked graph, covering clearances
  and approvals, UDI device records, MAUDE adverse events, recalls, establishments,
  standards, and 21 CFR.
activity_status: active
homepage_url: https://bmedesign.org/knowledgegraph
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
contacts:
- category: Individual
  label: Dr. Roche C. de Guzman
  contact_details:
  - contact_type: email
    value: RocheRey.C.DeGuzman@hofstra.edu
  - contact_type: github
    value: Roche619
- category: Individual
  label: Dr. Marco Romanelli
  contact_details:
  - contact_type: email
    value: Marco.Romanelli@hofstra.edu
  - contact_type: github
    value: marcoromanelli-github
- category: Individual
  label: Prabhjot Singh
  contact_details:
  - contact_type: email
    value: psingh37@pride.hofstra.edu
  - contact_type: github
    value: Prabhadeus
- category: Individual
  label: Mustafa Bukhari
  contact_details:
  - contact_type: email
    value: mbukhari1@pride.hofstra.edu
  - contact_type: github
    value: MustafaSBny
products:
- id: medical-device-kg.sparql
  name: Medical Device Knowledge Graph SPARQL
  description: SPARQL endpoint for Medical Device Knowledge Graph
  category: ProgrammingInterface
  product_url: https://apps.okn.us/medical-device-kg/sparql
  original_source:
  - source: medical-device-kg
    relation_type: prov:hadPrimarySource
  format: http
- id: medical-device-kg.tpf
  name: Medical Device Knowledge Graph TPF
  description: Triple Pattern Fragments endpoint for Medical Device Knowledge Graph
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/medical-device-kg/latest/tpf
  original_source:
  - source: medical-device-kg
    relation_type: prov:hadPrimarySource
  format: http
- id: medical-device-kg.graph
  name: Medical Device Knowledge Graph (HDT)
  description: Medical Device Knowledge Graph, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/medical-device-kg/latest/export/data.hdt
  original_source:
  - source: medical-device-kg
    relation_type: prov:hadPrimarySource
  - source: maude
    relation_type: prov:hadPrimarySource
  - source: openfda
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- biomedical
- pharmacology
- pharmacovigilance
- public health
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
Medical Device Knowledge Graph

## Description

Public FDA medical-device data in one linked graph, covering clearances and approvals, UDI device records, MAUDE adverse events, recalls, establishments, standards, and 21 CFR.

*This resource was automatically synchronized from the FRINK OKN registry.*
