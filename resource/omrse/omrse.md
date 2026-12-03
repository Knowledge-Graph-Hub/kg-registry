---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: hoganwr@gmail.com
  - contact_type: github
    value: hoganwr
  label: Bill Hogan
  orcid: 0000-0002-9881-1017
creation_date: '2025-07-10T00:00:00Z'
description: The Ontology for Modeling and Representation of Social Entities (OMRSE)
  is an OBO Foundry ontology that represents the various entities that arise from
  human social interactions, such as social acts, social roles, social groups, and
  organizations.
domains:
- biomedical
homepage_url: https://github.com/mcwdsi/OMRSE/wiki/OMRSE-Overview
id: omrse
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Ontology for Modeling and Representation of Social Entities
products:
- category: OntologyProduct
  description: Ontology for Modeling and Representation of Social Entities in OWL
    format
  format: owl
  id: omrse.owl
  name: omrse.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omrse
  product_file_size: 126133
  product_url: http://purl.obolibrary.org/obo/omrse.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Ontology for Modeling and Representation of Social
    Entities (OMRSE), produced by KG-Bioportal from the BioPortal submission. The
    archive contains OMRSE_nodes.tsv and OMRSE_edges.tsv.
  edge_count: 1341
  format: kgx
  id: omrse.kg-bioportal
  latest_version: '2026-07-08'
  name: OMRSE KGX graph (KG-Bioportal)
  node_count: 1399
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omrse
  product_file_size: 58290
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/OMRSE.tar.gz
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
publications:
- authors:
  - Hicks A
  - Hanna J
  - Welch D
  - Brochhausen M
  - Hogan WR
  doi: 10.1186/s13326-016-0087-8
  id: https://www.ncbi.nlm.nih.gov/pubmed/27406187
  journal: J Biomed Semantics
  title: 'The ontology of medically related social entities: recent developments'
  year: '2016'
repository: https://github.com/mcwdsi/OMRSE
semantic_farm_prefixes:
- omrse
taxon:
- NCBITaxon:9606
---
## Description

The Ontology for Modeling and Representation of Social Entities (OMRSE) is an OBO Foundry ontology that represents the various entities that arise from human social interactions, such as social acts, social roles, social groups, and organizations.

## Contacts

- Bill Hogan (hoganwr@gmail.com) [ORCID: 0000-0002-9881-1017](https://orcid.org/0000-0002-9881-1017)

## Products

### omrse.owl

Ontology for Modeling and Representation of Social Entities in OWL format

**URL**: [http://purl.obolibrary.org/obo/omrse.owl](http://purl.obolibrary.org/obo/omrse.owl)

**Format**: owl

## Publications

- [The ontology of medically related social entities: recent developments](https://www.ncbi.nlm.nih.gov/pubmed/27406187)

**Domains**: biomedical

**Taxon**: NCBITaxon:9606

---

*This resource was automatically synchronized from the OBO Foundry registry.*