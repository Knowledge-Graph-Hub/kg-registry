---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  label: Nicole Vasilevsky
  orcid: 0000-0001-5208-3432
  contact_details:
  - contact_type: email
    value: vasilevs@ohsu.edu
  - contact_type: github
    value: nicolevasilevsky
creation_date: '2025-09-29T00:00:00Z'
description: CHEBI provides a distinct role hierarchy. Chemicals in the structural
  hierarchy are connected via a 'has role' relation. CHIRO provides links from these
  roles to useful other classes in other ontologies. This will allow direct connection
  between chemical structures (small molecules, drugs) and what they do. This could
  be formalized using 'capable of', in the same way Uberon and the Cell Ontology link
  structures to processes.
domains:
- chemistry and biochemistry
homepage_url: https://github.com/obophenotype/chiro
id: chiro
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/cc-zero.png
name: CHEBI Integrated Role Ontology
products:
- category: OntologyProduct
  description: CHEBI Integrated Role Ontology in OWL format
  format: owl
  id: chiro.owl
  latest_version: '2026-08-24'
  name: chiro.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chiro
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 294510
  product_url: http://purl.obolibrary.org/obo/chiro.owl
- category: OntologyProduct
  description: CHEBI Integrated Role Ontology in OBO format
  format: obo
  id: chiro.obo
  latest_version: '2026-08-24'
  name: chiro.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chiro
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 72747
  product_url: http://purl.obolibrary.org/obo/chiro.obo
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of CHEBI Integrated Role Ontology (CHIRO), produced
    by KG-Bioportal from the BioPortal submission. The archive contains CHIRO_nodes.tsv
    and CHIRO_edges.tsv.
  edge_count: 466
  format: kgx
  id: chiro.kg-bioportal
  name: CHIRO KGX graph (KG-Bioportal)
  node_count: 429
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chiro
  product_file_size: 10920
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/CHIRO.tar.gz
publications:
- authors:
  - Charles Tapley Hoyt
  - Christopher Mungall
  - Nicole Vasilevsky
  - Daniel Domingo-Fernández
  - Matthew Healy
  - Viswa Colluru
  doi: 10.26434/chemrxiv.12591221
  id: https://doi.org/10.26434/chemrxiv.12591221
  title: Extension of Roles in the ChEBI Ontology
  year: '2020'
repository: https://github.com/obophenotype/chiro
semantic_farm_prefixes:
- chiro
---
## Description

CHEBI provides a distinct role hierarchy. Chemicals in the structural hierarchy are connected via a 'has role' relation. CHIRO provides links from these roles to useful other classes in other ontologies. This will allow direct connection between chemical structures (small molecules, drugs) and what they do. This could be formalized using 'capable of', in the same way Uberon and the Cell Ontology link structures to processes.

## Contacts

- Nicole Vasilevsky (vasilevs@ohsu.edu) [ORCID: 0000-0001-5208-3432](https://orcid.org/0000-0001-5208-3432)

## Products

### chiro.owl

CHEBI Integrated Role Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/chiro.owl](http://purl.obolibrary.org/obo/chiro.owl)

**Format**: owl

### chiro.obo

CHEBI Integrated Role Ontology in OBO format

**URL**: [http://purl.obolibrary.org/obo/chiro.obo](http://purl.obolibrary.org/obo/chiro.obo)

**Format**: obo

## Publications

- [Extension of Roles in the ChEBI Ontology](https://doi.org/10.26434/chemrxiv.12591221)

**Domains**: chemistry and biochemistry

---

*This resource was automatically synchronized from the OBO Foundry registry.*
