---
id: graphmert-diabetes
name: GraphMERT Diabetes KG
description: Diabetes-related biomedical knowledge graph extracted from PubMed Central
  abstracts with GraphMERT, with per-triple provenance.
activity_status: active
homepage_url: https://openreview.net/forum?id=tnXSdDhvqc
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
contacts:
- category: Individual
  label: Margarita Belova
  contact_details:
  - contact_type: email
    value: margarita.bel@princeton.edu
  - contact_type: github
    value: across-stars
products:
- id: graphmert-diabetes.sparql
  name: GraphMERT Diabetes KG SPARQL
  description: SPARQL endpoint for GraphMERT Diabetes KG
  category: ProgrammingInterface
  product_url: https://apps.okn.us/graphmert-diabetes/sparql
  original_source:
  - source: graphmert-diabetes
    relation_type: prov:hadPrimarySource
  format: http
collection:
- okn
domains:
- biomedical
- diabetes mellitus
- literature
- natural language processing
- information technology
- machine learning
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
GraphMERT Diabetes KG

## Description

Diabetes-related biomedical knowledge graph extracted from PubMed Central abstracts with GraphMERT, with per-triple provenance.

As of December 2026 the graph is served through a SPARQL endpoint only; the FRINK registry lists no download.

*This resource was automatically synchronized from the FRINK OKN registry.*
