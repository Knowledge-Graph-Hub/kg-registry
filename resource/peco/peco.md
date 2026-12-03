---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: jaiswalp@science.oregonstate.edu
  - contact_type: github
    value: jaiswalp
  label: Pankaj Jaiswal
  orcid: 0000-0002-1005-8383
creation_date: '2025-07-10T00:00:00Z'
description: A structured, controlled vocabulary which describes the treatments, growing
  conditions, and/or study types used in plant biology experiments.
domains:
- organisms
- plants
- agriculture
- general
homepage_url: http://planteome.org/
id: peco
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Plant Experimental Conditions Ontology
products:
- category: OntologyProduct
  description: Plant Experimental Conditions Ontology in OWL format
  format: owl
  id: peco.owl
  name: peco.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: peco
  product_file_size: 82622
  product_url: http://purl.obolibrary.org/obo/peco.owl
- category: OntologyProduct
  description: Plant Experimental Conditions Ontology in OBO format
  format: obo
  id: peco.obo
  name: peco.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: peco
  product_file_size: 67259
  product_url: http://purl.obolibrary.org/obo/peco.obo
- category: GraphProduct
  description: Merged knowledge graph data files containing over 400,000 nodes and
    5,000,000 edges integrating gene expression, molecular interactions, functions,
    pathways, homology-based annotations, and environmental exposures from Planteome,
    EMBL-EBI Expression Atlas, and other sources. Available as tab-separated value
    files in KGX format with nodes and edges following the Biolink model.
  format: kgx
  id: genophenoenvo-kg.data
  name: GenoPhenoEnvo KG Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: genophenoenvo-kg
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: po
  - relation_type: prov:hadPrimarySource
    source: to
  - relation_type: prov:hadPrimarySource
    source: peco
  - relation_type: prov:hadPrimarySource
    source: tair
  - relation_type: prov:hadPrimarySource
    source: interpro
  product_url: https://datacommons.cyverse.org/browse/iplant/home/shared/genophenoenvo
- category: OntologyProduct
  description: Contains all AgrO terms and links to other relevant ontologies.
  format: owl
  id: agro.owl
  name: AgrO
  original_source:
  - relation_type: prov:hadPrimarySource
    source: agro
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: envo
  - relation_type: prov:hadPrimarySource
    source: foodon
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: iao
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: peco
  - relation_type: prov:hadPrimarySource
    source: po
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: to
  - relation_type: prov:hadPrimarySource
    source: uo
  - relation_type: prov:hadPrimarySource
    source: xco
  product_file_size: 463598
  product_url: http://purl.obolibrary.org/obo/agro.owl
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
  - Cooper L
  - Meier A
  - Laporte MA
  - Elser JL
  - Mungall C
  - Sinn BT
  - Cavaliere D
  - Carbon S
  - Dunn NA
  - Smith B
  - Qu B
  - Preece J
  - Zhang E
  - Todorovic S
  - Gkoutos G
  - Doonan JH
  - Stevenson DW
  - Arnaud E
  - Jaiswal P
  doi: 10.1093/nar/gkx1152
  id: https://www.ncbi.nlm.nih.gov/pubmed/29186578
  journal: Nucleic Acids Res
  title: 'The Planteome database: an integrated resource for reference ontologies,
    plant genomics and phenomics.'
  year: '2018'
repository: https://github.com/Planteome/plant-experimental-conditions-ontology
semantic_farm_prefixes:
- peco
---
## Description

A structured, controlled vocabulary which describes the treatments, growing conditions, and/or study types used in plant biology experiments.

## Contacts

- Pankaj Jaiswal (jaiswalp@science.oregonstate.edu) [ORCID: 0000-0002-1005-8383](https://orcid.org/0000-0002-1005-8383)

## Products

### peco.owl

Plant Experimental Conditions Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/peco.owl](http://purl.obolibrary.org/obo/peco.owl)

**Format**: owl

### peco.obo

Plant Experimental Conditions Ontology in OBO format

**URL**: [http://purl.obolibrary.org/obo/peco.obo](http://purl.obolibrary.org/obo/peco.obo)

**Format**: obo

## Publications

- [The Planteome database: an integrated resource for reference ontologies, plant genomics and phenomics.](https://www.ncbi.nlm.nih.gov/pubmed/29186578)

**Domains**: biomedical

---

*This resource was automatically synchronized from the OBO Foundry registry.*