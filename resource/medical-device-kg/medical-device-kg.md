---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: RocheRey.C.DeGuzman@hofstra.edu
  - contact_type: github
    value: Roche619
  label: Dr. Roche C. de Guzman
- category: Individual
  contact_details:
  - contact_type: email
    value: Marco.Romanelli@hofstra.edu
  - contact_type: github
    value: marcoromanelli-github
  label: Dr. Marco Romanelli
- category: Individual
  contact_details:
  - contact_type: email
    value: psingh37@pride.hofstra.edu
  - contact_type: github
    value: Prabhadeus
  label: Prabhjot Singh
- category: Individual
  contact_details:
  - contact_type: email
    value: mbukhari1@pride.hofstra.edu
  - contact_type: github
    value: MustafaSBny
  label: Mustafa Bukhari
creation_date: '2026-12-21T00:00:00Z'
description: Public FDA medical-device data in one linked graph, covering clearances
  and approvals, UDI device records, MAUDE adverse events, recalls, establishments,
  standards, and 21 CFR.
domains:
- biomedical
- pharmacology
- pharmacovigilance
- public health
homepage_url: https://bmedesign.org/knowledgegraph
id: medical-device-kg
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
name: Medical Device Knowledge Graph
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for Medical Device Knowledge Graph
  format: http
  id: medical-device-kg.sparql
  name: Medical Device Knowledge Graph SPARQL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medical-device-kg
  product_url: https://apps.okn.us/medical-device-kg/sparql
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for Medical Device Knowledge Graph
  format: http
  id: medical-device-kg.tpf
  name: Medical Device Knowledge Graph TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medical-device-kg
  product_url: https://apps.okn.us/kgf/medical-device-kg/latest/tpf
- category: GraphProduct
  description: Medical Device Knowledge Graph, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  format: hdt
  id: medical-device-kg.graph
  name: Medical Device Knowledge Graph (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medical-device-kg
  - relation_type: prov:hadPrimarySource
    source: maude
  - relation_type: prov:hadPrimarySource
    source: openfda
  product_file_size: 22010491367
  product_url: https://apps.okn.us/kgf/medical-device-kg/latest/export/data.hdt
---
Medical Device Knowledge Graph

## Description

Public FDA medical-device data in one linked graph, covering clearances and approvals, UDI device records, MAUDE adverse events, recalls, establishments, standards, and 21 CFR.

*This resource was automatically synchronized from the FRINK OKN registry.*