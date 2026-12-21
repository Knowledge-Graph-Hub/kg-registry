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
description: Demographic and public health layers from KnowWhereGraph, covering US
  Census statistical areas, county-level public health indicators, hospitals, public
  health departments, and federally qualified health centers.
domains:
- public health
- social determinants of health
- organisms
- human populations
- environment
- geographic information systems
homepage_url: https://knowwheregraph.org/
id: kwg-society
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: KnowWhereGraph Society
products:
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Society
  format: http
  id: kwg-society.tpf
  name: KnowWhereGraph Society TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-society
  product_url: https://apps.okn.us/kgf/kwg-society/latest/tpf
- category: GraphProduct
  description: KnowWhereGraph Society, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  format: hdt
  id: kwg-society.graph
  name: KnowWhereGraph Society (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-society
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: us-census
  - relation_type: prov:hadPrimarySource
    source: cdc-places
  - relation_type: prov:hadPrimarySource
    source: hifld
  product_file_size: 228897419
  product_url: https://apps.okn.us/kgf/kwg-society/latest/export/data.hdt
---
KnowWhereGraph Society

## Description

Demographic and public health layers from KnowWhereGraph, covering US Census statistical areas, county-level public health indicators, hospitals, public health departments, and federally qualified health centers.

*This resource was automatically synchronized from the FRINK OKN registry.*