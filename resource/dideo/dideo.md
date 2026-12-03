---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: mbrochhausen@gmail.com
  - contact_type: github
    value: mbrochhausen
  label: Mathias Brochhausen
  orcid: 0000-0003-1834-3856
creation_date: '2025-09-29T00:00:00Z'
description: The Potential Drug-drug Interaction and Potential Drug-drug Interaction
  Evidence Ontology
domains:
- chemistry and biochemistry
- pharmacology
- drug interactions
homepage_url: https://github.com/DIDEO/DIDEO
id: dideo
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Drug-drug Interaction and Drug-drug Interaction Evidence Ontology
products:
- category: OntologyProduct
  description: Drug-drug Interaction and Drug-drug Interaction Evidence Ontology in
    OWL format
  format: owl
  id: dideo.owl
  name: dideo.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dideo
  product_file_size: 88427
  product_url: http://purl.obolibrary.org/obo/dideo.owl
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
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Drug Interaction and Evidence Ontology (DIDEO),
    produced by KG-Bioportal from the BioPortal submission. The archive contains DIDEO_nodes.tsv
    and DIDEO_edges.tsv.
  edge_count: 822
  format: kgx
  id: dideo.kg-bioportal
  latest_version: release version 2017-11-17
  name: DIDEO KGX graph (KG-Bioportal)
  node_count: 675
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dideo
  product_file_size: 34196
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/DIDEO.tar.gz
publications:
- authors:
  - John Judkins
  - Jessica Tay-Sontheimer
  - Richard D. Boyce
  - Mathias Brochhausen
  doi: 10.1186/s13326-018-0183-z
  id: https://pubmed.ncbi.nlm.nih.gov/29743102
  journal: J Biomed Semantics
  preferred: true
  title: Extending the DIDEO ontology to include entities from the natural product
    drug interaction domain of discourse
  year: '2018'
repository: https://github.com/DIDEO/DIDEO
semantic_farm_prefixes:
- dideo
---
## Description

The Potential Drug-drug Interaction and Potential Drug-drug Interaction Evidence Ontology

## Contacts

- Mathias Brochhausen (mbrochhausen@gmail.com) [ORCID: 0000-0003-1834-3856](https://orcid.org/0000-0003-1834-3856)

## Products

### dideo.owl

Drug-drug Interaction and Drug-drug Interaction Evidence Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/dideo.owl](http://purl.obolibrary.org/obo/dideo.owl)

**Format**: owl

**Domains**: chemistry and biochemistry

---

*This resource was automatically synchronized from the OBO Foundry registry.*