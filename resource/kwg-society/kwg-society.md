---
id: kwg-society
name: KnowWhereGraph Society
description: Demographic and public health layers from KnowWhereGraph, covering US
  Census statistical areas, county-level public health indicators, hospitals, public
  health departments, and federally qualified health centers.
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
- id: kwg-society.tpf
  name: KnowWhereGraph Society TPF
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Society
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/kwg-society/latest/tpf
  original_source:
  - source: kwg-society
    relation_type: prov:hadPrimarySource
  format: http
- id: kwg-society.graph
  name: KnowWhereGraph Society (HDT)
  description: KnowWhereGraph Society, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/kwg-society/latest/export/data.hdt
  original_source:
  - source: kwg-society
    relation_type: prov:hadPrimarySource
  - source: knowwheregraph
    relation_type: prov:wasDerivedFrom
  - source: us-census
    relation_type: prov:hadPrimarySource
  - source: cdc-places
    relation_type: prov:hadPrimarySource
  - source: hifld
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- public health
- social determinants of health
- organisms
- human populations
- environment
- geographic information systems
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
KnowWhereGraph Society

## Description

Demographic and public health layers from KnowWhereGraph, covering US Census statistical areas, county-level public health indicators, hospitals, public health departments, and federally qualified health centers.

*This resource was automatically synchronized from the FRINK OKN registry.*
