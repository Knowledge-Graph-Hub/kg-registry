---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: robert.hoehndorf@kaust.edu.sa
  - contact_type: github
    value: leechuck
  label: Robert Hoehndorf
  orcid: 0000-0001-8149-5890
creation_date: '2025-09-29T00:00:00Z'
description: Traits and phenotypes of flowering plants occurring in digitized Floras
domains:
- phenotype
- organisms
- plants
homepage_url: https://github.com/flora-phenotype-ontology/flopoontology
id: flopo
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/cc-zero.png
name: Flora Phenotype Ontology
products:
- category: OntologyProduct
  description: Flora Phenotype Ontology in OWL format
  format: owl
  id: flopo.owl
  name: flopo.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: flopo
  product_file_size: 767285
  product_url: http://purl.obolibrary.org/obo/flopo.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Flora Phenotype Ontology (FLOPO), produced by
    KG-Bioportal from the BioPortal submission. The archive contains FLOPO_nodes.tsv
    and FLOPO_edges.tsv.
  edge_count: 69743
  format: kgx
  id: flopo.kg-bioportal
  latest_version: '2026-07-31'
  name: FLOPO KGX graph (KG-Bioportal)
  node_count: 58680
  original_source:
  - relation_type: prov:hadPrimarySource
    source: flopo
  product_file_size: 2441725
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.08.02-6/FLOPO.tar.gz
- category: OntologyProduct
  description: Plant Gall Ontology in OWL format
  format: owl
  id: gallont.owl
  name: gallont.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gallont
  - relation_type: prov:hadPrimarySource
    source: caro
  - relation_type: prov:hadPrimarySource
    source: flopo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: po
  - relation_type: prov:hadPrimarySource
    source: poro
  - relation_type: prov:hadPrimarySource
    source: ro
  product_file_size: 91521
  product_url: http://purl.obolibrary.org/obo/gallont.owl
- category: OntologyProduct
  description: Plant Gall Ontology in OBO format
  format: obo
  id: gallont.obo
  name: gallont.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gallont
  - relation_type: prov:hadPrimarySource
    source: caro
  - relation_type: prov:hadPrimarySource
    source: flopo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: po
  - relation_type: prov:hadPrimarySource
    source: poro
  - relation_type: prov:hadPrimarySource
    source: ro
  product_file_size: 60631
  product_url: http://purl.obolibrary.org/obo/gallont.obo
publications:
- authors:
  - Hoehndorf R
  - Alshahrani M
  - Gkoutos GV
  - Gosline G
  - Groom Q
  - Hamann T
  - Kattge J
  - de Oliveira SM
  - Schmidt M
  - Sierra S
  - Smets E
  - Vos RA
  - Weiland C
  doi: 10.1186/s13326-016-0107-8
  id: https://www.ncbi.nlm.nih.gov/pubmed/27842607
  journal: J Biomed Semantics
  title: 'The flora phenotype ontology (FLOPO): tool for integrating morphological
    traits and phenotypes of vascular plants'
  year: '2016'
repository: https://github.com/flora-phenotype-ontology/flopoontology
semantic_farm_prefixes:
- flopo
taxon:
- NCBITaxon:33090
---
## Description

Traits and phenotypes of flowering plants occurring in digitized Floras

## Contacts

- Robert Hoehndorf (robert.hoehndorf@kaust.edu.sa) [ORCID: 0000-0001-8149-5890](https://orcid.org/0000-0001-8149-5890)

## Products

### flopo.owl

Flora Phenotype Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/flopo.owl](http://purl.obolibrary.org/obo/flopo.owl)

**Format**: owl

## Publications

- [The flora phenotype ontology (FLOPO): tool for integrating morphological traits and phenotypes of vascular plants](https://www.ncbi.nlm.nih.gov/pubmed/27842607)

**Domains**: biological systems

**Taxon**: NCBITaxon:33090

---

*This resource was automatically synchronized from the OBO Foundry registry.*