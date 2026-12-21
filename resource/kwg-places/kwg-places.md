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
description: Place and region identifiers from KnowWhereGraph (global administrative
  areas, US Census regions, ZIP code areas, weather forecast zones, judicial districts,
  GNIS features, and highways) with their relations to each other and to S2 cells.
domains:
- environment
- geographic information systems
- transportation
homepage_url: https://knowwheregraph.org/
id: kwg-places
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: KnowWhereGraph Places
products:
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Places
  format: http
  id: kwg-places.tpf
  name: KnowWhereGraph Places TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-places
  product_url: https://apps.okn.us/kgf/kwg-places/latest/tpf
- category: GraphProduct
  description: KnowWhereGraph Places, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  format: hdt
  id: kwg-places.graph
  name: KnowWhereGraph Places (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-places
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: gadm
  - relation_type: prov:hadPrimarySource
    source: us-census
  - relation_type: prov:hadPrimarySource
    source: gnis
  - relation_type: prov:hadPrimarySource
    source: nhpn
  product_file_size: 14090410461
  product_url: https://apps.okn.us/kgf/kwg-places/latest/export/data.hdt
---
KnowWhereGraph Places

## Description

Place and region identifiers from KnowWhereGraph (global administrative areas, US Census regions, ZIP code areas, weather forecast zones, judicial districts, GNIS features, and highways) with their relations to each other and to S2 cells.

*This resource was automatically synchronized from the FRINK OKN registry.*