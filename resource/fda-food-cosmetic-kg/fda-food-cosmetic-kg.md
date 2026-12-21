---
id: fda-food-cosmetic-kg
name: FDA Food and Cosmetic Knowledge Graph
description: FDA adverse event reports for foods, dietary supplements and cosmetics
  (CAERS and the cosmetic event reports), FDA's food ingredient inventories (Substances
  Added to Food, GRAS notices, food contact notifications, SCOGS, food-contact regulations,
  color additives and others), new dietary ingredient notifications and Total Diet
  Study results as RDF.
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
- id: fda-food-cosmetic-kg.tpf
  name: FDA Food and Cosmetic Knowledge Graph TPF
  description: Triple Pattern Fragments endpoint for FDA Food and Cosmetic Knowledge
    Graph
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/fda-food-cosmetic-kg/latest/tpf
  original_source:
  - source: fda-food-cosmetic-kg
    relation_type: prov:hadPrimarySource
  format: http
- id: fda-food-cosmetic-kg.graph
  name: FDA Food and Cosmetic Knowledge Graph (HDT)
  description: FDA Food and Cosmetic Knowledge Graph, as an HDT file from the Proto-OKN
    FRINK platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/fda-food-cosmetic-kg/latest/export/data.hdt
  original_source:
  - source: fda-food-cosmetic-kg
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- nutrition
- food
- public health
- toxicology
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
FDA Food and Cosmetic Knowledge Graph

## Description

FDA adverse event reports for foods, dietary supplements and cosmetics (CAERS and the cosmetic event reports), FDA's food ingredient inventories (Substances Added to Food, GRAS notices, food contact notifications, SCOGS, food-contact regulations, color additives and others), new dietary ingredient notifications and Total Diet Study results as RDF.

*This resource was automatically synchronized from the FRINK OKN registry.*
