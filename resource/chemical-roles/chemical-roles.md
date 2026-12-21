---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: github
    value: chemical-roles
  label: chemical-roles
creation_date: '2026-12-21T00:00:00Z'
description: The Chemical Roles Graph (CRoG) links ChEBI terms describing chemical
  roles, such as inhibitors, agonists, and antagonists, to their targets in other
  vocabularies. It combines manually curated role annotations with ChEBI to export
  relations between chemicals and proteins, protein families, molecular functions,
  biological processes, phenotypes, and organisms.
domains:
- chemistry and biochemistry
- pharmacology
homepage_url: https://chemical-roles.github.io/chemical-roles/
id: chemical-roles
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: Chemical Roles Graph
products:
- category: Product
  description: Manually curated annotations linking chemical roles to targets in external
    vocabularies, with the type of modulation and the type of target
  format: tsv
  id: chemical-roles.xrefs
  name: Curated chemical role annotations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chemical-roles
  - relation_type: prov:wasDerivedFrom
    source: chebi
  product_file_size: 94054
  product_url: https://raw.githubusercontent.com/chemical-roles/chemical-roles/master/src/chemical_roles/resources/xrefs.tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: go
  - relation_type: prov:wasInformedBy
    source: efo
  - relation_type: prov:wasInformedBy
    source: ncit
- category: Product
  description: Relations between chemicals and their targets, exported by combining
    the curated role annotations with ChEBI and target vocabularies. The export of
    2021-02-22 contains 487,064 relations.
  format: tsv
  id: chemical-roles.relations
  name: Chemical Roles Graph relations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chemical-roles
  - relation_type: prov:wasDerivedFrom
    source: chebi
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: uniprot
  product_file_size: 38642626
  product_url: https://raw.githubusercontent.com/chemical-roles/chemical-roles/master/docs/_data/relations.tsv
- category: OntologyProduct
  description: Chemical Roles Graph export in OBO format
  format: obo
  id: chemical-roles.obo
  name: Chemical Roles Graph OBO export
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chemical-roles
  - relation_type: prov:wasDerivedFrom
    source: chebi
  product_file_size: 110943
  product_url: https://raw.githubusercontent.com/chemical-roles/chemical-roles/master/docs/_data/crog.obo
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
repository: https://github.com/chemical-roles/chemical-roles
synonyms:
- CRoG
---
## Description

The Chemical Roles Graph (CRoG) connects ChEBI chemical roles to the targets they act on, such as proteins, protein families, molecular functions, and biological processes. ChEBI describes many inhibitors, agonists, and antagonists without explicit links to those targets.

The repository holds the manually curated role annotations and exports that combine them with ChEBI. The published exports date from February 2021. Data are released under CC0 and code under the MIT License.
