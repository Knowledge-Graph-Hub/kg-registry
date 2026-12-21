---
id: kwg-hazards
name: KnowWhereGraph Hazards
description: Natural hazard and disaster layers from KnowWhereGraph, covering storms,
  hurricanes, earthquakes, wildfires, smoke, drought, FEMA disaster declarations,
  and ReliefWeb reports, located by S2 cell and administrative region.
activity_status: active
homepage_url: https://knowwheregraph.org/
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
contacts:
- category: Individual
  label: Shirly Stephen
  contact_details:
  - contact_type: email
    value: shirlystephen@ucsb.edu
  - contact_type: github
    value: shirlysteph
- category: Individual
  label: Cogan Shimizu
  contact_details:
  - contact_type: email
    value: cogan.shimizu@wright.edu
  - contact_type: github
    value: cogan-shimizu
products:
- id: kwg-hazards.tpf
  name: KnowWhereGraph Hazards TPF
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Hazards
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/kwg-hazards/latest/tpf
  original_source:
  - source: kwg-hazards
    relation_type: prov:hadPrimarySource
  format: http
- id: kwg-hazards.graph
  name: KnowWhereGraph Hazards (HDT)
  description: KnowWhereGraph Hazards, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/kwg-hazards/latest/export/data.hdt
  original_source:
  - source: kwg-hazards
    relation_type: prov:hadPrimarySource
  - source: knowwheregraph
    relation_type: prov:wasDerivedFrom
  - source: openfema
    relation_type: prov:hadPrimarySource
  - source: reliefweb
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- public health
- disasters
- environment
- wildfires
- climate
- geographic information systems
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
KnowWhereGraph Hazards

## Description

Natural hazard and disaster layers from KnowWhereGraph, covering storms, hurricanes, earthquakes, wildfires, smoke, drought, FEMA disaster declarations, and ReliefWeb reports, located by S2 cell and administrative region.

*This resource was automatically synchronized from the FRINK OKN registry.*
