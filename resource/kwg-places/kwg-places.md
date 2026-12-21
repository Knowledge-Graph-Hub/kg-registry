---
id: kwg-places
name: KnowWhereGraph Places
description: Place and region identifiers from KnowWhereGraph (global administrative
  areas, US Census regions, ZIP code areas, weather forecast zones, judicial districts,
  GNIS features, and highways) with their relations to each other and to S2 cells.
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
- id: kwg-places.tpf
  name: KnowWhereGraph Places TPF
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Places
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/kwg-places/latest/tpf
  original_source:
  - source: kwg-places
    relation_type: prov:hadPrimarySource
  format: http
- id: kwg-places.graph
  name: KnowWhereGraph Places (HDT)
  description: KnowWhereGraph Places, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/kwg-places/latest/export/data.hdt
  original_source:
  - source: kwg-places
    relation_type: prov:hadPrimarySource
  - source: knowwheregraph
    relation_type: prov:wasDerivedFrom
  - source: gadm
    relation_type: prov:hadPrimarySource
  - source: us-census
    relation_type: prov:hadPrimarySource
  - source: gnis
    relation_type: prov:hadPrimarySource
  - source: nhpn
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- environment
- geographic information systems
- transportation
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
KnowWhereGraph Places

## Description

Place and region identifiers from KnowWhereGraph (global administrative areas, US Census regions, ZIP code areas, weather forecast zones, judicial districts, GNIS features, and highways) with their relations to each other and to S2 cells.

*This resource was automatically synchronized from the FRINK OKN registry.*
