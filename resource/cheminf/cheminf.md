---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: egon.willighagen@gmail.com
  - contact_type: github
    value: egonw
  label: Egon Willighagen
  orcid: 0000-0001-7542-0286
creation_date: '2025-09-29T00:00:00Z'
description: Includes terms for the descriptors commonly used in cheminformatics software
  applications and the algorithms which generate them.
domains:
- chemistry and biochemistry
- cheminformatics
homepage_url: https://github.com/semanticchemistry/semanticchemistry
id: cheminf
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/cc-zero.png
name: Chemical Information Ontology
products:
- category: OntologyProduct
  description: Chemical Information Ontology in OWL format
  format: owl
  id: cheminf.owl
  name: cheminf.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cheminf
  product_file_size: 22830
  product_url: http://purl.obolibrary.org/obo/cheminf.owl
- category: GraphProduct
  description: Public SPARQL endpoint (OpenLink Virtuoso) providing query access to
    the complete FORUM knowledge graph. The former credentialed FTP tarball dump (2021)
    is no longer published; the SPARQL endpoint is the current canonical access point
    for the full RDF graph.
  format: http
  id: forum.graph.dump
  name: FORUM Knowledge Graph SPARQL Endpoint
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cheminf
  - relation_type: prov:hadPrimarySource
    source: chemont
  - relation_type: prov:hadPrimarySource
    source: cito
  - relation_type: prov:hadPrimarySource
    source: dc
  - relation_type: prov:hadPrimarySource
    source: fabio
  - relation_type: prov:hadPrimarySource
    source: forum
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: skos
  product_url: https://forum.semantic-metabolomics.fr/sparql
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Chemical Information Ontology (CHEMINF), produced
    by KG-Bioportal from the BioPortal submission. The archive contains CHEMINF_nodes.tsv
    and CHEMINF_edges.tsv.
  edge_count: 639
  format: kgx
  id: cheminf.kg-bioportal
  latest_version: 2.1.0
  name: CHEMINF KGX graph (KG-Bioportal)
  node_count: 625
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cheminf
  product_file_size: 22283
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/CHEMINF.tar.gz
- category: OntologyProduct
  description: Process Chemistry Ontology in OWL format
  format: owl
  id: proco.owl
  name: proco.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: proco
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cheminf
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: sbo
  product_file_size: 143615
  product_url: http://purl.obolibrary.org/obo/proco.owl
publications:
- authors:
  - Hastings J
  - Chepelev L
  - Willighagen E
  - Adams N
  - Steinbeck C
  - Dumontier M
  doi: 10.1371/journal.pone.0025513
  id: https://www.ncbi.nlm.nih.gov/pubmed/21991315
  journal: PLoS One
  title: 'The chemical information ontology: provenance and disambiguation for chemical
    data on the biological semantic web'
  year: '2011'
repository: https://github.com/semanticchemistry/semanticchemistry
semantic_farm_prefixes:
- cheminf
---
## Description

Includes terms for the descriptors commonly used in cheminformatics software applications and the algorithms which generate them.

## Contacts

- Egon Willighagen (egon.willighagen@gmail.com) [ORCID: 0000-0001-7542-0286](https://orcid.org/0000-0001-7542-0286)

## Products

### cheminf.owl

Chemical Information Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/cheminf.owl](http://purl.obolibrary.org/obo/cheminf.owl)

**Format**: owl

## Publications

- [The chemical information ontology: provenance and disambiguation for chemical data on the biological semantic web](https://www.ncbi.nlm.nih.gov/pubmed/21991315)

**Domains**: chemistry and biochemistry

---

*This resource was automatically synchronized from the OBO Foundry registry.*