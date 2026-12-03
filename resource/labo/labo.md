---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  label: Paul Fabry
  orcid: 0000-0002-3336-2476
  contact_details:
  - contact_type: email
    value: paul.fabry@usherbrooke.ca
  - contact_type: github
    value: pfabry
creation_date: '2025-09-29T00:00:00Z'
description: LABO is an ontology of informational entities formalizing clinical laboratory
  tests prescriptions and reporting documents.
domains:
- biomedical
- information technology
- clinical
homepage_url: https://github.com/OpenLHS/LABO
id: labo
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: clinical LABoratory Ontology
products:
- category: OntologyProduct
  description: clinical LABoratory Ontology in OWL format
  format: owl
  id: labo.owl
  name: labo.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: labo
  - relation_type: prov:hadPrimarySource
    source: iao
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: ogms
  - relation_type: prov:hadPrimarySource
    source: omiabis
  - relation_type: prov:hadPrimarySource
    source: omrse
  - relation_type: prov:hadPrimarySource
    source: opmi
  product_file_size: 47001
  product_url: http://purl.obolibrary.org/obo/labo.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of clinical LABoratory Ontology (LABO), produced
    by KG-Bioportal from the BioPortal submission. The archive contains LABO_nodes.tsv
    and LABO_edges.tsv.
  edge_count: 547
  format: kgx
  id: labo.kg-bioportal
  name: LABO KGX graph (KG-Bioportal)
  node_count: 298
  original_source:
  - relation_type: prov:hadPrimarySource
    source: labo
  product_file_size: 15124
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/LABO.tar.gz
publications:
- authors:
  - Barton, Adrien
  - Fabry, Paul
  - Lavoie, Luc
  - Ethier, Jean-François
  doi: 10.5281/zenodo.6522019
  id: https://doi.org/10.5281/zenodo.6522019
  journal: Zenodo
  title: 'LABO: An Ontology for Laboratory Test Prescription and Reporting'
  year: '2019'
repository: https://github.com/OpenLHS/LABO
semantic_farm_prefixes:
- labo
taxon:
- NCBITaxon:9606
---
## Description

LABO is an ontology of informational entities formalizing clinical laboratory tests prescriptions and reporting documents.

## Contacts

- Paul Fabry (paul.fabry@usherbrooke.ca) [ORCID: 0000-0002-3336-2476](https://orcid.org/0000-0002-3336-2476)

## Products

### labo.owl

clinical LABoratory Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/labo.owl](http://purl.obolibrary.org/obo/labo.owl)

**Format**: owl

## Publications

- [LABO: An Ontology for Laboratory Test Prescription and Reporting](https://doi.org/10.5281/zenodo.6522019)

**Domains**: biomedical

**Taxon**: NCBITaxon:9606

---

*This resource was automatically synchronized from the OBO Foundry registry.*
