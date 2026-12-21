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
description: Environmental observation layers from KnowWhereGraph, covering SSURGO
  soils, the USDA Cropland Data Layer, EPA air quality measurements, and NOAA climate
  division observations for the United States.
domains:
- environment
- geographic information systems
- agriculture
- air pollution
- climate
homepage_url: https://knowwheregraph.org/
id: kwg-environment
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: KnowWhereGraph Environment
products:
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Environment
  format: http
  id: kwg-environment.tpf
  name: KnowWhereGraph Environment TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-environment
  product_url: https://apps.okn.us/kgf/kwg-environment/latest/tpf
- category: GraphProduct
  description: KnowWhereGraph Environment, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  format: hdt
  id: kwg-environment.graph
  name: KnowWhereGraph Environment (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-environment
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: ssurgo
  - relation_type: prov:hadPrimarySource
    source: cropland-data-layer
  - relation_type: prov:hadPrimarySource
    source: epa-aqs
  - relation_type: prov:hadPrimarySource
    source: noaa-ncei
  product_file_size: 219849505490
  product_url: https://apps.okn.us/kgf/kwg-environment/latest/export/data.hdt
---
KnowWhereGraph Environment

## Description

Environmental observation layers from KnowWhereGraph, covering SSURGO soils, the USDA Cropland Data Layer, EPA air quality measurements, and NOAA climate division observations for the United States.

*This resource was automatically synchronized from the FRINK OKN registry.*