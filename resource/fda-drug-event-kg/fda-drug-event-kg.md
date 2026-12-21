---
id: fda-drug-event-kg
name: FDA Drug and Vaccine Adverse Event Knowledge Graph
description: FDA Adverse Event Reporting System (FAERS) and Vaccine Adverse Event
  Reporting System (VAERS) reports as RDF, with patient, drug, vaccine, reaction and
  outcome fields, linked to FDA applications, package NDCs and substances.
activity_status: active
homepage_url: https://github.com/medical-device-design/FDA-kg
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
contacts:
- category: Individual
  label: Roche de Guzman
  contact_details:
  - contact_type: email
    value: roche0619@outlook.com
  - contact_type: github
    value: Roche619
products:
- id: fda-drug-event-kg.code
  name: FDA-kg pipeline
  description: Source code, ontology and registry entries for the FDA regulated-products
    knowledge graphs, including the pipeline that builds this graph from FAERS and
    VAERS reports.
  category: ProcessProduct
  format: mixed
  product_url: https://github.com/medical-device-design/FDA-kg
  original_source:
  - source: fda-drug-event-kg
    relation_type: prov:hadPrimarySource
  - source: faers
    relation_type: prov:hadPrimarySource
collection:
- okn
domains:
- pharmacology
- pharmacovigilance
- immunology
- vaccines
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-12-21T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
FDA Drug and Vaccine Adverse Event Knowledge Graph

## Description

FDA Adverse Event Reporting System (FAERS) and Vaccine Adverse Event Reporting System (VAERS) reports as RDF, with patient, drug, vaccine, reaction and outcome fields, linked to FDA applications, package NDCs and substances.

As of December 2026 the FRINK registry lists this graph without a SPARQL or Triple Pattern Fragments endpoint or a download.

*This resource was automatically synchronized from the FRINK OKN registry.*
