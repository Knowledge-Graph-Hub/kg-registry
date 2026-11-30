---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://sparc.science/
  label: SPARC Data and Resource Center
creation_date: '2026-07-01T00:00:00Z'
description: Stimulating Peripheral Activity to Relieve Conditions (SPARC) is an NIH
  Common Fund program that accelerates development of therapeutic devices modulating
  electrical activity in nerves to improve organ function (bioelectronic medicine).
  The SPARC Portal (sparc.science) is a public resource that shares curated data sets,
  anatomical and functional maps, and predictive computational models describing the
  autonomic and peripheral nervous system and its connections to internal organs.
  Resources can be shared, cited, visualized, computed on, and used for virtual experimentation
  to advance bioelectronic medicine.
domains:
- biomedical
- anatomy and development
- neuroscience
homepage_url: https://sparc.science/
id: sparc
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  display_note: Licenses are set per dataset. Most published SPARC datasets use CC BY
    4.0; a few use other open licenses (e.g. CDLA-Permissive, MIT, GPL-3.0, ODC-By).
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: Stimulating Peripheral Activity to Relieve Conditions (SPARC)
products:
- category: GraphicalInterface
  description: SPARC Portal for browsing, visualizing, and downloading SPARC data
    sets, anatomical maps, and computational models of the peripheral nervous system
  format: http
  id: sparc.portal
  name: SPARC Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sparc
  product_url: https://sparc.science/
- category: Product
  description: Curated SPARC data sets describing the structure and function of the
    autonomic and peripheral nervous system and its connections to internal organs
  format: mixed
  id: sparc.data
  name: SPARC Data Sets
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sparc
  product_url: https://sparc.science/data
- category: GraphicalInterface
  description: Interactive anatomical and functional connectivity maps of autonomic innervation, including flatmaps and 3D organ scaffolds. The flatmaps display connectivity from the SPARC Knowledge base of the Autonomic Nervous System (SCKAN).
  format: http
  id: sparc.maps
  name: SPARC Maps
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sparc
  - relation_type: prov:hadPrimarySource
    source: sckan
  product_url: https://sparc.science/apps/maps
- category: ProgrammingInterface
  description: REST API returning JSON metadata for published SPARC datasets, which are hosted on the Pennsieve data platform.
  format: http
  id: sparc.discover_api
  name: SPARC Datasets via Pennsieve Discover API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sparc
  product_url: https://api.pennsieve.io/discover/search/datasets?organization=SPARC
- category: GraphicalInterface
  description: Online simulation platform of the SPARC Data and Resource Center for building, sharing, and running computational models, including models of peripheral nerve stimulation.
  format: http
  id: sparc.osparc
  name: o²S²PARC
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sparc
  product_url: https://osparc.io/
- category: DocumentationProduct
  description: Documentation for the SPARC Portal, including guides to finding, using, and submitting data, maps, and models.
  format: http
  id: sparc.docs
  name: SPARC Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sparc
  product_url: https://docs.sparc.science/
- category: GraphProduct
  description: Statistically inferred genomic evidence graph connecting genes, gene
    sets, inferred disease mechanisms, and human phenotypes. Gene sets are derived
    from eleven NIH Common Fund programs (GlyGen, GTEx, IDG, IMPC/KOMP2, LINCS, MoTrPAC,
    Bridge2AI, HuBMAP, Metabolomics Workbench, SenNet, and SPARC) and phenotype-gene
    set relationships are computed with PIGEAN (Priors Inferred from GEne ANnotations).
  format: http
  id: digcfdekg.graph
  name: CFDE REVEAL Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: digcfdekg
  - relation_type: prov:hadPrimarySource
    source: glygen
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: tcrd
  - relation_type: prov:hadPrimarySource
    source: impc
  - relation_type: prov:hadPrimarySource
    source: lincs
  - relation_type: prov:hadPrimarySource
    source: motrpac
  - relation_type: prov:hadPrimarySource
    source: bridge2ai
  - relation_type: prov:hadPrimarySource
    source: mw
  - relation_type: prov:hadPrimarySource
    source: sennet
  - relation_type: prov:hadPrimarySource
    source: sparc
  product_url: https://cfdeknowledge.org/r/cfde_reveal
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: hubmap
  - relation_type: prov:wasInfluencedBy
    source: archs4
  - relation_type: prov:wasInfluencedBy
    source: msigdb
- category: GraphProduct
  compression: zip
  description: Data Distillery SPARC subgraph (build of 2024-09-20) as CSV node and
    edge files. The SPARC Knowledge base of the Autonomic Nervous System (SCKAN).
  format: csv
  id: cfde-ddkg.sparc
  name: DDKG SPARC Subgraph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cfde-ddkg
  - relation_type: prov:hadPrimarySource
    source: sparc
  - relation_type: prov:hadPrimarySource
    source: sckan
  product_file_size: 198292
  product_url: https://s3.amazonaws.com/maayan-kg/dd-kg/09202024/SPARC.zip
- category: Product
  description: Latest SCKAN data release on Zenodo (concept DOI, resolving to the
    newest version), containing the raw data inputs with the Blazegraph journal file,
    the SciGraph database, and a Docker data image bundling both with server configuration
    files.
  format: http
  id: sckan.data_release
  name: SCKAN Data Release
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sckan
  - relation_type: prov:hadPrimarySource
    source: sparc
  - relation_type: prov:hadPrimarySource
    source: npo
  - relation_type: prov:hadPrimarySource
    source: nif-ontology
  product_url: https://doi.org/10.5281/zenodo.5337441
publications:
- authors:
  - Mahyar Osanlouy
  - Anita Bandrowski
  - Bernard de Bono
  - David Brooks
  - Antonino M. Cassarà
  - Richard Christie
  - Nazanin Ebrahimi
  - Tom Gillespie
  - Jeffrey S. Grethe
  - Leonardo A. Guercio
  - Maci Heal
  - Mabelle Lin
  - Niels Kuster
  - Maryann E. Martone
  - Esra Neufeld
  - David P. Nickerson
  - Elias G. Soltani
  - Susan Tappan
  - Joost B. Wagenaar
  - Katie Zhuang
  - Peter J. Hunter
  doi: 10.3389/fphys.2021.693735
  id: doi:10.3389/fphys.2021.693735
  journal: Frontiers in Physiology
  preferred: true
  title: 'The SPARC DRC: Building a Resource for the Autonomic Nervous System Community'
  year: '2021'
repository: https://github.com/nih-sparc
rrid: SCR_017041
synonyms:
- SPARC
- Stimulating Peripheral Activity to Relieve Conditions
taxon:
- NCBITaxon:9606
---
# Stimulating Peripheral Activity to Relieve Conditions (SPARC)

## Overview

Stimulating Peripheral Activity to Relieve Conditions (SPARC) is an NIH Common Fund
program that accelerates development of therapeutic devices that modulate electrical
activity in nerves to improve organ function. This therapeutic strategy, known as
bioelectronic medicine, offers potential new treatment options for diverse diseases
and conditions such as hypertension, heart failure, chronic pain, and
gastrointestinal disorders.

## The SPARC Portal

The SPARC Portal (sparc.science) is a public resource created to share information
and tools on the anatomy and function of the autonomic and peripheral nervous
system. It provides access to digital resources including data sets, anatomical and
functional maps, and predictive simulations that can be shared, cited, visualized,
computed on, and used for virtual experimentation.

## Key Features

- **Curated Data Sets**: Structure and function data on the peripheral nervous
  system and its connections to internal organs
- **Anatomical Maps**: Connectivity maps among nerves and organ systems
- **Computational Models**: Predictive simulations for bioelectronic medicine
- **Open Access**: Data shared under a CC BY 4.0 license

## Products

### SPARC Portal
Web portal for browsing, visualizing, and downloading SPARC data sets, maps, and
models.

### SPARC Data Sets
Curated data sets describing the structure and function of the autonomic and
peripheral nervous system. Datasets are hosted on the Pennsieve data platform, and
their metadata can be queried through the Pennsieve Discover API. When checked on
2026-11-30 there were 423 published SPARC datasets, the newest published on
2026-11-06. Licenses are set per dataset; most use CC BY 4.0.

### SPARC Maps
Interactive flatmaps and 3D organ scaffolds showing autonomic connectivity, drawn
from SCKAN.

### o²S²PARC
An online platform for building and running computational models, including
simulations of peripheral nerve stimulation.