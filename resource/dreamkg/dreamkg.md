---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  label: Yuzhou Chen
  contact_details:
  - contact_type: email
    value: yuzhou.chen@temple.edu
  - contact_type: github
    value: yuzhouguangc
- category: Individual
  contact_details:
  - contact_type: email
    value: yuzhou.chen@temple.edu
  label: Yuzhou Chen
description: Develop Dynamic, REsponsive, Adaptive, and Multifaceted Knowledge Graphs
  to Address Homelessness With Explainable AI
domains:
- public health
- biomedical
- social determinants of health
- information technology
- machine learning
homepage_url: https://dreamkg.com/
id: dreamkg
layout: resource_detail
name: DREAM-KG
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for DREAM-KG
  format: http
  id: dreamkg.sparql
  name: DREAM-KG SPARQL
  original_source:
  - source: dreamkg
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/dreamkg/sparql
- id: dreamkg.tpf
  name: DREAM-KG TPF
  description: Triple Pattern Fragments endpoint for DREAM-KG
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/dreamkg/latest/tpf
  original_source:
  - source: dreamkg
    relation_type: prov:hadPrimarySource
- category: GraphProduct
  description: DREAM-KG homelessness and social-services knowledge graph for the
    Philadelphia region, integrating social service directory records and provider
    reviews. Served via the DREAM-KG SPARQL and Triple Pattern Fragments endpoints.
  format: ttl
  id: dreamkg.graph
  is_public: true
  name: DREAM-KG Knowledge Graph
  product_url: https://dreamkg.com/
  original_source:
  - source: dreamkg
    relation_type: prov:hadPrimarySource
  - source: auntbertha
    relation_type: prov:hadPrimarySource
  - source: google-reviews
    relation_type: prov:hadPrimarySource
  secondary_source:
  - source: opendataphilly
    relation_type: prov:wasInfluencedBy
creation_date: '2025-12-08T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
DREAM-KG

## Automated Evaluation

- View the automated evaluation: [dreamkg automated evaluation](dreamkg_eval_automated.html)
