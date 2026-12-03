---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: smr@stowers.org
  - contact_type: github
    value: srobb1
  label: Sofia Robb
  orcid: 0000-0002-3528-5267
creation_date: '2025-09-29T00:00:00Z'
description: PLANA, the planarian anatomy ontology, encompasses the anatomy and life
  cycle stages for both __Schmidtea mediterranea__ biotypes.
domains:
- anatomy and development
homepage_url: https://github.com/obophenotype/planaria-ontology
id: plana
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/licenses/by/3.0/
  label: CC BY 3.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: planaria-ontology
products:
- category: OntologyProduct
  description: planaria-ontology in OWL format
  format: owl
  id: plana.owl
  name: plana.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: plana
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 178099
  product_url: http://purl.obolibrary.org/obo/plana.owl
- category: OntologyProduct
  description: planaria-ontology in OBO format
  format: obo
  id: plana.obo
  name: plana.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: plana
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 120490
  product_url: http://purl.obolibrary.org/obo/plana.obo
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Planarian Anatomy and Developmental Stage Ontolgoy
    (PLANA), produced by KG-Bioportal from the BioPortal submission. The archive contains
    PLANA_nodes.tsv and PLANA_edges.tsv.
  edge_count: 4198
  format: kgx
  id: plana.kg-bioportal
  latest_version: '2023-03-13'
  name: PLANA KGX graph (KG-Bioportal)
  node_count: 1488
  original_source:
  - relation_type: prov:hadPrimarySource
    source: plana
  product_file_size: 123647
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/PLANA.tar.gz
- category: OntologyProduct
  description: Planarian Phenotype Ontology in OWL format
  format: owl
  id: planp.owl
  name: planp.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: planp
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: plana
  - relation_type: prov:hadPrimarySource
    source: ro
  product_file_size: 535526
  product_url: http://purl.obolibrary.org/obo/planp.owl
- category: OntologyProduct
  description: Planarian Phenotype Ontology in OBO format
  format: obo
  id: planp.obo
  name: planp.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: planp
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: plana
  - relation_type: prov:hadPrimarySource
    source: ro
  product_file_size: 339560
  product_url: http://purl.obolibrary.org/obo/planp.obo
publications:
- authors:
  - Nowotarski SH
  - Davies EL
  - Robb SMC
  - Ross EJ
  - Matentzoglu N
  - Doddihal V
  - Mir M
  - McClain M
  - Sánchez Alvarado A
  doi: 10.1242/dev.196097
  id: https://www.ncbi.nlm.nih.gov/pubmed/34318308
  journal: Development
  title: 'Planarian Anatomy Ontology: a resource to connect data within and across
    experimental platforms'
  year: '2021'
repository: https://github.com/obophenotype/planaria-ontology
semantic_farm_prefixes:
- plana
---
## Description

PLANA, the planarian anatomy ontology, encompasses the anatomy and life cycle stages for both __Schmidtea mediterranea__ biotypes.

## Contacts

- Sofia Robb (smr@stowers.org) [ORCID: 0000-0002-3528-5267](https://orcid.org/0000-0002-3528-5267)

## Products

### plana.owl

planaria-ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/plana.owl](http://purl.obolibrary.org/obo/plana.owl)

**Format**: owl

### plana.obo

planaria-ontology in OBO format

**URL**: [http://purl.obolibrary.org/obo/plana.obo](http://purl.obolibrary.org/obo/plana.obo)

**Format**: obo

## Publications

- [Planarian Anatomy Ontology: a resource to connect data within and across experimental platforms](https://www.ncbi.nlm.nih.gov/pubmed/34318308)

**Domains**: anatomy and development

---

*This resource was automatically synchronized from the OBO Foundry registry.*