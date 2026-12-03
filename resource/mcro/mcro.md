---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  label: Tuan Amith
  orcid: 0000-0003-4333-1857
  contact_details:
  - contact_type: email
    value: muamith@utmb.edu
  - contact_type: github
    value: ProfTuan
creation_date: '2025-09-29T00:00:00Z'
description: An ontology representing the structure of model card reports - reports
  that describe basic characteristics of machine learning models for the public and
  consumers.
domains:
- biomedical
- information technology
- machine learning
homepage_url: https://github.com/UTHealth-Ontology/MCRO
id: mcro
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Model Card Report Ontology
products:
- category: OntologyProduct
  description: Model Card Report Ontology in OWL format
  format: owl
  id: mcro.owl
  name: mcro.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mcro
  - relation_type: prov:hadPrimarySource
    source: iao
  - relation_type: prov:hadPrimarySource
    source: swo
  product_file_size: 7969
  product_url: http://purl.obolibrary.org/obo/mcro.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Model Card Report Ontology (MCRO), produced by
    KG-Bioportal from the BioPortal submission. The archive contains MCRO_nodes.tsv
    and MCRO_edges.tsv.
  edge_count: 124
  format: kgx
  id: mcro.kg-bioportal
  latest_version: '2023-03-07'
  name: MCRO KGX graph (KG-Bioportal)
  node_count: 92
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mcro
  product_file_size: 7532
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/MCRO.tar.gz
publications:
- authors:
  - Muhammad Tuan Amith
  - Licong Cui
  - Degui Zhi
  - Kirk Roberts
  - Xiaoqian Jiang
  - Fang Li
  - Evan Yu
  - Cui Tao
  doi: 10.1186/s12859-022-04797-6
  id: https://doi.org/10.1186/s12859-022-04797-6
  journal: BMC Bioinformatics
  title: Toward a standard formal semantic representation of the model card report
  year: '2022'
repository: https://github.com/UTHealth-Ontology/MCRO
semantic_farm_prefixes:
- mcro
---
## Description

An ontology representing the structure of model card reports - reports that describe basic characteristics of machine learning models for the public and consumers.

## Contacts

- Tuan Amith (muamith@utmb.edu) [ORCID: 0000-0003-4333-1857](https://orcid.org/0000-0003-4333-1857)

## Products

### mcro.owl

Model Card Report Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/mcro.owl](http://purl.obolibrary.org/obo/mcro.owl)

**Format**: owl

## Publications

- [Toward a standard formal semantic representation of the model card report](https://doi.org/10.1186/s12859-022-04797-6)

**Domains**: biomedical

---

*This resource was automatically synchronized from the OBO Foundry registry.*
