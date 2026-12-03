---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: cp390@cam.ac.uk
  - contact_type: github
    value: Clare72
  label: Clare Pilgrim
  orcid: 0000-0002-1373-1705
creation_date: '2025-09-29T00:00:00Z'
description: A structured controlled vocabulary used for various aspects of annotation
  by FlyBase.
domains:
- organisms
- insects
homepage_url: http://purl.obolibrary.org/obo/fbcv
id: fbcv
infores_id: fbcv
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: FlyBase Controlled Vocabulary
products:
- category: OntologyProduct
  description: FlyBase Controlled Vocabulary in OWL format
  format: owl
  id: fbcv.owl
  name: fbcv.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fbcv
  product_file_size: 4294066
  product_url: http://purl.obolibrary.org/obo/fbcv.owl
- category: OntologyProduct
  description: FlyBase Controlled Vocabulary in OBO format
  format: obo
  id: fbcv.obo
  name: fbcv.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fbcv
  product_file_size: 568816
  product_url: http://purl.obolibrary.org/obo/fbcv.obo
- category: OntologyProduct
  description: FlyBase Controlled Vocabulary in JSON format
  format: json
  id: fbcv.json
  name: fbcv.json
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fbcv
  product_file_size: 2716834
  product_url: http://purl.obolibrary.org/obo/fbcv.json
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of FlyBase Controlled Vocabulary (FB-CV), produced
    by KG-Bioportal from the BioPortal submission. The archive contains FB-CV_nodes.tsv
    and FB-CV_edges.tsv.
  edge_count: 5471
  format: kgx
  id: fbcv.kg-bioportal
  latest_version: '2026-07-10'
  name: FB-CV KGX graph (KG-Bioportal)
  node_count: 2467
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fbcv
  product_file_size: 142353
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/FB-CV.tar.gz
- category: OntologyProduct
  description: The main ontology in OWL
  format: owl
  id: ontoavida.owl
  name: OWL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ontoavida
  - relation_type: prov:hadPrimarySource
    source: fbcv
  - relation_type: prov:hadPrimarySource
    source: gsso
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: stato
  product_file_size: 472853
  product_url: http://purl.obolibrary.org/obo/ontoavida.owl
- category: OntologyProduct
  description: Equivalent to ontoavida.owl, in obo format
  format: obo
  id: ontoavida.obo
  name: OBO
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ontoavida
  - relation_type: prov:hadPrimarySource
    source: fbcv
  - relation_type: prov:hadPrimarySource
    source: gsso
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: stato
  product_file_size: 240082
  product_url: http://purl.obolibrary.org/obo/ontoavida.obo
publications: []
repository: https://github.com/FlyBase/flybase-controlled-vocabulary
semantic_farm_prefixes:
- fbcv
---
## Description

A structured controlled vocabulary used for various aspects of annotation by FlyBase.

## Contacts

- Clare Pilgrim (cp390@cam.ac.uk) [ORCID: 0000-0002-1373-1705](https://orcid.org/0000-0002-1373-1705)

## Products

### fbcv.owl

FlyBase Controlled Vocabulary in OWL format

**URL**: [http://purl.obolibrary.org/obo/fbcv.owl](http://purl.obolibrary.org/obo/fbcv.owl)

**Format**: owl

### fbcv.obo

FlyBase Controlled Vocabulary in OBO format

**URL**: [http://purl.obolibrary.org/obo/fbcv.obo](http://purl.obolibrary.org/obo/fbcv.obo)

**Format**: obo

### fbcv.json

FlyBase Controlled Vocabulary in JSON format

**URL**: [http://purl.obolibrary.org/obo/fbcv.json](http://purl.obolibrary.org/obo/fbcv.json)

**Format**: json

**Domains**: biological systems

---

*This resource was automatically synchronized from the OBO Foundry registry.*