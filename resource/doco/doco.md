---
activity_status: active
category: Ontology
contacts:
  - category: Organization
    contact_details:
      - contact_type: url
        value: "http://www.sparontologies.net/"
    id: "spar"
    label: SPAR (Semantic Publishing and Referencing) Ontologies
creation_date: '2025-12-17T00:00:00Z'
description: DOCO (Document Components Ontology) is an OWL ontology for describing the structural and rhetorical components of documents. It is part of the SPAR (Semantic Publishing and Referencing) Ontologies suite and provides a vocabulary for semantic annotation of document structure.
domains:
  - literature
  - scholarly communication
homepage_url: https://github.com/SPAROntologies/doco
id: "doco"
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: "http://creativecommons.org/licenses/by/4.0/"
  label: CC BY 4.0
name: Document Components Ontology (DOCO)
publications:
  - authors:
      - Alexandru Constantin
      - Silvio Peroni
      - Steve Pettifer
      - David Shotton
      - Fabio Vitali
    doi: "10.3233/SW-150177"
    id: "https://doi.org/10.3233/SW-150177"
    journal: Semantic Web
    preferred: true
    title: The Document Components Ontology (DoCO)
    year: "2016"
products:
  - category: OntologyProduct
    description: DOCO ontology in OWL/RDF format
    format: owl
    id: "doco.owl"
    is_public: true
    name: DOCO Ontology (OWL)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: doco
    product_file_size: 67374
    product_url: https://svn.code.sf.net/p/sempublishing/code/DoCO/2015-07-03_doco-1_3.owl
  - category: OntologyProduct
    description: OpenBioDiv-O, the OpenBiodiv Ontology
    format: ttl
    id: "openbiodiv.ontology.ttl"
    is_public: true
    name: OpenBioDiv-O
    original_source:
      - relation_type: prov:hadPrimarySource
        source: skos
      - relation_type: prov:hadPrimarySource
        source: proton
      - relation_type: prov:hadPrimarySource
        source: fabio
      - relation_type: prov:hadPrimarySource
        source: doco
      - relation_type: prov:hadPrimarySource
        source: openbiodiv
    product_file_size: 8176
    product_url: https://raw.githubusercontent.com/pensoft/OpenBiodiv/refs/heads/master/ontology/openbiodiv-ontology-latest.ttl
repository: https://github.com/SPAROntologies/doco
semantic_farm_prefixes:
- doco
---

# Document Components Ontology (DOCO)

DOCO is an OWL ontology for describing the structural and rhetorical components of documents, enabling machine-readable representation of document structure including pages, sections, paragraphs, and other textual elements.

## Overview

The Document Components Ontology (DOCO) is part of the SPAR (Semantic Publishing and Referencing) Ontologies suite and provides a vocabulary for semantic annotation of document structure and rhetorical components. It was described in the paper "The Document Components Ontology (DOCO): Ontology and Use Cases" (Peroni et al., 2015) and has become important in academic publishing, digital humanities, and knowledge graph applications where structured document metadata is essential.

## Key Features

- Describes document structure (parts, sections, paragraphs, pages)
- Defines rhetorical and discourse elements (abstract, introduction, conclusions)
- Enables semantic annotation of document components
- OWL-based ontology for integration with other semantic web technologies
- Part of the larger SPAR ontologies ecosystem for scholarly communication

## Use Cases

- Academic publishing and scholarly communication
- Document structure preservation in knowledge graphs
- Semantic annotation of academic literature
- Text mining and natural language processing workflows
- Digital humanities and document digitization projects
