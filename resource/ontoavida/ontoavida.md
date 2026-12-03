---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  label: Miguel A. Fortuna
  orcid: 0000-0002-8374-1941
  contact_details:
  - contact_type: email
    value: fortuna@ebd.csic.es
  - contact_type: github
    value: miguelfortuna
creation_date: '2025-09-29T00:00:00Z'
description: OntoAvida develops an integrated vocabulary for the description of the
  most widely-used computational approach for studying evolution using digital organisms
  (i.e., self-replicating computer programs that evolve within a user-defined computational
  environment).
domains:
- biological systems
- information technology
homepage_url: https://gitlab.com/fortunalab/ontoavida
id: ontoavida
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: 'OntoAvida: ontology for Avida digital evolution platform'
products:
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
- category: GraphProduct
  compression: targz
  description: 'KGX TSV transform of OntoAvida: ontology for Avida digital evolution
    platform (ONTOAVIDA), produced by KG-Bioportal from the BioPortal submission.
    The archive contains ONTOAVIDA_nodes.tsv and ONTOAVIDA_edges.tsv.'
  edge_count: 807
  format: kgx
  id: ontoavida.kg-bioportal
  name: ONTOAVIDA KGX graph (KG-Bioportal)
  node_count: 741
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ontoavida
  product_file_size: 23451
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/ONTOAVIDA.tar.gz
publications:
- authors:
  - Raúl Ortega
  - Enrique Wulff
  - Miguel A. Fortuna
  doi: 10.1038/s41597-023-02514-3
  id: https://doi.org/10.1038/s41597-023-02514-3
  journal: Scientific Data
  title: Ontology for the Avida digital evolution platform
  year: '2023'
repository: https://gitlab.com/fortunalab/ontoavida
semantic_farm_prefixes:
- ontoavida
---
## Description

OntoAvida develops an integrated vocabulary for the description of the most widely-used computational approach for studying evolution using digital organisms (i.e., self-replicating computer programs that evolve within a user-defined computational environment).

## Contacts

- Miguel A. Fortuna (fortuna@ebd.csic.es) [ORCID: 0000-0002-8374-1941](https://orcid.org/0000-0002-8374-1941)

## Products

### OWL

The main ontology in OWL

**URL**: [http://purl.obolibrary.org/obo/ontoavida.owl](http://purl.obolibrary.org/obo/ontoavida.owl)

**Format**: owl

### OBO

Equivalent to ontoavida.owl, in obo format

**URL**: [http://purl.obolibrary.org/obo/ontoavida.obo](http://purl.obolibrary.org/obo/ontoavida.obo)

**Format**: obo

## Publications

- [Ontology for the Avida digital evolution platform](https://doi.org/10.1038/s41597-023-02514-3)

**Domains**: biological systems

---

*This resource was automatically synchronized from the OBO Foundry registry.*
