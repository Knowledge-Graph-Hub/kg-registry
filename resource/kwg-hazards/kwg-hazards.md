---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: shirlystephen@ucsb.edu
  - contact_type: github
    value: shirlysteph
  label: Shirly Stephen
- category: Individual
  contact_details:
  - contact_type: email
    value: cogan.shimizu@wright.edu
  - contact_type: github
    value: cogan-shimizu
  label: Cogan Shimizu
creation_date: '2026-12-21T00:00:00Z'
description: Natural hazard and disaster layers from KnowWhereGraph, covering storms,
  hurricanes, earthquakes, wildfires, smoke, drought, FEMA disaster declarations,
  and ReliefWeb reports, located by S2 cell and administrative region.
domains:
- public health
- disasters
- environment
- wildfires
- climate
- geographic information systems
homepage_url: https://knowwheregraph.org/
id: kwg-hazards
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: KnowWhereGraph Hazards
products:
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Hazards
  format: http
  id: kwg-hazards.tpf
  name: KnowWhereGraph Hazards TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-hazards
  product_url: https://apps.okn.us/kgf/kwg-hazards/latest/tpf
- category: GraphProduct
  description: KnowWhereGraph Hazards, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  format: hdt
  id: kwg-hazards.graph
  name: KnowWhereGraph Hazards (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-hazards
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: openfema
  - relation_type: prov:hadPrimarySource
    source: reliefweb
  product_file_size: 12091085892
  product_url: https://apps.okn.us/kgf/kwg-hazards/latest/export/data.hdt
---
KnowWhereGraph Hazards

## Description

Natural hazard and disaster layers from KnowWhereGraph, covering storms, hurricanes, earthquakes, wildfires, smoke, drought, FEMA disaster declarations, and ReliefWeb reports, located by S2 cell and administrative region.

*This resource was automatically synchronized from the FRINK OKN registry.*