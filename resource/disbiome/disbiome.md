---
activity_status: active
category: DataSource
contacts:
  - category: Individual
    contact_details:
      - contact_type: email
        value: Bart.DeSpiegeleer@UGent.be
    label: Bart De Spiegeleer
  - category: Individual
    contact_details:
      - contact_type: email
        value: Yorick.Janssens@ugent.be
    label: Yorick Janssens
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://disbiome.ugent.be/
    label: Disbiome Team, Ghent University
creation_date: '2025-11-25T00:00:00Z'
description: Database of microbiome-disease associations, cataloging relationships between microbial taxa and human diseases based on experimental and clinical evidence.
domains:
  - microbiology
  - biomedical
  - clinical
  - microbiome
homepage_url: https://disbiome.ugent.be/
id: disbiome
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: Disbiome
products:
  - category: GraphicalInterface
    description: Web interface for searching and browsing Disbiome microbiome-disease associations, organisms, diseases, publications, samples, and statistics
    format: http
    id: disbiome.portal
    name: Disbiome Web Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: disbiome
    product_url: https://disbiome.ugent.be/
  - category: ProgrammingInterface
    connection_url: https://disbiome.ugent.be:8080/
    description: Public JSON backend used by the Disbiome web application for experiments, diseases, organisms, publications, methods, and samples
    format: json
    id: disbiome.api
    name: Disbiome Backend API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: disbiome
    product_url: https://disbiome.ugent.be/help
  - category: Product
    description: Export route in the Disbiome web application for downloading queried association data
    format: csv
    id: disbiome.export
    name: Disbiome Data Export
    original_source:
      - relation_type: prov:hadPrimarySource
        source: disbiome
    product_url: https://disbiome.ugent.be/export
  - category: GraphProduct
    compression: targz
    description: Raw source files for all KG-Microbe framework transforms (all 4 KGs)
    format: kgx
    id: kg-microbe.graph.raw
    license:
      id: https://creativecommons.org/publicdomain/zero/1.0/
      label: CC0 1.0
    name: KG-Microbe KGX Graph - Raw
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bacdive
      - relation_type: prov:hadPrimarySource
        source: bactotraits
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: disbiome
      - relation_type: prov:hadPrimarySource
        source: ec
      - relation_type: prov:hadPrimarySource
        source: envo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-microbe
      - relation_type: prov:hadPrimarySource
        source: mediadive
      - relation_type: prov:hadPrimarySource
        source: metpo
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: rhea
      - relation_type: prov:hadPrimarySource
        source: uniprot
    product_url: https://github.com/Knowledge-Graph-Hub/kg-microbe/releases/latest
  - category: GraphProduct
    compression: targz
    description: The core KG KG-Microbe-Core with ontologies, organismal traits, and growth preferences.
    format: kgx
    id: kg-microbe.graph.core
    name: KG-Microbe KGX Graph - Core
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bacdive
      - relation_type: prov:hadPrimarySource
        source: bactotraits
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: disbiome
      - relation_type: prov:hadPrimarySource
        source: ec
      - relation_type: prov:hadPrimarySource
        source: envo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-microbe
      - relation_type: prov:hadPrimarySource
        source: mediadive
      - relation_type: prov:hadPrimarySource
        source: metpo
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: rhea
      - relation_type: prov:hadPrimarySource
        source: uniprot
    product_url: https://github.com/Knowledge-Graph-Hub/kg-microbe/releases/latest
  - category: GraphProduct
    compression: targz
    description: Core plus human biomedical data (ontologies, CTD, Wallen et al)
    format: kgx
    id: kg-microbe.graph.biomedical
    name: KG-Microbe KGX Graph - Biomedical
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bacdive
      - relation_type: prov:hadPrimarySource
        source: bactotraits
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: disbiome
      - relation_type: prov:hadPrimarySource
        source: ec
      - relation_type: prov:hadPrimarySource
        source: envo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-microbe
      - relation_type: prov:hadPrimarySource
        source: mediadive
      - relation_type: prov:hadPrimarySource
        source: metpo
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: rhea
      - relation_type: prov:hadPrimarySource
        source: uniprot
    product_url: https://github.com/Knowledge-Graph-Hub/kg-microbe/releases/latest
  - category: GraphProduct
    compression: targz
    description: Core plus Uniprot genome annotations
    format: kgx
    id: kg-microbe.graph.function
    name: KG-Microbe KGX Graph - Function
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bacdive
      - relation_type: prov:hadPrimarySource
        source: bactotraits
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: disbiome
      - relation_type: prov:hadPrimarySource
        source: ec
      - relation_type: prov:hadPrimarySource
        source: envo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-microbe
      - relation_type: prov:hadPrimarySource
        source: mediadive
      - relation_type: prov:hadPrimarySource
        source: metpo
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: rhea
      - relation_type: prov:hadPrimarySource
        source: uniprot
    product_url: https://github.com/Knowledge-Graph-Hub/kg-microbe/releases/latest
  - category: GraphProduct
    compression: targz
    description: Biomedical plus Uniprot genome annotations
    format: kgx
    id: kg-microbe.graph.biomedical-function
    name: KG-Microbe KGX Graph - Biomedical-Function
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bacdive
      - relation_type: prov:hadPrimarySource
        source: bactotraits
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: disbiome
      - relation_type: prov:hadPrimarySource
        source: ec
      - relation_type: prov:hadPrimarySource
        source: envo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-microbe
      - relation_type: prov:hadPrimarySource
        source: mediadive
      - relation_type: prov:hadPrimarySource
        source: metpo
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: rhea
      - relation_type: prov:hadPrimarySource
        source: uniprot
    product_file_size: 4640682152
    product_url: https://portal.nersc.gov/project/m4689/KGMicrobe-biomedical-function-20250222.tar.gz
  - category: ProgrammingInterface
    description: REST API and MCP server over the production MicroMap Neo4j graph, with endpoints for taxa, diseases, metabolites, drugs, genes, proteins, pathways, biomarker signatures, papers, cross-feeding networks, provenance and graph traversal. Access requires a Graphomics API key. The API application code is in the open-source repository.
    format: http
    id: micromap.api
    is_neo4j: true
    is_public: false
    name: MicroMap API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: micromap
      - relation_type: prov:wasDerivedFrom
        source: ncbitaxon
      - relation_type: prov:wasDerivedFrom
        source: disbiome
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: chembl
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: pubchem
      - relation_type: prov:wasDerivedFrom
        source: pubmed
      - relation_type: prov:wasDerivedFrom
        source: semmeddb
      - relation_type: prov:wasDerivedFrom
        source: gutmdisorder
      - relation_type: prov:wasDerivedFrom
        source: bugsigdb
      - relation_type: prov:wasDerivedFrom
        source: gmrepo
      - relation_type: prov:wasDerivedFrom
        source: mbodymap
    product_url: https://www.graphomics.com/docs
publications:
  - authors:
      - Yorick Janssens
      - Joachim Nielandt
      - Antoon Bronselaer
      - Nathan Debunne
      - Frederick Verbeke
      - Evelien Wynendaele
      - Filip Van Immerseel
      - Yves-Paul Vandewynckel
      - Guy De Tre
      - Bart De Spiegeleer
    doi: 10.1186/s12866-018-1197-5
    id: doi:10.1186/s12866-018-1197-5
    journal: BMC Microbiology
    preferred: true
    title: 'Disbiome database: linking the microbiome to disease'
    year: '2018'
synonyms:
  - Disbiome
  - Disbiome Database
taxon:
  - NCBITaxon:9606
  - NCBITaxon:2
---

# Disbiome

## Overview

Disbiome is a comprehensive database that catalogs associations between human microbiome composition and diseases. It integrates experimental and clinical evidence linking specific microbial taxa to various disease states, providing a resource for understanding the role of microbiota in human health and disease.

## Key Features

- **Disease-Microbe Associations**: Curated relationships between microbial taxa and human diseases
- **Evidence-Based Annotations**: Links to supporting literature and experimental data
- **Taxonomic Coverage**: Associations at multiple taxonomic levels (phylum to species)
- **Disease Categories**: Coverage of diverse disease types including metabolic, inflammatory, infectious, and neurological disorders
- **Effect Direction**: Annotation of increased or decreased abundance in disease states
- **Body Site Information**: Specification of relevant body sites or microbiome niches

## Applications

- **Disease Research**: Understanding microbial contributions to disease etiology
- **Biomarker Discovery**: Identifying microbial signatures for disease diagnosis or prognosis
- **Therapeutic Development**: Targeting microbiome modulation for treatment strategies
- **Microbiome Studies**: Hypothesis generation for microbiome-disease research
- **Systems Medicine**: Integrating microbiome data with other biomedical knowledge

## Data Content

Disbiome includes associations for:
- Gastrointestinal diseases (IBD, IBS, colorectal cancer)
- Metabolic disorders (obesity, diabetes, NAFLD)
- Neurological conditions (autism, depression, Alzheimer's)
- Infectious diseases
- Autoimmune conditions
- Respiratory diseases
- Dermatological conditions

## Integration

Disbiome data is integrated into:
- KG-Microbe knowledge graph (linking microbiome with human health)
- Disease ontologies (Mondo, Human Phenotype Ontology)
- Microbial taxonomy databases (NCBITaxon)
- Comparative Toxicogenomics Database (CTD)

## Access

Disbiome is accessible through:
- Web interface: https://disbiome.ugent.be/
- Downloadable datasets
- Integration in knowledge graph frameworks

For more information about Disbiome integration in knowledge graphs, see the [KG-Microbe project](https://github.com/Knowledge-Graph-Hub/kg-microbe).
