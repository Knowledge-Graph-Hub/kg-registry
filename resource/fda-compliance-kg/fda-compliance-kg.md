---
id: fda-compliance-kg
name: FDA Compliance Knowledge Graph
description: FDA recalls and enforcement reports for drugs and foods, warning letters,
  inspections, compliance actions, import refusals, Import Alerts and the import product
  code taxonomy as RDF, keyed on the FDA Establishment Identifier (FEI). The shared
  compliance hub for the FDA regulated-products graphs.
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
- id: fda-compliance-kg.tpf
  name: FDA Compliance Knowledge Graph TPF
  description: Triple Pattern Fragments endpoint for FDA Compliance Knowledge Graph
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/fda-compliance-kg/latest/tpf
  original_source:
  - source: fda-compliance-kg
    relation_type: prov:hadPrimarySource
  format: http
- id: fda-compliance-kg.graph
  name: FDA Compliance Knowledge Graph (HDT)
  description: FDA Compliance Knowledge Graph, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/fda-compliance-kg/latest/export/data.hdt
  original_source:
  - source: fda-compliance-kg
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- public health
- pharmacology
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
FDA Compliance Knowledge Graph

## Description

FDA recalls and enforcement reports for drugs and foods, warning letters, inspections, compliance actions, import refusals, Import Alerts and the import product code taxonomy as RDF, keyed on the FDA Establishment Identifier (FEI). The shared compliance hub for the FDA regulated-products graphs.

*This resource was automatically synchronized from the FRINK OKN registry.*
