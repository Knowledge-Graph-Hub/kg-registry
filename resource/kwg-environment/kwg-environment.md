---
id: kwg-environment
name: KnowWhereGraph Environment
description: Environmental observation layers from KnowWhereGraph, covering SSURGO
  soils, the USDA Cropland Data Layer, EPA air quality measurements, and NOAA climate
  division observations for the United States.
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
- id: kwg-environment.tpf
  name: KnowWhereGraph Environment TPF
  description: Triple Pattern Fragments endpoint for KnowWhereGraph Environment
  category: ProgrammingInterface
  product_url: https://apps.okn.us/kgf/kwg-environment/latest/tpf
  original_source:
  - source: kwg-environment
    relation_type: prov:hadPrimarySource
  format: http
- id: kwg-environment.graph
  name: KnowWhereGraph Environment (HDT)
  description: KnowWhereGraph Environment, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/kwg-environment/latest/export/data.hdt
  original_source:
  - source: kwg-environment
    relation_type: prov:hadPrimarySource
  - source: knowwheregraph
    relation_type: prov:wasDerivedFrom
  - source: ssurgo
    relation_type: prov:hadPrimarySource
  - source: cropland-data-layer
    relation_type: prov:hadPrimarySource
  - source: epa-aqs
    relation_type: prov:hadPrimarySource
  - source: noaa-ncei
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- environment
- geographic information systems
- agriculture
- air pollution
- climate
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
KnowWhereGraph Environment

## Description

Environmental observation layers from KnowWhereGraph, covering SSURGO soils, the USDA Cropland Data Layer, EPA air quality measurements, and NOAA climate division observations for the United States.

*This resource was automatically synchronized from the FRINK OKN registry.*
