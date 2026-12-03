---
activity_status: inactive
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: smtifahim@gmail.com
  label: Fahim Imam
  orcid: 0000-0003-4752-543X
creation_date: '2025-09-29T00:00:00Z'
description: Description unavailable.
domains:
- anatomy and development
- neuroscience
homepage_url: http://neuinfo.org/
id: nif_grossanatomy
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
name: NIF Gross Anatomy
products:
- category: OntologyProduct
  description: Turtle (TTL) release of the NIF-GrossAnatomy ontology, preserved in
    the SciCrunch NIF-Ontology repository. This ontology is obsolete and replaced
    by UBERON.
  format: ttl
  id: nif_grossanatomy.ttl
  name: NIF Gross Anatomy ontology (Turtle)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nif_grossanatomy
  product_file_size: 1475624
  product_url: https://raw.githubusercontent.com/SciCrunch/NIF-Ontology/master/ttl/NIF-GrossAnatomy.ttl
- category: OntologyProduct
  description: Main NIFSTD ontology file in Turtle format from the master branch,
    which imports the NIF module files (cell, gross anatomy, dysfunction, function,
    investigation, molecule, quality, subcellular and neuron bridge modules) and bridge
    files to Uberon, ChEBI, the Disease Ontology, the Gene Ontology and an NCBITaxon
    slim. Also resolvable at http://ontology.neuinfo.org/NIF/ttl/nif.ttl.
  format: ttl
  id: nif-ontology.nif.ttl
  latest_version: 3.1 - January 15, 2018
  name: NIFSTD (nif.ttl, master branch)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nif-ontology
  - relation_type: prov:hadPrimarySource
    source: nif_cell
  - relation_type: prov:hadPrimarySource
    source: nif_dysfunction
  - relation_type: prov:hadPrimarySource
    source: nif_grossanatomy
  product_file_size: 1077
  product_url: https://raw.githubusercontent.com/SciCrunch/NIF-Ontology/master/ttl/nif.ttl
publications: []
semantic_farm_prefixes:
- nif.grossanatomy
use_instead:
- uberon
---
## Description

NIF-GrossAnatomy provides anatomical entities of relevance to neuroscience and contains most classes from BIRNLex-Anatomy. This ontology is obsolete and inactive; it has been replaced by UBERON, which should be referenced for anatomical terms.

## Contacts

- Fahim Imam (smtifahim@gmail.com) [ORCID: 0000-0003-4752-543X](https://orcid.org/0000-0003-4752-543X)

**Domains**: anatomy and development

---

*This resource was automatically synchronized from the OBO Foundry registry.*