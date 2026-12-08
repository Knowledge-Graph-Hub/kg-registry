---
activity_status: active
category: Ontology
contacts:
  - category: Individual
    contact_details:
      - contact_type: email
        value: silvio.peroni@unibo.it
      - contact_type: github
        value: essepuntato
    label: Silvio Peroni
  - category: Organization
    contact_details:
      - contact_type: github
        value: SPAROntologies
      - contact_type: url
        value: https://sparontologies.github.io/fabio/current/fabio.html
    label: SPAR Ontologies
creation_date: '2025-12-11T00:00:00Z'
description: FABIO (Functional Requirements for Bibliographic Records Object) is a comprehensive ontology for describing bibliographic resources and their properties. It extends the FRBR (Functional Requirements for Bibliographic Records) model into a machine-readable ontology format, enabling semantic representation of bibliographic entities, relationships, and metadata. FABIO supports the organization and discovery of scholarly works and publication resources across knowledge systems.
domains:
  - literature
  - general
  - scholarly communication
homepage_url: https://sparontologies.github.io/fabio/current/fabio.html
id: fabio
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: FABIO
products:
  - category: OntologyProduct
    description: FABIO ontology in Turtle RDF format
    format: ttl
    id: fabio.ttl
    name: FABIO Turtle File
    original_source:
      - relation_type: prov:hadPrimarySource
        source: fabio
    product_file_size: 140152
    product_url: http://purl.org/spar/fabio.ttl
  - category: DocumentationProduct
    description: FABIO ontology documentation, specification, and usage guidelines
    format: http
    id: fabio.documentation
    name: FABIO Documentation
    original_source:
      - relation_type: prov:hadPrimarySource
        source: fabio
    product_url: https://sparontologies.github.io/fabio/current/fabio.html
  - category: GraphProduct
    description: Public SPARQL endpoint (OpenLink Virtuoso) providing query access to the complete FORUM knowledge graph. The former credentialed FTP tarball dump (2021) is no longer published; the SPARQL endpoint is the current canonical access point for the full RDF graph.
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
  - category: OntologyProduct
    description: OpenBioDiv-O, the OpenBiodiv Ontology
    format: ttl
    id: openbiodiv.ontology.ttl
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
publications:
  - authors:
      - Peroni S
      - Shotton D
    doi: 10.1016/j.websem.2012.08.001
    id: https://doi.org/10.1016/j.websem.2012.08.001
    journal: Journal of Web Semantics
    preferred: true
    title: 'FaBiO and CiTO: ontologies for describing bibliographic resources and citations'
    year: '2012'
repository: https://github.com/SPAROntologies/fabio
semantic_farm_prefixes:
  - fabio
---

FABIO
