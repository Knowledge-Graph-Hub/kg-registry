---
activity_status: active
category: Aggregator
collection:
  - translator
creation_date: '2025-10-30T00:00:00Z'
description: The Translator Annotator Service, developed by the BioThings team at Scripps Research for the NCATS Biomedical Data Translator, returns display-ready annotations for biomedical entities given their CURIEs. It covers genes, chemicals, diseases, phenotypes, and publications, drawing on MyGene.info, MyChem.info, MyDisease.info, the Human Phenotype Ontology, NCIt, PubMed, and Translator-specific extras such as ATC classes and Multiomics KP drug approval and clinical trial data. It can also annotate every node of a TRAPI response.
domains:
  - biomedical
id: "annotator"
infores_id: "annotator"
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.apache.org/licenses/LICENSE-2.0
  label: Apache-2.0 (software); annotations carry the licenses of their upstream sources
name: Annotator Service
homepage_url: https://github.com/NCATSTranslator/Translator-All/wiki/Annotator-Service
repository: https://github.com/biothings/biothings_annotator
contacts:
  - category: Organization
    label: NCATS Translator
    contact_details:
      - contact_type: url
        value: "https://ncats.nih.gov/research/research-activities/translator"
  - category: Organization
    label: BioThings Team, Scripps Research
    contact_details:
      - contact_type: email
        value: help@biothings.io
      - contact_type: url
        value: https://biothings.io
products:
  - category: GraphicalInterface
    description: Interactive Swagger UI for exploring and testing the Annotator Service REST API.
    format: http
    id: annotator.portal
    name: Translator Annotator API Documentation
    original_source:
      - source: annotator
        relation_type: prov:hadPrimarySource
    product_url: https://annotator.transltr.io/
  - category: ProgrammingInterface
    connection_url: https://annotator.transltr.io
    description: Public, unauthenticated HTTP REST API for CURIE-based annotation of biomedical entities (GET /curie/{curie}, batch POST /curie), annotation of all nodes in a TRAPI message (POST /trapi), and PubMed publication metadata (/publications), returning JSON. The product URL is the OpenAPI specification.
    format: http
    id: annotator.api
    is_public: true
    name: Translator Annotator API
    original_source:
      - source: annotator
        relation_type: prov:hadPrimarySource
      - source: mygene
        relation_type: prov:wasDerivedFrom
      - source: mychem
        relation_type: prov:wasDerivedFrom
      - source: mydisease
        relation_type: prov:wasDerivedFrom
      - source: hp
        relation_type: prov:wasDerivedFrom
      - source: ncit
        relation_type: prov:wasDerivedFrom
      - source: pubmed
        relation_type: prov:wasDerivedFrom
      - source: atc
        relation_type: prov:wasDerivedFrom
      - source: multiomics-kp
        relation_type: prov:wasDerivedFrom
    secondary_source:
      - source: biothings
        relation_type: prov:wasInfluencedBy
    product_url: https://annotator.transltr.io/webapp/openapi.json
  - category: ProcessProduct
    description: Source code for the Translator Annotator Service, built on the BioThings framework (Apache-2.0).
    format: python
    id: annotator.code
    name: Translator Annotator Service Source Code
    original_source:
      - source: annotator
        relation_type: prov:hadPrimarySource
    secondary_source:
      - source: biothings
        relation_type: prov:wasInfluencedBy
    product_url: https://github.com/biothings/biothings_annotator
---

# Annotator Service

## Overview

The Annotator Service is a utility of the NCATS Biomedical Data Translator,
developed by the BioThings team at Scripps Research (Translator Service Provider
team). Given one or more CURIEs, it returns display-ready metadata for the
entities they name, such as names, synonyms, descriptions, cross-references, and
classifications, so that Translator user interfaces and agents can present query
results. It can also take a TRAPI message and annotate every node in it.

## Supported Entities

Lookup is by CURIE only; there is no name or text search. Accepted prefixes by
entity type:

- **Genes and proteins**: NCBIGene, ENSEMBL, UniProtKB
- **Chemicals and drugs**: INCHIKEY, CHEMBL.COMPOUND, PUBCHEM.COMPOUND, CHEBI, UNII, DRUGBANK
- **Diseases**: MONDO, DOID
- **Phenotypes**: HP
- **Publications**: PMID, PMC, DOI

## API

The API is public and needs no credentials. Endpoints:

- `GET /curie/{curie}` and batch `POST /curie`
- `POST /trapi`, which annotates all nodes in a TRAPI message
- `GET /publications/{id}` and batch `GET`/`POST /publications`
- `/status` and `/version`

Responses are JSON. The `fields`, `raw`, and `include_extra` parameters control
how much detail is returned.

## Data Sources

In production the service queries its own copies of the BioThings indexes rather
than calling Knowledge Providers live. When checked on 2026-11-30, `/status`
listed MyGene.info (build 20261122), MyChem.info (20261119), MyDisease.info
(20261102), the Human Phenotype Ontology, NCIt, PubMed, and an `annotator_extra`
index with ATC classes and Multiomics KP clinical trial and drug approval data.
Through MyGene, MyChem, and MyDisease, annotations reach back to sources such as
NCBI Gene, Ensembl, UniProt, HGNC, ChEBI, ChEMBL, PubChem, DrugBank, UNII, MONDO,
and the Disease Ontology. A fallback backend calls the BioThings APIs at
https://biothings.transltr.io.

## Information Resource ID

This resource has the Information Resource identifier: `infores:annotator`

## Documentation

- **API (Swagger UI)**: https://annotator.transltr.io/
- **Source code**: https://github.com/biothings/biothings_annotator
- **Translator Wiki**: https://github.com/NCATSTranslator/Translator-All/wiki/Annotator-Service (this page was out of date when checked on 2026-11-30)
- **Translator Website**: https://ncats.nih.gov/research/research-activities/translator
