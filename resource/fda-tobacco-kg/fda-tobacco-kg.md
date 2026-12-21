---
id: fda-tobacco-kg
name: FDA Tobacco Knowledge Graph
description: 'FDA Center for Tobacco Products data as RDF: the Searchable Tobacco
  Products Database, tobacco marketing orders, tobacco product problem reports and
  the Center''s published research datasets on harm perception, prevention advertising
  and the smokefree.gov program.'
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
- id: fda-tobacco-kg.tpf
  name: FDA Tobacco Knowledge Graph TPF
  description: Triple Pattern Fragments endpoint for FDA Tobacco Knowledge Graph
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/fda-tobacco-kg/latest/tpf
  original_source:
  - source: fda-tobacco-kg
    relation_type: prov:hadPrimarySource
  format: http
- id: fda-tobacco-kg.graph
  name: FDA Tobacco Knowledge Graph (HDT)
  description: FDA Tobacco Knowledge Graph, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/fda-tobacco-kg/latest/export/data.hdt
  original_source:
  - source: fda-tobacco-kg
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- public health
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
FDA Tobacco Knowledge Graph

## Description

FDA Center for Tobacco Products data as RDF: the Searchable Tobacco Products Database, tobacco marketing orders, tobacco product problem reports and the Center's published research datasets on harm perception, prevention advertising and the smokefree.gov program.

*This resource was automatically synchronized from the FRINK OKN registry.*
