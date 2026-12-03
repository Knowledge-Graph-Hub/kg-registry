---
activity_status: inactive
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: bakerc@unb.ca
  label: Christopher Baker
  orcid: 0000-0003-4004-6479
creation_date: '2025-09-29T00:00:00Z'
description: An ontology representation of the LIPIDMAPS nomenclature classification.
domains:
- chemistry and biochemistry
homepage_url: https://obofoundry.org/ontology/lipro.html
id: lipro
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
name: Lipid Ontology
products:
- category: OntologyProduct
  description: OWL-DL edition of the Lipid Ontology (LiPrO), representing the LIPIDMAPS
    nomenclature classification. Served as an archived mirror via AberOWL; the original
    OBO PURL no longer resolves.
  format: owl
  id: lipro.owl
  name: Lipid Ontology OWL product
  original_source:
  - relation_type: prov:hadPrimarySource
    source: lipro
  - relation_type: prov:wasDerivedFrom
    source: aberowl
  product_file_size: 50539
  product_url: http://aber-owl.net/media/ontologies/LIPRO/4/lipro.owl
  warnings:
  - File was not able to be retrieved when checked on 2026-10-04. The AberOWL mirror
    returned HTTP 404 and LIPRO no longer appears in the AberOWL ontology list.
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Lipid Ontology (LIPRO), produced by KG-Bioportal
    from the BioPortal submission. The archive contains LIPRO_nodes.tsv and LIPRO_edges.tsv.
  edge_count: 17
  format: kgx
  id: lipro.kg-bioportal
  latest_version: See Remote Site
  name: LIPRO KGX graph (KG-Bioportal)
  node_count: 292
  original_source:
  - relation_type: prov:hadPrimarySource
    source: lipro
  product_file_size: 3285
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.08/LIPRO.tar.gz
publications:
- authors:
  - Chepelev LL
  - Riazanov A
  - Kouznetsov A
  - Low HS
  - Dumontier M
  - Baker CJO
  doi: 10.1186/1471-2105-12-303
  id: https://doi.org/10.1186/1471-2105-12-303
  journal: BMC Bioinformatics
  title: Prototype semantic infrastructure for automated small molecule classification
    and annotation in lipidomics
  year: '2011'
semantic_farm_prefixes:
- lipro
---
## Description

An ontology representation of the LIPIDMAPS nomenclature classification. The ontology
describes the LIPIDMAPS nomenclature classification explicitly using description logics
(OWL-DL). Lipid classes are organized hierarchically with the super-classes restricted
by generic necessary conditions; more specific necessary conditions define membership
requirements for sub-classes of lipid according to appropriate functional groups. Note:
this ontology is obsolete (deprecated) in the OBO Foundry.

## Contacts

- Christopher Baker (bakerc@unb.ca) [ORCID: 0000-0003-4004-6479](https://orcid.org/0000-0003-4004-6479)

**Domains**: chemistry and biochemistry

---

*This resource was automatically synchronized from the OBO Foundry registry.*