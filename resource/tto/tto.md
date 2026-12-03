---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: balhoff@renci.org
  - contact_type: github
    value: balhoff
  label: Jim Balhoff
  orcid: 0000-0002-8688-6599
creation_date: '2025-09-29T00:00:00Z'
description: An ontology covering the taxonomy of teleosts (bony fish)
domains:
- organisms
- taxonomy
homepage_url: https://github.com/phenoscape/teleost-taxonomy-ontology
id: tto
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/cc-zero.png
name: Teleost taxonomy ontology
products:
- category: OntologyProduct
  description: Teleost taxonomy ontology in OBO format
  format: obo
  id: tto.obo
  name: tto.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: tto
  product_file_size: 2260220
  product_url: http://purl.obolibrary.org/obo/tto.obo
- category: OntologyProduct
  description: Teleost taxonomy ontology in OWL format
  format: owl
  id: tto.owl
  name: tto.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: tto
  product_file_size: 3526608
  product_url: http://purl.obolibrary.org/obo/tto.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Teleost Taxonomy Ontology (TTO), produced by KG-Bioportal
    from the BioPortal submission. The archive contains TTO_nodes.tsv and TTO_edges.tsv.
  edge_count: 77538
  format: kgx
  id: tto.kg-bioportal
  latest_version: unknown
  name: TTO KGX graph (KG-Bioportal)
  node_count: 38743
  original_source:
  - relation_type: prov:hadPrimarySource
    source: tto
  product_file_size: 995250
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/TTO.tar.gz
publications:
- authors:
  - Peter Midford
  - James Balhoff
  - Wasila Dahdul
  - Cartik Kothari
  - Hilmar Lapp
  - John Lundberg
  - Paula Mabee
  - Todd Vision
  - Monte Westerfield
  doi: 10.1038/npre.2010.4629.1
  id: https://doi.org/10.1038/npre.2010.4629.1
  journal: Nature Precedings
  title: The Teleost Taxonomy Ontology
  year: '2010'
repository: https://github.com/phenoscape/teleost-taxonomy-ontology
semantic_farm_prefixes:
- tto
taxon:
- NCBITaxon:32443
---
## Description

An ontology covering the taxonomy of teleosts (bony fish)

## Contacts

- Jim Balhoff (balhoff@renci.org) [ORCID: 0000-0002-8688-6599](https://orcid.org/0000-0002-8688-6599)

## Products

### tto.obo

Teleost taxonomy ontology in OBO format

**URL**: [http://purl.obolibrary.org/obo/tto.obo](http://purl.obolibrary.org/obo/tto.obo)

**Format**: obo

### tto.owl

Teleost taxonomy ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/tto.owl](http://purl.obolibrary.org/obo/tto.owl)

**Format**: owl

## Publications

- [The Teleost Taxonomy Ontology](https://doi.org/10.1038/npre.2010.4629.1)

**Domains**: biological systems

**Taxon**: NCBITaxon:32443

---

*This resource was automatically synchronized from the OBO Foundry registry.*