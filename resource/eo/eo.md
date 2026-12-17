---
activity_status: inactive
category: Ontology
collection:
- obo-foundry
- ber
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: jaiswalp@science.oregonstate.edu
  - contact_type: github
    value: jaiswalp
  label: Pankaj Jaiswal
  orcid: 0000-0002-1005-8383
creation_date: '2025-09-29T00:00:00Z'
description: A structured, controlled vocabulary which describes the treatments, growing
  conditions, and/or study types used in plant biology experiments. It is obsolete
  and has been replaced by the Plant Experimental Conditions Ontology (PECO).
domains:
- environment
- organisms
- plants
homepage_url: http://planteome.org/
id: eo
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Plant Environment Ontology
products:
- category: OntologyProduct
  description: Archived copy of the Plant Environment Ontology in OWL format, from
    the last OWL file committed before the move to PECO (2017-06-06). The original
    OBO PURL no longer resolves.
  format: owl
  id: eo.owl
  latest_version: '2017-06-06'
  name: EO OWL (archived)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: eo
  product_file_size: 872623
  product_url: https://raw.githubusercontent.com/Planteome/plant-experimental-conditions-ontology/5216fb0be03b6e578aaae7e3d84b95df99166ccd/plant-environment-ontology.obo.owl
- category: OntologyProduct
  description: Archived copy of the Plant Environment Ontology in OBO format, from
    the last OBO edit committed before the move to PECO (2017-08-31). It is slightly
    newer than the archived OWL file. The original OBO PURL no longer resolves.
  format: obo
  id: eo.obo
  latest_version: '2017-08-31'
  name: EO OBO (archived)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: eo
  product_file_size: 158877
  product_url: https://raw.githubusercontent.com/Planteome/plant-experimental-conditions-ontology/8a25de6c702f8b199b108874f72dc074d81b272f/plant-environment-ontology.obo
- category: OntologyProduct
  description: FoodOn ontology with import file references and over 9,000 food products
  format: owl
  id: foodon.owl
  name: FoodOn ontology with import file references and over 9,000 food products
  original_source:
  - relation_type: prov:hadPrimarySource
    source: foodon
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: envo
  - relation_type: prov:hadPrimarySource
    source: eo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 2852449
  product_url: http://purl.obolibrary.org/obo/foodon.owl
publications:
- authors:
  - Walls RL
  - Athreya B
  - Cooper L
  - Elser J
  - Gandolfo MA
  - Jaiswal P
  - Mungall CJ
  - Preece J
  - Rensing S
  - Smith B
  - Stevenson DW
  doi: 10.3732/ajb.1200222
  id: https://www.ncbi.nlm.nih.gov/pubmed/22847540
  journal: Am J Bot
  title: Ontologies as integrative tools for plant science.
  year: '2012'
repository: https://github.com/Planteome/plant-experimental-conditions-ontology
semantic_farm_prefixes:
- eo
synonyms:
- EO
use_instead:
- peco
---

# Plant Environment Ontology

The Plant Environment Ontology (EO) is a structured, controlled vocabulary for treatments, growing conditions and
study types in plant biology experiments. It is obsolete. Its replacement is the
Plant Experimental Conditions Ontology (PECO).

To move annotations from EO to PECO, replace `EO:nnnnnnn` with `PECO:nnnnnnn`: the numeric part of each identifier
was kept. For a more robust mapping, `peco.obo` lists the EO identifiers as `alt_id` values and `peco.owl` has the matching
`replaced_by` assertions.

The EO repository was renamed to become the PECO repository, so the old OBO PURLs return 404. The products here
point to the last EO files kept in that repository's history.
