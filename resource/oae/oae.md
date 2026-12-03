---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: yongqunh@med.umich.edu
  - contact_type: github
    value: yongqunh
  label: Yongqunh He
  orcid: 0000-0001-9189-9661
creation_date: '2025-09-29T00:00:00Z'
description: A biomedical ontology in the domain of adverse events
domains:
- biomedical
- pharmacology
- pharmacovigilance
homepage_url: https://github.com/OAE-ontology/OAE/
id: oae
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Ontology of Adverse Events
products:
- category: OntologyProduct
  description: Ontology of Adverse Events in OWL format
  format: owl
  id: oae.owl
  name: oae.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oae
  product_file_size: 1274564
  product_url: http://purl.obolibrary.org/obo/oae.owl
- category: GraphProduct
  description: Merged KG with ontology-grounded KG and literature-based graph as TSV
    file
  format: tsv
  id: np-kg.graph.tsv
  name: NP-KG TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: np-kg
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: dideo
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: indra
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: oae
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: pheknowlator
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pw
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: semrep
  - relation_type: prov:hadPrimarySource
    source: so
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 1074149258
  product_url: https://zenodo.org/records/12536780/files/NP-KG_v3.0.0.tsv?download=1
- category: GraphProduct
  description: Merged KG with ontology-grounded KG and literature-based graph as NetworkX
    multidigraph object
  dump_format: gpickle
  format: mixed
  id: np-kg.graph.networkx
  name: NP-KG gpickle
  original_source:
  - relation_type: prov:hadPrimarySource
    source: np-kg
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: dideo
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: indra
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: oae
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: pheknowlator
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pw
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: semrep
  - relation_type: prov:hadPrimarySource
    source: so
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 936065236
  product_url: https://zenodo.org/records/12536780/files/NP-KG_v3.0.0.gpickle?download=1
publications:
- authors:
  - He Y
  - Sarntivijai S
  - Lin Y
  - Xiang Z
  - Guo A
  - Zhang S
  - Jagannathan D
  - Toldo L
  - Tao C
  - Smith B
  doi: 10.1186/2041-1480-5-29
  id: https://www.ncbi.nlm.nih.gov/pubmed/25093068
  journal: J Biomed Semantics
  title: OAE - The Ontology of Adverse Event
  year: '2014'
- authors:
  - Pan C
  - Yang Q
  - Zhang X
  - Luo S
  - He Y
  - Xie J
  doi: 10.1038/s41597-026-06584-x
  id: https://www.ncbi.nlm.nih.gov/pubmed/41526409
  journal: Sci Data
  title: The Ontology of Adverse Events in 2025
  year: '2026'
repository: https://github.com/OAE-ontology/OAE
semantic_farm_prefixes:
- oae
---
## Description

A biomedical ontology in the domain of adverse events

## Contacts

- Yongqunh He (yongqunh@med.umich.edu) [ORCID: 0000-0001-9189-9661](https://orcid.org/0000-0001-9189-9661)

## Products

### oae.owl

Ontology of Adverse Events in OWL format

**URL**: [http://purl.obolibrary.org/obo/oae.owl](http://purl.obolibrary.org/obo/oae.owl)

**Format**: owl

**Domains**: biomedical

---

*This resource was automatically synchronized from the OBO Foundry registry.*