---
id: fda-drug-biologic-kg
name: FDA Drug and Biologic Knowledge Graph
description: 'FDA drug and biologic regulatory data as RDF, keyed on the application
  number (NDA, ANDA, BLA): Drugs@FDA, the NDC Directory, the Orange Book, the Purple
  Book, NSDE, SPL drug labels, drug shortages, complete response letters, establishment
  registries, inactive ingredients and drug master files, linked to FDA substances.'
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
- id: fda-drug-biologic-kg.graph
  name: FDA Drug and Biologic Knowledge Graph (HDT)
  description: FDA Drug and Biologic Knowledge Graph, as an HDT file from the Proto-OKN
    FRINK platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/fda-drug-biologic-kg/latest/export/data.hdt
  original_source:
  - source: fda-drug-biologic-kg
    relation_type: prov:hadPrimarySource
  - source: fda-orange-book
    relation_type: prov:hadPrimarySource
  - source: ndcd
    relation_type: prov:hadPrimarySource
  - source: dailymed
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- pharmacology
- clinical
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
FDA Drug and Biologic Knowledge Graph

## Description

FDA drug and biologic regulatory data as RDF, keyed on the application number (NDA, ANDA, BLA): Drugs@FDA, the NDC Directory, the Orange Book, the Purple Book, NSDE, SPL drug labels, drug shortages, complete response letters, establishment registries, inactive ingredients and drug master files, linked to FDA substances.

*This resource was automatically synchronized from the FRINK OKN registry.*
