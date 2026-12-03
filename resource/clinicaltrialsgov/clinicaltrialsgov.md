---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: ClinicalTrials.gov@nih.gov
  - contact_type: url
    value: https://clinicaltrials.gov/about-site/contact
  id: ncbi
  label: National Library of Medicine Clinical Trials Team
- category: Organization
  contact_details:
  - contact_type: email
    value: register@clinicaltrials.gov
  label: ClinicalTrials.gov Help Desk
creation_date: '2025-05-28T00:00:00Z'
description: ClinicalTrials.gov is a database of privately and publicly funded clinical studies
  conducted around the world, maintained by the National Library of Medicine (NLM) at the
  National Institutes of Health (NIH). The registry contains information on over 400,000 studies
  covering a wide range of diseases and conditions, providing details about study design,
  locations, eligibility criteria, interventions, outcomes, and results. ClinicalTrials.gov
  serves as the primary registry for clinical trials required by the FDA Amendments Act and
  is a data provider to the WHO International Clinical Trials Registry Platform (ICTRP).
  studies conducted around the world, maintained by the National Library of Medicine
  (NLM) at the National Institutes of Health (NIH). The registry contains information
  on over 400,000 studies covering a wide range of diseases and conditions, providing
  details about study design, locations, eligibility criteria, interventions, outcomes,
  and results. ClinicalTrials.gov serves as the primary registry for clinical trials
  required by the FDA Amendments Act and WHO International Clinical Trials Registry
  Platform (ICTRP).
domains:
- clinical
- biomedical
- public health
- drug discovery
- precision medicine
- clinical trials
fairsharing_id: FAIRsharing.mewhad
homepage_url: https://clinicaltrials.gov/
id: clinicaltrialsgov
infores_id: clinicaltrials
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://clinicaltrials.gov/about-site/terms-conditions
  label: Public Domain
name: ClinicalTrials.gov
products:
- category: GraphicalInterface
  description: Web-based interface for searching and browsing clinical trials with
    advanced filtering and export capabilities
  format: http
  id: clinicaltrialsgov.search
  name: ClinicalTrials.gov Search Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://clinicaltrials.gov/search
- category: ProgrammingInterface
  description: RESTful API providing programmatic access to all clinical trial records
    with JSON and CSV output formats
  format: http
  id: clinicaltrialsgov.api
  is_public: true
  name: ClinicalTrials.gov API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://clinicaltrials.gov/data-api/api
- category: Product
  description: Bulk downloads of all clinical trial records in multiple formats including
    XML, JSON, and CSV
  format: mixed
  id: clinicaltrialsgov.downloads
  name: ClinicalTrials.gov Data Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://clinicaltrials.gov/data-about-studies/download-clinical-trial-data
- category: Product
  description: Aggregate Analysis of ClinicalTrials.gov (AACT) - A relational PostgreSQL
    database containing all clinical trial data, updated daily
  format: postgres
  id: clinicaltrialsgov.aact
  name: AACT Database
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: aact
  product_url: https://aact.ctti-clinicaltrials.org/
- category: DocumentationProduct
  description: Comprehensive documentation covering data structure, data element definitions,
    and API usage
  format: http
  id: clinicaltrialsgov.docs
  name: ClinicalTrials.gov Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://clinicaltrials.gov/about-site
- category: GraphProduct
  description: The SPOKE knowledge graph containing nodes and edges from multiple
    biomedical data sources.
  format: http
  id: spoke.graph
  name: SPOKE Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: atc
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: bioplex
  - relation_type: prov:hadPrimarySource
    source: bv-brc
  - relation_type: prov:hadPrimarySource
    source: cdc-places
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: cosmic
  - relation_type: prov:hadPrimarySource
    source: dailymed
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: ec
  - relation_type: prov:hadPrimarySource
    source: epa-ucmr
  - relation_type: prov:hadPrimarySource
    source: fideo
  - relation_type: prov:hadPrimarySource
    source: foodb
  - relation_type: prov:hadPrimarySource
    source: foodon
  - relation_type: prov:hadPrimarySource
    source: gdsc
  - relation_type: prov:hadPrimarySource
    source: geonames
  - relation_type: prov:hadPrimarySource
    source: ghr
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: hpa
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: metacyc
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: mirdb
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: opentargets
  - relation_type: prov:hadPrimarySource
    source: pathophenodb
  - relation_type: prov:hadPrimarySource
    source: pathwaycommons
  - relation_type: prov:hadPrimarySource
    source: pfam
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: protcid
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: spoke
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: tflink
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  product_url: https://spoke.ucsf.edu/data-tools
- category: GraphProduct
  description: DisGeNET data, including gene to disease associations and variant to
    disease associations (requires registration and subscription).
  format: http
  id: disgenet.data
  name: DisGeNET Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clingen
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: mgd
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: psygenet
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: phewascat
  - relation_type: prov:hadPrimarySource
    source: ukbiobank
  - relation_type: prov:hadPrimarySource
    source: finngen
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://www.disgenet.com/
- category: ProcessProduct
  description: INDRA CoGEx is a graph database integrating causal relations, ontological
    relations, properties, and data, assembled at scale automatically from the scientific
    literature and structured sources. This is the code to build the graph.
  format: python
  id: indra.cogex.code
  name: INDRA CoGEx Build Code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: ccle
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: indra
  product_url: https://github.com/gyorilab/indra_cogex
- category: Product
  description: Complete RepoDB dataset containing drug repositioning successes and
    failures, with approved drugs, indications, and clinical trial outcomes. Distributed
    as full.csv via the figshare deposit "repoDB (Final Database)" (DOI 10.6084/m9.figshare.3811674).
  format: csv
  id: repodb.full_dataset
  name: RepoDB Full Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: repodb
  product_file_size: 1029743
  product_url: https://ndownloader.figshare.com/files/7341422
- category: Product
  description: Clinical trial information from ClinicalTrials.gov
  format: http
  id: genecards.clinical.trials
  name: GeneCards Clinical Trials
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: genecards
  product_url: https://www.genecards.org/
  warnings:
  - The site returns HTTP 403 to automated clients (2026-03-30 and 2026-11-24), so this
    URL has not been confirmed by an automated check.
- category: Product
  description: Cloud-based PostgreSQL database with daily refreshed clinical trial
    data, accessible via standard PostgreSQL clients
  format: postgres
  id: aact.database
  name: AACT Cloud Database
  original_source:
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://aact.ctti-clinicaltrials.org/connect
- category: Product
  description: Static downloadable copies of the complete AACT database
  format: postgres
  id: aact.downloads
  name: AACT Database Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://aact.ctti-clinicaltrials.org/downloads
- category: Product
  compression: gzip
  description: clinicaltrials OBO
  format: obo
  id: obo-db-ingest.clinicaltrialsgov.obo
  license:
    id: https://clinicaltrials.gov/about-site/terms-conditions#availability
    label: Custom
  name: clinicaltrials OBO
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  product_file_size: 41571299
  product_url: https://w3id.org/biopragmatics/resources/clinicaltrials/clinicaltrials.obo.gz
- category: Product
  compression: gzip
  description: clinicaltrials OWL
  format: owl
  id: obo-db-ingest.clinicaltrialsgov.owl
  license:
    id: https://clinicaltrials.gov/about-site/terms-conditions#availability
    label: Custom
  name: clinicaltrials OWL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  product_file_size: 40291602
  product_url: https://w3id.org/biopragmatics/resources/clinicaltrials/clinicaltrials.owl.gz
- category: Product
  compression: gzip
  description: clinicaltrials OBO Graph JSON
  format: json
  id: obo-db-ingest.clinicaltrialsgov.json
  license:
    id: https://clinicaltrials.gov/about-site/terms-conditions#availability
    label: Custom
  name: clinicaltrials OBO Graph JSON
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  product_file_size: 40813205
  product_url: https://w3id.org/biopragmatics/resources/clinicaltrials/clinicaltrials.json.gz
- category: MappingProduct
  description: clinicaltrials SSSOM
  format: sssom
  id: obo-db-ingest.clinicaltrialsgov.sssom.tsv
  license:
    id: https://clinicaltrials.gov/about-site/terms-conditions#availability
    label: Custom
  name: clinicaltrials SSSOM
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  product_file_size: 6299996
  product_url: https://w3id.org/biopragmatics/resources/clinicaltrials/clinicaltrials.sssom.tsv
- category: Product
  description: clinicaltrials Nodes TSV
  format: tsv
  id: obo-db-ingest.clinicaltrialsgov.tsv
  license:
    id: https://clinicaltrials.gov/about-site/terms-conditions#availability
    label: Custom
  name: clinicaltrials Nodes TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  product_file_size: 19140027
  product_url: https://w3id.org/biopragmatics/resources/clinicaltrials/clinicaltrials.tsv
- category: Product
  description: Raw format target information including all TTD target data
  format: txt
  id: ttd.targets-raw
  name: TTD Targets Information
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-01-TTD_target_download.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-29_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Drug to disease mapping with ICD identifiers
  format: txt
  id: ttd.drug-disease
  name: Drug-Disease Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-05-Drug_disease.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-30_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Target to disease mapping with ICD identifiers
  format: txt
  id: ttd.target-disease
  name: Target-Disease Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-06-Target_disease.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Target to drug mapping with mode of action information
  format: csv
  id: ttd.target-drug
  name: Target-Drug Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-07-Drug-TargetMapping.xlsx
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Biomarker to disease mapping with ICD identifiers
  format: txt
  id: ttd.biomarker-disease
  name: Biomarker-Disease Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-08-Biomarker_disease.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Target to compound mapping with experimental activity data
  format: txt
  id: ttd.target-compound
  name: Target-Compound Activity Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-09-Target_compound_activity.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.3.6
  description: KGX JSONL graph package for CTKP distributed via the NCATS Translator
    release site (release 2026_03_27; build ctkp_3.1.37_a99268cc_2025sep1_4.3.6; source
    version 3.1.37; Biolink 4.3.6; Node Normalizer 2025sep1).
  edge_count: 438575
  format: kgx-jsonl
  id: translator.ctkp.graph
  latest_version: '2026_03_27'
  license:
    id: https://opensource.org/license/mit/
    label: MIT
  name: Translator CTKP KGX Graph
  node_count: 41243
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.rtx.ai/releases/ctkp/latest/
  versions:
  - '2026_03_27'
  - ctkp_3.1.37_a99268cc_2025sep1_4.3.6
- category: Product
  compression: zip
  description: Pipe-delimited text exports of the AACT database for import into databases
    or analysis tools
  format: csv
  id: aact.pipe_delimited
  name: AACT Pipe-Delimited Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://aact.ctti-clinicaltrials.org/downloads
- category: Product
  description: Alzheimer's disease case study drug repurposing predictions
  format: csv
  id: kg-predict.ad_predictions
  name: AD Drug Predictions
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-predict
  product_file_size: 44034
  product_url: http://nlp.case.edu/public/data/GPKG-Predict/case_study_predict_results.csv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: clinicaltrialsgov
- category: Product
  description: Alzheimer's disease National Clinical Trial evidence file used with
    the KG-Predict case study
  format: csv
  id: kg-predict.ad_nct_evidence
  name: AD National Clinical Trial Evidence
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-predict
  product_file_size: 1789
  product_url: http://nlp.case.edu/public/data/GPKG-Predict/ad_nct_evidence.csv
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: clinicaltrialsgov
- category: GraphProduct
  description: Source CSV tables for AcuKG, including acupoint therapeutic actions,
    indications, anatomy relationships, clinical trial links, and PubMed links.
  edge_count: 11527
  format: csv
  id: acukg.csv
  name: AcuKG CSV tables
  node_count: 1839
  original_source:
  - relation_type: prov:hadPrimarySource
    source: acukg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:used
    source: mesh
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: snomedct
  product_url: https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/tree/main/AcuKG
- category: GraphProduct
  description: RDF Turtle representation of AcuKG relationship tables.
  edge_count: 11527
  format: ttl
  id: acukg.rdf
  name: AcuKG RDF Turtle files
  node_count: 1839
  original_source:
  - relation_type: prov:hadPrimarySource
    source: acukg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:used
    source: mesh
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: snomedct
  product_url: https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/tree/main/AcuKG_RDF
- category: GraphProduct
  description: JSON representation of AcuKG relationship tables.
  edge_count: 11527
  format: json
  id: acukg.json
  name: AcuKG JSON files
  node_count: 1839
  original_source:
  - relation_type: prov:hadPrimarySource
    source: acukg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:used
    source: mesh
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: snomedct
  product_url: https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/tree/main/AcuKG_json
- category: GraphProduct
  description: Multilayer epilepsy knowledge graph generated by the myAURA data processing
    workflow from biomedical, clinical, literature, and patient-centered data sources.
  format: mixed
  id: myaura.graph
  name: myAURA epilepsy knowledge graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: myaura
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: web-of-science
  product_url: https://github.com/cns-iu/myaura
- category: ProgrammingInterface
  description: REST API for searching identifiers and special keywords, mapping between
    data sources with a chain-query syntax, and retrieving entries across the integrated
    BioBTree databases.
  format: http
  id: biobtree.api
  is_public: true
  name: BioBTree REST API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biobtree
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: alphafold
  - relation_type: prov:hadPrimarySource
    source: alphamissense
  - relation_type: prov:hadPrimarySource
    source: bao
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: brenda
  - relation_type: prov:hadPrimarySource
    source: cellosaurus
  - relation_type: prov:hadPrimarySource
    source: cellphonedb
  - relation_type: prov:hadPrimarySource
    source: cellxgene
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: collectri
  - relation_type: prov:hadPrimarySource
    source: corum
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: eco
  - relation_type: prov:hadPrimarySource
    source: efo
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: fantom5
  - relation_type: prov:hadPrimarySource
    source: gencc
  - relation_type: prov:hadPrimarySource
    source: gnomad
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gpn-star
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: hmdd
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: intogen
  - relation_type: prov:hadPrimarySource
    source: jaspar
  - relation_type: prov:hadPrimarySource
    source: lipidmaps
  - relation_type: prov:hadPrimarySource
    source: mavedb
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: mirdb
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: ncrnadrug
  - relation_type: prov:hadPrimarySource
    source: npinter
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: panelapp
  - relation_type: prov:hadPrimarySource
    source: pangolin
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: revel
  - relation_type: prov:hadPrimarySource
    source: rhea
  - relation_type: prov:hadPrimarySource
    source: rnacentral
  - relation_type: prov:hadPrimarySource
    source: sabdab
  - relation_type: prov:hadPrimarySource
    source: saprot
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: spliceai
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: surechembl
  - relation_type: prov:hadPrimarySource
    source: swisslipid
  - relation_type: prov:hadPrimarySource
    source: therasabdab
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  product_url: https://sugi.bio/biobtree/api/
- category: GraphicalInterface
  description: Web-based interface for searching and browsing comprehensive gene-centric
    information integrating data from over 200 sources
  format: http
  id: genecards.web.interface
  name: GeneCards Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: 5srrnadb
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: alphafold
  - relation_type: prov:hadPrimarySource
    source: aminode
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: biocyc
  - relation_type: prov:hadPrimarySource
    source: biogps
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: bitterdb
  - relation_type: prov:hadPrimarySource
    source: cdd
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: compartments
  - relation_type: prov:hadPrimarySource
    source: cosmic
  - relation_type: prov:hadPrimarySource
    source: craft
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbsuper
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: dgv
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: efo
  - relation_type: prov:hadPrimarySource
    source: ena
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: epd
  - relation_type: prov:hadPrimarySource
    source: fabric
  - relation_type: prov:hadPrimarySource
    source: fantom5
  - relation_type: prov:hadPrimarySource
    source: flybase
  - relation_type: prov:hadPrimarySource
    source: gard
  - relation_type: prov:hadPrimarySource
    source: gencode
  - relation_type: prov:hadPrimarySource
    source: genecards
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: genomernai
  - relation_type: prov:hadPrimarySource
    source: glyconnect
  - relation_type: prov:hadPrimarySource
    source: glygen
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: gtrnadb
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: homologene
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: hpa
  - relation_type: prov:hadPrimarySource
    source: hprd
  - relation_type: prov:hadPrimarySource
    source: humancyc
  - relation_type: prov:hadPrimarySource
    source: icd10
  - relation_type: prov:hadPrimarySource
    source: icd11
  - relation_type: prov:hadPrimarySource
    source: iid
  - relation_type: prov:hadPrimarySource
    source: imgt
  - relation_type: prov:hadPrimarySource
    source: innatedb
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: kg-monarch
  - relation_type: prov:hadPrimarySource
    source: lncbase
  - relation_type: prov:hadPrimarySource
    source: lncbook
  - relation_type: prov:hadPrimarySource
    source: lncipedia
  - relation_type: prov:hadPrimarySource
    source: lncrnadisease
  - relation_type: prov:hadPrimarySource
    source: malacards
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: medlineplus
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: mint
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: mirgenedb
  - relation_type: prov:hadPrimarySource
    source: mirtarbase
  - relation_type: prov:hadPrimarySource
    source: modomics
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: nextprot
  - relation_type: prov:hadPrimarySource
    source: noncode
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: opentargets
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: pathwaycommons
  - relation_type: prov:hadPrimarySource
    source: paxdb
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pdbe
  - relation_type: prov:hadPrimarySource
    source: pfam
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: pirsf
  - relation_type: prov:hadPrimarySource
    source: prosite
  - relation_type: prov:hadPrimarySource
    source: proteomicsdb
  - relation_type: prov:hadPrimarySource
    source: proteopedia
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubtator
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: rfam
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: rnacentral
  - relation_type: prov:hadPrimarySource
    source: scop
  - relation_type: prov:hadPrimarySource
    source: sfld
  - relation_type: prov:hadPrimarySource
    source: sgd
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: silva
  - relation_type: prov:hadPrimarySource
    source: simap
  - relation_type: prov:hadPrimarySource
    source: smart
  - relation_type: prov:hadPrimarySource
    source: snodb
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: snopy
  - relation_type: prov:hadPrimarySource
    source: srpdb
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: tair
  - relation_type: prov:hadPrimarySource
    source: tarbase
  - relation_type: prov:hadPrimarySource
    source: tissues
  - relation_type: prov:hadPrimarySource
    source: treefam
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  - relation_type: prov:hadPrimarySource
    source: ucsc
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: vista
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: wikipedia
  - relation_type: prov:hadPrimarySource
    source: wormbase
  product_url: https://www.genecards.org/
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.2.1
  compression: gzip
  description: Human-scoped, Neo4j-ready subgraph of the BioBTree knowledge graph, exported
    as a biolink-typed KGX graph (~47M nodes / ~151M edges, ~9.6 GB compressed across
    node and edge files in both TSV and JSON Lines, plus a manifest). A practical projection
    of the full graph for human-centric biomedical use. Sources without compatible redistribution
    terms are excluded (full OMIM data, CTD, PanelApp, miRDB, and the SpliceAI and AlphaMissense
    variant-prediction layers). Published on Zenodo.
  edge_count: 150949120
  format: kgx
  id: biobtree.graph.human-subgraph
  latest_version: v2-2026-11
  license:
    id: https://creativecommons.org/licenses/by-nc-sa/4.0/
    label: CC-BY-NC-SA-4.0
  name: BioBTree Knowledge Graph - Human Subgraph (KGX)
  node_categories:
  - biolink:BiologicalProcess
  - biolink:Cell
  - biolink:CellLine
  - biolink:CellularComponent
  - biolink:CodingSequence
  - biolink:Disease
  - biolink:DiseaseOrPhenotypicFeature
  - biolink:Drug
  - biolink:Exon
  - biolink:Gene
  - biolink:GrossAnatomicalStructure
  - biolink:MacromolecularComplex
  - biolink:MolecularActivity
  - biolink:NoncodingRNAProduct
  - biolink:NucleicAcidSequenceMotif
  - biolink:OrganismTaxon
  - biolink:Pathway
  - biolink:PhenotypicFeature
  - biolink:Protein
  - biolink:ProteinDomain
  - biolink:ProteinFamily
  - biolink:Publication
  - biolink:RegulatoryRegion
  - biolink:SequenceVariant
  - biolink:SmallMolecule
  - biolink:Transcript
  node_count: 47361928
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biobtree
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: alphafold
  - relation_type: prov:hadPrimarySource
    source: bao
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: brenda
  - relation_type: prov:hadPrimarySource
    source: cellosaurus
  - relation_type: prov:hadPrimarySource
    source: cellphonedb
  - relation_type: prov:hadPrimarySource
    source: cellxgene
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: collectri
  - relation_type: prov:hadPrimarySource
    source: corum
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: eco
  - relation_type: prov:hadPrimarySource
    source: efo
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: fantom5
  - relation_type: prov:hadPrimarySource
    source: gencc
  - relation_type: prov:hadPrimarySource
    source: gnomad
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: jaspar
  - relation_type: prov:hadPrimarySource
    source: lipidmaps
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: rhea
  - relation_type: prov:hadPrimarySource
    source: rnacentral
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: surechembl
  - relation_type: prov:hadPrimarySource
    source: swisslipid
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  predicates:
  - biolink:actively_involved_in
  - biolink:affects
  - biolink:associated_with
  - biolink:close_match
  - biolink:derives_from
  - biolink:directly_physically_interacts_with
  - biolink:enables
  - biolink:expressed_in
  - biolink:gene_associated_with_condition
  - biolink:gene_product_of
  - biolink:has_adverse_event
  - biolink:has_gene_product
  - biolink:has_part
  - biolink:has_participant
  - biolink:has_phenotype
  - biolink:in_clinical_trials_for
  - biolink:in_taxon
  - biolink:interacts_with
  - biolink:is_sequence_variant_of
  - biolink:located_in
  - biolink:member_of
  - biolink:mentions
  - biolink:orthologous_to
  - biolink:paralogous_to
  - biolink:participates_in
  - biolink:physically_interacts_with
  - biolink:regulates
  - biolink:related_to
  - biolink:same_as
  - biolink:subclass_of
  - biolink:transcribed_from
  - biolink:translates_to
  - biolink:treats_or_applied_or_studied_to_treat
  product_url: https://doi.org/10.5281/zenodo.20816741
- category: GraphProduct
  description: The SPOKE-OKN knowledge graph, an OKN-hosted RDF publication of the
    SPOKE biomedical and environmental health knowledge graph, served through FRINK
    query services.
  format: ttl
  id: spoke-okn.graph
  name: SPOKE-OKN Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: spoke-okn
  - relation_type: prov:wasDerivedFrom
    source: spoke
  product_url: https://spoke.ucsf.edu
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: bgee
  - relation_type: prov:wasInfluencedBy
    source: bindingdb
  - relation_type: prov:wasInfluencedBy
    source: bv-brc
  - relation_type: prov:wasInfluencedBy
    source: chembl
  - relation_type: prov:wasInfluencedBy
    source: civic
  - relation_type: prov:wasInfluencedBy
    source: cl
  - relation_type: prov:wasInfluencedBy
    source: clinicaltrialsgov
  - relation_type: prov:wasInfluencedBy
    source: diseases
  - relation_type: prov:wasInfluencedBy
    source: doid
  - relation_type: prov:wasInfluencedBy
    source: drugbank
  - relation_type: prov:wasInfluencedBy
    source: drugcentral
  - relation_type: prov:wasInfluencedBy
    source: foodb
  - relation_type: prov:wasInfluencedBy
    source: gdsc
  - relation_type: prov:wasInfluencedBy
    source: go
  - relation_type: prov:wasInfluencedBy
    source: gwascatalog
  - relation_type: prov:wasInfluencedBy
    source: hpa
  - relation_type: prov:wasInfluencedBy
    source: interpro
  - relation_type: prov:wasInfluencedBy
    source: kegg
  - relation_type: prov:wasInfluencedBy
    source: lincs-l1000
  - relation_type: prov:wasInfluencedBy
    source: mesh
  - relation_type: prov:wasInfluencedBy
    source: metacyc
  - relation_type: prov:wasInfluencedBy
    source: ncbigene
  - relation_type: prov:wasInfluencedBy
    source: ncbitaxon
  - relation_type: prov:wasInfluencedBy
    source: omim
  - relation_type: prov:wasInfluencedBy
    source: pathophenodb
  - relation_type: prov:wasInfluencedBy
    source: pfam
  - relation_type: prov:wasInfluencedBy
    source: pid
  - relation_type: prov:wasInfluencedBy
    source: protcid
  - relation_type: prov:wasInfluencedBy
    source: pubmed
  - relation_type: prov:wasInfluencedBy
    source: reactome
  - relation_type: prov:wasInfluencedBy
    source: sider
  - relation_type: prov:wasInfluencedBy
    source: string
  - relation_type: prov:wasInfluencedBy
    source: uberon
  - relation_type: prov:wasInfluencedBy
    source: uniprot
  - relation_type: prov:wasInfluencedBy
    source: wikipathways
- category: GraphProduct
  description: Live TRAPI/BioThings metadata endpoint for the Multiomics BigGIM-DrugResponse
    KP, exposing the multiomics knowledge graph served by the Multiomics Provider
    (built from GTEx, TCGA, and drug-response data, with additional clinical-trials,
    drug-approval and knowledge-resource inputs).
  format: json
  id: multiomics-kp.graph
  name: Multiomics KP Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: tcga
  - relation_type: prov:hadPrimarySource
    source: gdsc
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: dailymed
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://biothings.transltr.io/biggim_drugresponse_kp/metadata
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: aact
  - relation_type: prov:wasInfluencedBy
    source: biogrid
  - relation_type: prov:wasInfluencedBy
    source: huri
  - relation_type: prov:wasInfluencedBy
    source: cellmarker
  - relation_type: prov:wasInfluencedBy
    source: drugcentral
  - relation_type: prov:wasInfluencedBy
    source: ttd
  - relation_type: prov:wasInfluencedBy
    source: pubmed
- category: GraphProduct
  description: Every OnCo record in one JSON file, each with its plain-English summary,
    technical summary, dated facts, relationship fields and source links.
  format: json
  id: onco.all_json
  name: OnCo full corpus (JSON)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: onco
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: europepmc
  - relation_type: prov:hadPrimarySource
    source: openalex
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: wikidata
  - relation_type: prov:hadPrimarySource
    source: openfda
  product_file_size: 31490277
  product_url: https://onco.cc/api/v1/all.json
- category: GraphicalInterface
  description: KLOCD web interface for searching its drug, chemical, gene expression
    dataset, disease, toxicant, literature, patent and organ-on-chip model sub-databases,
    built from PubMed, PubChem, TogoWS, UniChem, DrugBank, ChEMBL, ClinicalTrials.gov,
    AACT, the European Medicines Agency, CTD, NCBI GEO, openFDA and Disease Ontology,
    among other public sources.
  format: http
  id: klocd.portal
  name: KLOCD Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: klocd
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: togows
  - relation_type: prov:hadPrimarySource
    source: unichem
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: ema
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: openfda
  - relation_type: prov:hadPrimarySource
    source: doid
  product_url: http://www.organchip.cn/
- category: Product
  description: Database of clinical studies linked to NIH-funded research projects
  format: csv
  id: nihreporter.clinicalstudies
  name: NIH-Funded Project Clinical Studies
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:wasDerivedFrom
    source: nih-era
  product_url: https://reporter.nih.gov/exporter/clinicalstudies
- category: GraphicalInterface
  description: ICTRP Search Portal for searching trial registration records from all ICTRP
    data providers, with basic and advanced search, filters for phase, results, children,
    COVID-19, rare diseases and genome editing, browsing by health topic and country, and
    links to the original registry records.
  format: http
  id: who-ictrp.portal
  name: ICTRP Search Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: who-ictrp
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: eu-ctr
  - relation_type: prov:hadPrimarySource
    source: isrctn
  product_url: https://trialsearch.who.int/
- category: Product
  description: Export of ICTRP search results (selected records or all records of a search)
    from the Search Portal in XML or CSV format, free of charge under the WHO ICTRP data terms
    and conditions.
  format: xml
  id: who-ictrp.search-export
  name: ICTRP Search Results Export
  original_source:
  - relation_type: prov:hadPrimarySource
    source: who-ictrp
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: eu-ctr
  - relation_type: prov:hadPrimarySource
    source: isrctn
  product_url: https://www.who.int/tools/clinical-trials-registry-platform/network/who-data-set/downloading-records-from-the-ictrp-database
- category: ProgrammingInterface
  connection_url: https://trialsearch.who.int/TrialService.asmx
  description: ICTRP Search Portal Web Service, a SOAP/XML web service (operations include
    GetTrials and GetTrialDetails) for querying the ICTRP database in real time. Access is
    granted to agreed partners for research purposes, and WHO may charge to recoup costs.
  format: xml
  id: who-ictrp.web-service
  is_public: false
  name: ICTRP Search Portal Web Service
  original_source:
  - relation_type: prov:hadPrimarySource
    source: who-ictrp
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: eu-ctr
  - relation_type: prov:hadPrimarySource
    source: isrctn
  product_url: https://www.who.int/tools/clinical-trials-registry-platform/the-ictrp-search-portal/ictrp-search-portal-web-service
- category: GraphicalInterface
  description: Web portal for searching clinical studies and their data objects by keyword,
    registry identifier, PubMed ID or country, with CSV and JSON export of results.
  format: http
  id: ecrin-mdr.portal
  name: ECRIN MDR Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ecrin-mdr
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: who-ictrp
  - relation_type: prov:hadPrimarySource
    source: isrctn
  - relation_type: prov:hadPrimarySource
    source: eu-ctr
  - relation_type: prov:hadPrimarySource
    source: biolincc
  - relation_type: prov:hadPrimarySource
    source: yoda
  product_url: https://newmdr.ecrin.org/
- category: ProgrammingInterface
  description: REST API behind the MDR portal (MDR_FuiPortal.Server), with endpoints for study
    search, lookup by registry ID or PubMed ID, full study and object details, summary statistics
    and an OmicsDI export feed. Documented with Swagger/OpenAPI.
  format: http
  id: ecrin-mdr.api
  name: ECRIN MDR API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ecrin-mdr
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: who-ictrp
  - relation_type: prov:hadPrimarySource
    source: isrctn
  - relation_type: prov:hadPrimarySource
    source: eu-ctr
  - relation_type: prov:hadPrimarySource
    source: biolincc
  - relation_type: prov:hadPrimarySource
    source: yoda
  product_url: https://newmdr.ecrin.org/swagger/index.html
- category: GraphicalInterface
  description: Searchable, filterable catalog of clinical trials whose individual participant-level
    data and clinical study reports are available for request, listed by ClinicalTrials.gov
    NCT number and filterable by Data Partner and generic drug or device name.
  format: http
  id: yoda.trial-catalog
  name: YODA Trial Catalog
  original_source:
  - relation_type: prov:hadPrimarySource
    source: yoda
  - relation_type: prov:wasInfluencedBy
    source: clinicaltrialsgov
  product_url: https://yoda.yale.edu/trials-search/
- category: GraphicalInterface
  description: Web interface for exploring biological relationships in EmBiology
  format: http
  id: embiology.web
  name: EmBiology Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: embiology
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://www.embiology.com/
- category: Product
  compression: zip
  description: Latest CDCDB release (version of 18 June 2024) as CSV tables covering
    clinical trial design groups, studies, conditions, MeSH terms and references,
    FDA Orange Book combination products and patents, patent drug, metadata and IPC
    tables, and the all-combinations table with DrugBank and PubChem identifiers.
  format: csv
  id: cdcdb.csv
  name: CDCDB CSV Tables
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cdcdb
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: fda-orange-book
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: pubchem
  product_file_size: 70422005
  product_url: https://icc.ise.bgu.ac.il/medical_ai/api/version/18.06.2024.zip
  secondary_source:
  - relation_type: prov:used
    source: umls
- category: Product
  compression: zip
  description: Latest CDCDB release (version of 18 June 2024) as a SQLite database
    holding the same tables as the CSV release.
  format: sqlite
  id: cdcdb.sqlite
  name: CDCDB SQLite Database
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cdcdb
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: fda-orange-book
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: pubchem
  product_file_size: 75016574
  product_url: https://icc.ise.bgu.ac.il/medical_ai/api/version/18.06.2024.sqlite.zip
  secondary_source:
  - relation_type: prov:used
    source: umls
- category: Product
  description: Figshare collection accompanying the Scientific Data paper, with the
    CSV and SQLite versions of CDCDB from 12 April 2022, the database schema, a description
    and a read-me file, released under CC0.
  format: mixed
  id: cdcdb.figshare
  name: CDCDB Figshare Collection (12 April 2022)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cdcdb
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: fda-orange-book
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: pubchem
  product_url: https://doi.org/10.6084/m9.figshare.c.5375228.v1
- category: Product
  description: Tab-separated file of clinical investigations of individual plants
    or plant ingredients, with ClinicalTrials.gov registry numbers, titles and trial
    phases.
  format: tsv
  id: cmaup.download.plant-clinical-trials
  name: CMAUP v2.0 Plant Clinical Trial Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cmaup
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://bidd.group/CMAUP/downloadFiles/CMAUPv2.0_download_Plant_Clinical_Trials_Associations.txt
- category: Product
  compression: zip
  description: DCDB 2.0 data as tab-delimited plain text files (drug combinations,
    components, targets and their interactions), formerly offered on the DCDB download
    page alongside an Oracle 11.2 dump.
  format: tsv
  id: dcdb.plain_text_dump
  name: DCDB 2.0 Plain Text Dump
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dcdb
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: fda-orange-book
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: uniprot
  product_url: http://www.cls.zju.edu.cn/dcdb/downloadfile/DCDB2_plaintxt.zip
  warnings:
  - File was not able to be retrieved when checked on 2026-11-12 (HTTP 404); no archived
    copy was found in the Internet Archive.
publications:
- authors:
  - Zarin DA
  - Tse T
  - Williams RJ
  - Califf RM
  - Ide NC
  doi: 10.1056/NEJMsa1012065
  id: https://pubmed.ncbi.nlm.nih.gov/21366476/
  journal: N Engl J Med
  preferred: true
  title: The ClinicalTrials.gov results database--update and key issues
  year: '2011'
repository: https://github.com/ctti-clinicaltrials/aact
rrid: SCR_002309
semantic_farm_prefixes:
- clinicaltrials
taxon:
- NCBITaxon:9606
---
# ClinicalTrials.gov

## Overview

ClinicalTrials.gov is a comprehensive database of clinical studies conducted in the United States and around the world. Maintained by the National Library of Medicine (NLM) at the National Institutes of Health (NIH), it provides the public with easy access to information on publicly and privately supported clinical studies on a wide range of diseases and conditions.

The resource was established in 2000 in response to the Food and Drug Administration Modernization Act of 1997 (FDAMA). The database was expanded in response to the Food and Drug Administration Amendments Act of 2007 (FDAAA) to include more comprehensive trial registration data and basic results reporting. The system continues to evolve to improve transparency in clinical research and provide valuable information to researchers, healthcare providers, and patients.

## Content and Coverage

### Study Types
- **Interventional Studies**: Trials testing new treatments, drugs, devices, or behavioral interventions
- **Observational Studies**: Studies examining health outcomes in specific populations without intervention
- **Expanded Access**: Investigational treatments available outside of clinical trials
- **Patient Registries**: Collections of patient health information for specific diseases or conditions

### Data Elements
Each clinical trial record includes:
- Study identification and registration information
- Study title and summary
- Study design and methodology
- Eligibility criteria (inclusion/exclusion)
- Interventions and comparators
- Outcome measures (primary and secondary)
- Study locations and contact information
- Study start and completion dates
- Participant demographics
- Results data (when available)
- Adverse events
- Publications and references

### Coverage Statistics
- **400,000+** registered clinical studies
- **220+ countries** represented
- **All 50 US states** plus territories
- **Daily updates** with new and modified records

## Regulatory Context

ClinicalTrials.gov serves as the primary registry for:
- FDA Amendments Act (FDAAA) Section 801 compliance
- WHO International Clinical Trials Registry Platform (ICTRP)
- International Committee of Medical Journal Editors (ICMJE) requirements
- Support for regulatory compliance with trial registration and results reporting requirements

## Data Access Methods

### Web Interface
The primary search portal allows:
- Advanced search with multiple filters
- Geographic visualization of study locations
- Export of search results
- Study comparison tools
- Linkage to published literature via PubMed

### REST API
The ClinicalTrials.gov API provides:
- Programmatic access to all trial records
- JSON and CSV output formats
- Field-level queries
- Pagination for large result sets
- Rate limiting: No authentication required for reasonable use

### Bulk Downloads
Complete database exports available in:
- XML format (pipe-delimited files)
- JSON format
- CSV format
- Daily and monthly update files

### AACT Database
The Aggregate Analysis of ClinicalTrials.gov (AACT) database:
- Relational PostgreSQL database
- Daily updates from ClinicalTrials.gov
- Optimized for aggregate analysis and research
- Free access with straightforward schema
- Maintained by the Clinical Trials Transformation Initiative (CTTI)
- Code repository: https://github.com/ctti-clinicaltrials/aact

## Use Cases

1. **Patient Recruitment**: Finding eligible clinical trials for specific conditions
2. **Research**: Analyzing trends in clinical research and drug development
3. **Systematic Reviews**: Identifying all trials for meta-analyses
4. **Regulatory Compliance**: Meeting trial registration requirements
5. **Transparency**: Public access to study designs and results
6. **Competitive Intelligence**: Tracking clinical development pipelines
7. **Public Health**: Monitoring research activity for specific diseases

## Data Quality and Compliance

- Study sponsors and investigators are responsible for data accuracy
- Results must be submitted within one year of study completion (FDAAA requirement)
- NLM performs quality control checks but does not independently verify all data
- Records marked with data quality issues or non-compliance indicators

## Information Resource ID

This resource has the Information Resource identifier: `infores:clinicaltrials`

## Important Notes

- **Registration is not approval**: Listing a study does not mean it has been evaluated by the US Federal Government
- **Results may be incomplete**: Not all studies are required to submit results
- **Contact study sites**: For participation, contact information is provided in each record
- **Updates**: Records are maintained by study sponsors and may be updated throughout the study lifecycle