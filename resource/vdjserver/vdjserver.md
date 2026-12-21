---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://vdjserver.org/
  - contact_type: email
    value: vdjserver@utsouthwestern.edu
  label: VDJServer, UT Southwestern Medical Center
creation_date: '2026-07-02T00:00:00Z'
description: VDJServer is a NIAID-supported, cloud-based analysis portal and public
  data repository for adaptive immune receptor repertoire (AIRR) sequencing data.
  It provides tools for processing B-cell and T-cell receptor repertoire sequences
  and hosts an AIRR Data Commons-compliant repository for sharing immune repertoire
  datasets. It is a member repository of the AIRR Data Commons, queryable through
  the ADC API, and its public studies are often reprocessed from NCBI SRA reads with
  IMGT germline references. VDJServer is one of the NIAID-sponsored repositories whose
  dataset metadata is harvested and indexed by the NIAID Data Ecosystem Discovery
  Portal.
domains:
- biomedical
- immunology
- genomics
homepage_url: https://vdjserver.org/
id: vdjserver
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
name: VDJServer
products:
- category: GraphicalInterface
  description: Cloud-based analysis portal and AIRR-compliant repository for searching,
    browsing, and downloading immune repertoire sequencing datasets.
  format: http
  id: vdjserver.portal
  name: VDJServer Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: vdjserver
  product_url: https://vdjserver.org/
- category: ProgrammingInterface
  description: AIRR Data Commons (ADC) API v1 for querying repertoire and rearrangement
    records in the VDJServer Community Data Portal. The product URL returns the service
    description; queries are POSTed to the repertoire and rearrangement endpoints.
  format: http
  id: vdjserver.adc-api
  is_public: true
  name: VDJServer ADC API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: vdjserver
  product_url: https://vdjserver.org/airr/v1/info
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: sra
  - relation_type: prov:used
    source: imgt
- category: ProgrammingInterface
  description: Asynchronous AIRR Data Commons API for large query result downloads
    from the VDJServer Community Data Portal.
  format: http
  id: vdjserver.adc-async-api
  is_public: true
  name: VDJServer ADC Async API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: vdjserver
  product_url: https://vdjserver.org/airr/async/v1/info
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: sra
  - relation_type: prov:used
    source: imgt
- category: GraphicalInterface
  description: Web interface for browsing and downloading published AIRR-seq studies
    curated into the VDJServer repository.
  format: http
  id: vdjserver.community
  name: VDJServer Community Data Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: vdjserver
  product_url: https://vdjserver.org/community
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: sra
  - relation_type: prov:used
    source: imgt
- category: DocumentationProduct
  description: User and developer documentation for VDJServer, its analysis tools,
    and the Community Data Portal.
  format: http
  id: vdjserver.docs
  name: VDJServer Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: vdjserver
  product_url: https://vdjserver.readthedocs.io/en/latest/
- category: GraphProduct
  description: RDF knowledge graph of the NIAID Data Ecosystem, harmonizing dataset
    and computational-tool metadata harvested from NIAID-funded and globally-relevant
    infectious and immune-mediated disease repositories. Distributed by the Proto-OKN
    FRINK platform as an HDT file; the product URL always resolves to the latest release.
  format: hdt
  id: nde.graph
  name: NIAID Data Ecosystem KG (graph)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nde
  - relation_type: prov:hadPrimarySource
    source: immport
  - relation_type: prov:hadPrimarySource
    source: vdjserver
  product_file_size: 267862665
  product_url: https://apps.okn.us/kgf/nde/latest/export/data.hdt
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: gene-expression-omnibus
  - relation_type: prov:wasInfluencedBy
    source: sra
  - relation_type: prov:wasInfluencedBy
    source: omicsdi
  - relation_type: prov:wasInfluencedBy
    source: hubmap
  - relation_type: prov:wasInfluencedBy
    source: massive
  - relation_type: prov:wasInfluencedBy
    source: pdb
  - relation_type: prov:wasInfluencedBy
    source: lincs
publications:
- authors:
  - Scott Christley
  - Walter Scarborough
  - Eddie Salinas
  - William H. Rounds
  - Inimary T. Toby
  - John M. Fonner
  - Mikhail K. Levin
  - Min Kim
  - Stephen A. Mock
  - Christopher Jordan
  - Jared Ostmeyer
  - Adam Buntzman
  - Florian Rubelt
  - Marco L. Davila
  - Nancy L. Monson
  - Richard H. Scheuermann
  - Lindsay G. Cowell
  doi: 10.3389/fimmu.2018.00976
  id: doi:10.3389/fimmu.2018.00976
  journal: Frontiers in Immunology
  preferred: true
  title: 'VDJServer: A Cloud-Based Analysis Portal and Data Commons for Immune Repertoire
    Sequences and Rearrangements'
  year: '2018'
repository: https://github.com/vdjserver
rrid: SCR_014356
taxon:
- NCBITaxon:9606
---
VDJServer

## Description

VDJServer is a NIAID-supported cloud analysis platform and AIRR-compliant data
repository for adaptive immune receptor repertoire (AIRR) sequencing. It is one of
the source repositories harvested by the NIAID Data Ecosystem Discovery Portal.

VDJServer is run at UT Southwestern Medical Center with NIAID support. Its
Community Data Portal holds public AIRR-seq studies loaded by VDJServer curators,
often reprocessed from raw reads in NCBI SRA and annotated against IMGT germline
references. As a member of the AIRR Data Commons, the repository can be queried
through the standard ADC API, and through the iReceptor Gateway, which integrated
VDJServer as its first remote repository.

The VDJServer software is released under the GNU AGPL v3. No license for the
repository data was found.