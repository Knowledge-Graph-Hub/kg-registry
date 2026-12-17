---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: jimhu@tamu.edu
  - contact_type: github
    value: jimhu-tamu
  label: James C. Hu
  orcid: 0000-0001-9016-2684
creation_date: '2025-09-29T00:00:00Z'
description: An ontology of phenotypes covering microbes
domains:
- phenotype
- microbiology
homepage_url: http://microbialphenotypes.org
id: omp
last_modified_date: '2026-12-17T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/licenses/by/3.0/
  label: CC BY 3.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Ontology of Microbial Phenotypes
products:
- category: OntologyProduct
  description: Ontology of Microbial Phenotypes in OWL format
  format: owl
  id: omp.owl
  latest_version: '2024-03-25'
  name: omp.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omp
  product_file_size: 4511122
  product_url: http://purl.obolibrary.org/obo/omp.owl
- category: OntologyProduct
  description: Ontology of Microbial Phenotypes in OBO format
  format: obo
  id: omp.obo
  latest_version: '2024-03-25'
  name: omp.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omp
  product_file_size: 956565
  product_url: http://purl.obolibrary.org/obo/omp.obo
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Ontology of Microbial Phenotypes (OMP), produced
    by KG-Bioportal from the BioPortal submission. The archive contains OMP_nodes.tsv
    and OMP_edges.tsv.
  edge_count: 3815
  format: kgx
  id: omp.kg-bioportal
  latest_version: releases/2019-06-07
  name: OMP KGX graph (KG-Bioportal)
  node_count: 2445
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omp
  product_file_size: 90931
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/OMP.tar.gz
- category: OntologyProduct
  description: Microbial Conditions Ontology in OWL format
  format: owl
  id: mco.owl
  name: mco.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mco
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: micro
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: omit
  - relation_type: prov:hadPrimarySource
    source: omp
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: peco
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: zeco
  product_file_size: 772100
  product_url: http://purl.obolibrary.org/obo/mco.owl
- category: OntologyProduct
  description: Microbial Conditions Ontology in OBO format
  format: obo
  id: mco.obo
  name: mco.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mco
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: micro
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: omit
  - relation_type: prov:hadPrimarySource
    source: omp
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: peco
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: zeco
  product_file_size: 409757
  product_url: http://purl.obolibrary.org/obo/mco.obo
publications:
- authors:
  - Marcus C Chibucos
  - Adrienne E Zweifel
  - Jonathan C Herrera
  - William Meza
  - Shabnam Eslamfam
  - Peter Uetz
  - Deborah A Siegele
  - James C Hu
  - Michelle G Giglio
  doi: 10.1186/s12866-014-0294-3
  id: https://doi.org/10.1186/s12866-014-0294-3
  journal: BMC Microbiology
  title: An ontology for microbial phenotypes
  year: '2014'
repository: https://github.com/microbialphenotypes/OMP-ontology
semantic_farm_prefixes:
- omp
---
## Description

An ontology of phenotypes covering microbes

## Contacts

- James C. Hu (jimhu@tamu.edu) [ORCID: 0000-0001-9016-2684](https://orcid.org/0000-0001-9016-2684)

## Products

### omp.owl

Ontology of Microbial Phenotypes in OWL format

**URL**: [http://purl.obolibrary.org/obo/omp.owl](http://purl.obolibrary.org/obo/omp.owl)

**Format**: owl

### omp.obo

Ontology of Microbial Phenotypes in OBO format

**URL**: [http://purl.obolibrary.org/obo/omp.obo](http://purl.obolibrary.org/obo/omp.obo)

**Format**: obo

## Publications

- [An ontology for microbial phenotypes](https://doi.org/10.1186/s12866-014-0294-3)

**Domains**: biological systems

---

*This resource was automatically synchronized from the OBO Foundry registry.*