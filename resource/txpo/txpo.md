---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: yuki.yamagata@riken.jp
  - contact_type: github
    value: yuki-yamagata
  label: Yuki Yamagata
  orcid: 0000-0002-9673-1283
creation_date: '2025-09-29T00:00:00Z'
description: TOXic Process Ontology (TXPO) systematizes a wide variety of terms involving
  toxicity courses and processes. The first version of TXPO focuses on liver toxicity.
domains:
- chemistry and biochemistry
- toxicology
homepage_url: https://toxpilot.nibiohn.go.jp/
id: txpo
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/3.0/
  label: CC BY 3.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Toxic Process Ontology
products:
- category: OntologyProduct
  description: Toxic Process Ontology in OWL format
  format: owl
  id: txpo.owl
  name: txpo.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: txpo
  product_file_size: 1799724
  product_url: http://purl.obolibrary.org/obo/txpo.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Toxic Process Ontology (TXPO), produced by KG-Bioportal
    from the BioPortal submission. The archive contains TXPO_nodes.tsv and TXPO_edges.tsv.
  edge_count: 23316
  format: kgx
  id: txpo.kg-bioportal
  latest_version: 2022/12/07
  name: TXPO KGX graph (KG-Bioportal)
  node_count: 10304
  original_source:
  - relation_type: prov:hadPrimarySource
    source: txpo
  product_file_size: 798810
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/TXPO.tar.gz
publications:
- authors:
  - Yamagata Y
  - Yamada H
  doi: 10.1038/s41598-020-71370-7
  id: https://www.ncbi.nlm.nih.gov/pubmed/32883995
  journal: Sci Rep
  title: Ontological approach to the knowledge systematization of a toxic process
    and toxic course representation framework for early drug risk management
  year: '2020'
repository: https://github.com/txpo-ontology/TXPO
semantic_farm_prefixes:
- txpo
---
## Description

TOXic Process Ontology (TXPO) systematizes a wide variety of terms involving toxicity courses and processes. The first version of TXPO focuses on liver toxicity.

The original ToxPilot project site (https://toxpilot.nibiohn.go.jp/) is no longer reachable. The ontology continues to be maintained on GitHub (https://github.com/txpo-ontology/TXPO) and is distributed through the OBO Foundry.

## Contacts

- Yuki Yamagata (yuki.yamagata@riken.jp) [ORCID: 0000-0002-9673-1283](https://orcid.org/0000-0002-9673-1283)

## Products

### txpo.owl

Toxic Process Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/txpo.owl](http://purl.obolibrary.org/obo/txpo.owl)

**Format**: owl

## Publications

- [Ontological approach to the knowledge systematization of a toxic process and toxic course representation framework for early drug risk management](https://www.ncbi.nlm.nih.gov/pubmed/32883995)

**Domains**: chemistry and biochemistry

---

*This resource was automatically synchronized from the OBO Foundry registry.*