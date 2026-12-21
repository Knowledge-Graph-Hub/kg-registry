---
id: fda-animal-health-kg
name: FDA Animal Health Knowledge Graph
description: FDA Center for Veterinary Medicine adverse event reports for animal drugs
  and devices as RDF, with the animal, the drugs and active ingredients, doses, routes
  and outcomes for 1.38 million reports, plus the approved animal drug applications
  of Animal Drugs @ FDA (the Green Book).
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
- id: fda-animal-health-kg.tpf
  name: FDA Animal Health Knowledge Graph TPF
  description: Triple Pattern Fragments endpoint for FDA Animal Health Knowledge Graph
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/fda-animal-health-kg/latest/tpf
  original_source:
  - source: fda-animal-health-kg
    relation_type: prov:hadPrimarySource
  format: http
- id: fda-animal-health-kg.graph
  name: FDA Animal Health Knowledge Graph (HDT)
  description: FDA Animal Health Knowledge Graph, as an HDT file from the Proto-OKN
    FRINK platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/fda-animal-health-kg/latest/export/data.hdt
  original_source:
  - source: fda-animal-health-kg
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- pharmacology
- pharmacovigilance
- organisms
- domestic animals
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
FDA Animal Health Knowledge Graph

## Description

FDA Center for Veterinary Medicine adverse event reports for animal drugs and devices as RDF, with the animal, the drugs and active ingredients, doses, routes and outcomes for 1.38 million reports, plus the approved animal drug applications of Animal Drugs @ FDA (the Green Book).

*This resource was automatically synchronized from the FRINK OKN registry.*
