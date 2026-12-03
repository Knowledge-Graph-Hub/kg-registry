---
activity_status: active
category: Ontology
collection:
- obo-foundry
- ber
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: rlwalls2008@gmail.com
  - contact_type: github
    value: ramonawalls
  label: Ramona Walls
  orcid: 0000-0001-8815-0078
creation_date: '2025-09-29T00:00:00Z'
description: An ontology to support the interoperability of biodiversity data, including
  data on museum collections, environmental/metagenomic samples, and ecological surveys.
domains:
- organisms
- biodiversity
homepage_url: https://github.com/BiodiversityOntologies/bco
id: bco
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/cc-zero.png
name: Biological Collections Ontology
products:
- category: OntologyProduct
  description: Biological Collections Ontology in OWL format
  format: owl
  id: bco.owl
  name: bco.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: bco
  product_file_size: 108849
  product_url: http://purl.obolibrary.org/obo/bco.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Biological Collections Ontology (BCO), produced
    by KG-Bioportal from the BioPortal submission. The archive contains BCO_nodes.tsv
    and BCO_edges.tsv.
  edge_count: 1287
  format: kgx
  id: bco.kg-bioportal
  latest_version: '2021-11-14'
  name: BCO KGX graph (KG-Bioportal)
  node_count: 860
  original_source:
  - relation_type: prov:hadPrimarySource
    source: bco
  product_file_size: 41667
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/BCO.tar.gz
- category: OntologyProduct
  description: FuTRES Ontology of Vertebrate Traits in OWL format
  format: owl
  id: fovt.owl
  name: fovt.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fovt
  - relation_type: prov:hadPrimarySource
    source: bco
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: bspo
  - relation_type: prov:hadPrimarySource
    source: iao
  - relation_type: prov:hadPrimarySource
    source: oba
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 2587818
  product_url: http://purl.obolibrary.org/obo/fovt.owl
- category: OntologyProduct
  description: FuTRES Ontology of Vertebrate Traits in OBO format
  format: obo
  id: fovt.obo
  name: fovt.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fovt
  - relation_type: prov:hadPrimarySource
    source: bco
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: bspo
  - relation_type: prov:hadPrimarySource
    source: iao
  - relation_type: prov:hadPrimarySource
    source: oba
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 1628339
  product_url: http://purl.obolibrary.org/obo/fovt.obo
publications:
- authors:
  - Ramona L. Walls
  - John Deck
  - Robert Guralnick
  - Steve Baskauf
  - Reed Beaman
  - Stanley Blum
  - Shawn Bowers
  - Pier Luigi Buttigieg
  - Neil Davies
  - Dag Endresen
  - Maria Alejandra Gandolfo
  - Robert Hanner
  - Alyssa Janning
  - Leonard Krishtalka
  - Andréa Matsunaga
  - Peter Midford
  - Norman Morrison
  - Éamonn Ó. Tuama
  - Mark Schildhauer
  - Barry Smith
  - Brian J. Stucky
  - Andrea Thomer
  - John Wieczorek
  - Jamie Whitacre
  - John Wooley
  doi: 10.1371/journal.pone.0089606
  id: https://doi.org/10.1371/journal.pone.0089606
  journal: PLoS ONE
  title: 'Semantics in Support of Biodiversity Knowledge Discovery: An Introduction
    to the Biological Collections Ontology and Related Ontologies'
  year: '2014'
repository: https://github.com/BiodiversityOntologies/bco
semantic_farm_prefixes:
- bco
---
## Description

An ontology to support the interoperability of biodiversity data, including data on museum collections, environmental/metagenomic samples, and ecological surveys.

## Contacts

- Ramona Walls (rlwalls2008@gmail.com) [ORCID: 0000-0001-8815-0078](https://orcid.org/0000-0001-8815-0078)

## Products

### bco.owl

Biological Collections Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/bco.owl](http://purl.obolibrary.org/obo/bco.owl)

**Format**: owl

## Publications

- [Semantics in Support of Biodiversity Knowledge Discovery: An Introduction to the Biological Collections Ontology and Related Ontologies](https://doi.org/10.1371/journal.pone.0089606)

**Domains**: biological systems

---

*This resource was automatically synchronized from the OBO Foundry registry.*