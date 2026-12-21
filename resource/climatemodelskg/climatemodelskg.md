---
activity_status: active
category: KnowledgeGraph
collection:
- okn
- ber
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: climatepub4kg@tuprd.onmicrosoft.com
  - contact_type: github
    value: aayushacharya
  label: Aayush Acharya
- category: Individual
  contact_details:
  - contact_type: email
    value: mustapha.adamu@temple.edu
  label: Mustapha Adamu
creation_date: '2025-12-08T00:00:00Z'
description: Climate Models KG is a knowledge graph to support evaluation and development
  of climate models.
domains:
- environment
- information technology
- climate
homepage_url: https://registry.okn.us/registry/kgs/climatemodelskg/
id: climatemodelskg
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
name: Climate Models KG
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for Climate Models KG
  format: http
  id: climatemodelskg.sparql
  name: Climate Models KG SPARQL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: climatemodelskg
  product_url: https://apps.okn.us/climatemodelskg/sparql
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for Climate Models KG
  format: http
  id: climatemodelskg.tpf
  name: Climate Models KG TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: climatemodelskg
  product_url: https://apps.okn.us/kgf/climatemodelskg/latest/tpf
- category: GraphProduct
  description: RDF knowledge graph integrating climate model and dataset metadata
    (from ESGF, CMIP controlled vocabularies, and the NASA GCMD keyword taxonomy)
    with entities and relationships extracted from climate-science publications. Also
    served through the FRINK SPARQL and TPF endpoints. Distributed by the Proto-OKN
    FRINK platform as an HDT file; the product URL always resolves to the latest release.
  format: hdt
  id: climatemodelskg.graph
  name: Climate Models KG Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: climatemodelskg
  - relation_type: prov:hadPrimarySource
    source: esgf
  - relation_type: prov:hadPrimarySource
    source: cmip
  - relation_type: prov:hadPrimarySource
    source: gcmd
  product_file_size: 77018329
  product_url: https://apps.okn.us/kgf/climatemodelskg/latest/export/data.hdt
---
Climate Models KG

## Automated Evaluation

- View the automated evaluation: [climatemodelskg automated evaluation](climatemodelskg_eval_automated.html)