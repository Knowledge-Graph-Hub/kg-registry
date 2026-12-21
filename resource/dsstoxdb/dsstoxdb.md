---
activity_status: active
category: DataSource
collection:
- nams
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: EPA_ComptoxTools@epa.gov
  label: EPA CCTE
creation_date: '2025-11-19T00:00:00Z'
description: EPA's Distributed Structure-Searchable Toxicity (DSSTox) database provides
  high-quality chemical and chemistry data underpinning several publicly available
  computational toxicology applications. DSSTox contains curated chemical substances
  mapped to chemical identifiers including CAS Registry Numbers, IUPAC names, SMILES,
  and InChIKeys. The database currently exceeds 1.2 million substances which includes
  chemical lists of interest to EPA, other federal agencies, states, tribes, industry
  and stakeholder groups. DSSTox provides accurate linkages of chemical structures
  to source substance identifiers, allowing high-quality association of chemicals
  to existing toxicity data, bioactivity data, experimental chemical property data
  and enabling structure-based predictive modeling. The database supports the CompTox
  Chemicals Dashboard, EcoTox Knowledgebase, Chemical Exposure Knowledgebase, and
  other EPA tools.
domains:
- toxicology
- chemistry and biochemistry
- environment
- biomedical
homepage_url: https://www.epa.gov/comptox-tools/distributed-structure-searchable-toxicity-dsstox-database
id: dsstoxdb
infores_id: dsstoxdb
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0
name: Distributed Structure-Searchable Toxicity (DSSTox) Database
products:
- category: GraphicalInterface
  description: Web-based interface for searching over 1.2 million chemicals with integrated
    toxicity, bioactivity, and exposure data
  format: http
  id: dsstoxdb.dashboard
  name: CompTox Chemicals Dashboard
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  product_url: https://comptox.epa.gov/dashboard/
- category: MappingProduct
  description: Downloadable Excel and CSV files containing DSSTox identifiers mapped
    to CAS numbers, InChIKeys, SMILES, molecular formulas, and other chemical identifiers
    for over 1.2 million substances
  format: mixed
  id: dsstoxdb.downloads
  latest_version: 10.23645/epacomptox.5588566.v8
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0
  name: DSSTox Data Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  product_url: https://epa.figshare.com/articles/dataset/Chemistry_Dashboard_Data_DSSTox_Identifiers_Mapped_to_CAS_Numbers_and_Names/5588566
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: epa-srs
  - relation_type: prov:wasInformedBy
    source: chemid
  - relation_type: prov:wasInformedBy
    source: pubchem
- category: ProgrammingInterface
  description: Public CTX API documentation for programmatic access to DSSTox chemical
    data and computational toxicology information; individual API keys are required
  format: http
  id: dsstoxdb.api
  name: EPA CompTox API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  product_url: https://www.epa.gov/comptox-tools/computational-toxicology-and-exposure-apis
- category: ProgrammingInterface
  description: Public API for programmatic access to DSSTox data
  format: http
  id: dsstoxdb.chemical-api
  is_public: true
  name: CompTox API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  product_url: https://comptox.epa.gov/ctx-api/docs/chemical.html
- category: DocumentationProduct
  description: Documentation for the DSSTox database
  format: docx
  id: dsstoxdb.description
  name: DSSToxDB Description
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  product_url: https://clowder.edap-cluster.com/files/6616d945e4b063812d70fcb5?dataset=61147fefe4b0856fdc65639b&space=&folder=6616d85ce4b063812d70fc8f
  warnings:
  - 'File was not able to be retrieved when checked on 2026-12-17: HTTP 404 error
    when accessing file'
  - 'File was not able to be retrieved when checked on 2026-12-21: Timeout connecting
    to URL'
- category: GraphProduct
  description: KGX nodes for Molecular Data KP
  format: kgx
  id: molepro.graph.nodes
  name: Nodes for Molecular Data KP
  original_source:
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: tcrd
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: unichem
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: inchikey
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: bigg
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: ctrp
  - relation_type: prov:hadPrimarySource
    source: cmap
  - relation_type: prov:hadPrimarySource
    source: kinomescan
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: gelinea
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: chembank
  - relation_type: prov:hadPrimarySource
    source: inxight-drugs
  - relation_type: prov:hadPrimarySource
    source: probe-miner
  product_file_size: 3676906360
  product_url: https://molepro.s3.amazonaws.com/nodes.tsv
- category: GraphProduct
  description: KGX edges for Molecular Data KP
  format: kgx
  id: molepro.graph.edges
  name: Edges for Molecular Data KP
  original_source:
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: tcrd
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: unichem
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: inchikey
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: bigg
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: ctrp
  - relation_type: prov:hadPrimarySource
    source: cmap
  - relation_type: prov:hadPrimarySource
    source: kinomescan
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: gelinea
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: chembank
  - relation_type: prov:hadPrimarySource
    source: inxight-drugs
  - relation_type: prov:hadPrimarySource
    source: probe-miner
  product_file_size: 20140191116
  product_url: https://molepro.s3.amazonaws.com/edges.tsv
- category: ProgrammingInterface
  description: MolePro API providing access to the knowledge graph of chemical entities
    and biological targets
  format: http
  id: molepro.api
  name: MolePro API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: bigg
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembank
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: cmap
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: ctrp
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: gelinea
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: inxight-drugs
  - relation_type: prov:hadPrimarySource
    source: kinomescan
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: probe-miner
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  product_url: https://molepro.transltr.io/molecular_data_provider/api
- category: ProgrammingInterface
  description: TRAPI-compliant interface for MolePro knowledge graph following the
    Translator Reasoner API standard
  format: http
  id: molepro.trapi
  name: MolePro TRAPI Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: bigg
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembank
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: cmap
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: ctrp
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: gelinea
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: inxight-drugs
  - relation_type: prov:hadPrimarySource
    source: kinomescan
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: probe-miner
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  product_url: https://molepro-trapi.transltr.io/molepro/trapi/v1.5/ui/
- category: Product
  description: Catalog of MolePro knowledge sources in JSON format
  format: json
  id: molepro.catalog
  name: MolePro Knowledge Sources Catalog
  original_source:
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: bigg
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembank
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: cmap
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: ctrp
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: gelinea
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: inxight-drugs
  - relation_type: prov:hadPrimarySource
    source: kinomescan
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: probe-miner
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  product_file_size: 2127877
  product_url: https://translator.broadinstitute.org/molecular_data_provider/transformers
- category: GraphicalInterface
  description: A browser interface for a knowledge graph for Alzheimer's Disease.
  format: http
  id: alzkb.browser
  name: AlzKB Graph Database Browser
  original_source:
  - relation_type: prov:hadPrimarySource
    source: alzkb
  - relation_type: prov:hadPrimarySource
    source: aop-db
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hrpimp
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: pharmacotherapydb
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: tissues
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  product_url: https://alzkb.ai:7473/login
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: hetionet
- category: GraphProduct
  description: Memgraph data release for AlzKB.
  format: mixed
  id: alzkb.data
  name: AlzKB Data Release (Version 2.0.0)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: alzkb
  - relation_type: prov:hadPrimarySource
    source: aop-db
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hrpimp
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: pharmacotherapydb
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: tissues
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  product_url: https://github.com/EpistasisLab/AlzKB/releases/tag/v2.0.0
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: hetionet
- category: GraphicalInterface
  description: Web interface to the CompTox Chemicals Dashboard, supporting search
    by chemical identifiers (e.g., DTXSID, CASRN), product use categories, and assays/genes,
    plus advanced (mass/formula) and batch searches, with per-chemical pages covering
    chemistry, hazard, bioactivity, ADME/IVIVE, and exposure data.
  format: http
  id: comptox-dashboard.portal
  is_public: true
  name: CompTox Chemicals Dashboard Web Application
  original_source:
  - relation_type: prov:hadPrimarySource
    source: comptox-dashboard
  - relation_type: prov:wasDerivedFrom
    source: dsstoxdb
  - relation_type: prov:wasDerivedFrom
    source: toxcast
  - relation_type: prov:wasDerivedFrom
    source: tox21
  - relation_type: prov:wasDerivedFrom
    source: toxvaldb
  - relation_type: prov:wasDerivedFrom
    source: toxrefdb
  - relation_type: prov:wasDerivedFrom
    source: httk
  - relation_type: prov:wasDerivedFrom
    source: pubchem
  product_url: https://comptox.epa.gov/dashboard
- category: ProgrammingInterface
  description: The EPA Computational Toxicology and Exposure (CTX) APIs, providing
    programmatic access to the chemical, hazard, bioactivity, and exposure data domains
    that underlie the CompTox Chemicals Dashboard. A free API key is required.
  format: http
  id: comptox-dashboard.ctx-api
  name: CTX (Computational Toxicology and Exposure) APIs
  original_source:
  - relation_type: prov:hadPrimarySource
    source: comptox-dashboard
  - relation_type: prov:wasDerivedFrom
    source: dsstoxdb
  - relation_type: prov:wasDerivedFrom
    source: toxcast
  - relation_type: prov:wasDerivedFrom
    source: toxvaldb
  product_url: https://www.epa.gov/comptox-tools/computational-toxicology-and-exposure-apis-about
- category: Product
  description: EPA's downloadable computational toxicology data page, collecting bulk
    downloads of the datasets surfaced in the Dashboard (e.g., DSSTox identifiers,
    invitrodb, ToxRefDB, ToxValDB, CPDat, HTTK).
  format: mixed
  id: comptox-dashboard.downloads
  name: Downloadable Computational Toxicology Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: comptox-dashboard
  - relation_type: prov:wasDerivedFrom
    source: dsstoxdb
  - relation_type: prov:wasDerivedFrom
    source: toxcast
  - relation_type: prov:wasDerivedFrom
    source: toxrefdb
  - relation_type: prov:wasDerivedFrom
    source: toxvaldb
  - relation_type: prov:wasDerivedFrom
    source: httk
  product_url: https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data
- category: GraphicalInterface
  description: NICE Search, the interactive query interface for exploring curated
    chemical, in vitro and high-throughput screening, physicochemical, and reference
    in vivo toxicity data by chemical, assay, endpoint, and mechanistic target, with
    filtering and export.
  format: http
  id: nice.search
  is_public: true
  name: NICE Search
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nice
  - relation_type: prov:hadPrimarySource
    source: toxcast
  - relation_type: prov:hadPrimarySource
    source: tox21
  - relation_type: prov:hadPrimarySource
    source: comptox-dashboard
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: opera
  product_url: https://ice.ntp.niehs.nih.gov/search
- category: Product
  description: The NICE data downloads and dataset descriptions, providing access
    to curated chemical data, curated in vitro and high-throughput screening (cHTS)
    assay data, physicochemical and ADME property data, and reference in vivo toxicity
    datasets.
  format: http
  id: nice.data
  is_public: true
  name: NICE Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nice
  - relation_type: prov:hadPrimarySource
    source: toxcast
  - relation_type: prov:hadPrimarySource
    source: tox21
  - relation_type: prov:hadPrimarySource
    source: comptox-dashboard
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: opera
  product_url: https://ice.ntp.niehs.nih.gov/DATASETDESCRIPTION
- category: ProgrammingInterface
  description: SRS REST web services (OpenAPI/Swagger documented, version v1.2) returning
    JSON records for substances queried by CAS number, name or synonym, EPA ID, internal
    tracking number, ITIS taxonomic serial number, CompTox DTXSID, substance list
    acronym, classification, or characteristic, plus lookups of TSCA generic substances
    by PMN or accession number. Records include identifiers such as CAS numbers, DTXSIDs,
    InChI, and SMILES, and the synonyms used by each EPA list.
  format: http
  id: epa-srs.rest_api
  is_public: true
  name: SRS REST Web Services
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-srs
  product_url: https://cdxapps.epa.gov/oms-substance-registry-services/swagger-ui/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dsstoxdb
  - relation_type: prov:wasInformedBy
    source: itis
- category: MappingProduct
  compression: zip
  description: Zipped tab-delimited UNII records file with one row per UNII, giving
    the display name, molecular formula, InChIKey, SMILES, ingredient type and ISO
    11238 substance type, plus cross-references to CAS registry numbers, EC numbers,
    NCI Thesaurus, RxNorm, PubChem, EMA SMS IDs, EPA CompTox (DSSTox), Catalogue of
    Life, ITIS, NCBI Taxonomy, USDA PLANTS, Plants of the World Online, GRIN, the
    Kew Medicinal Plant Names Services, INN and USAN codes, and DailyMed. Also includes
    the Legacy UNIIs file.
  format: tsv
  id: unii.data
  name: UNII Data Download
  original_source:
  - relation_type: prov:hadPrimarySource
    source: unii
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: dsstoxdb
  - relation_type: prov:hadPrimarySource
    source: catalogue-of-life
  - relation_type: prov:hadPrimarySource
    source: itis
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: dailymed
  product_file_size: 14477857
  product_url: https://precision.fda.gov/uniisearch/archive/latest/UNII_Data.zip
- category: GraphProduct
  description: FDA Substance Knowledge Graph, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  format: hdt
  id: fda-substance-kg.graph
  name: FDA Substance Knowledge Graph (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fda-substance-kg
  - relation_type: prov:hadPrimarySource
    source: unii
  - relation_type: prov:wasInfluencedBy
    source: pubchem
  - relation_type: prov:wasInfluencedBy
    source: dsstoxdb
  - relation_type: prov:wasInfluencedBy
    source: rxnorm
  product_file_size: 1243450291
  product_url: https://apps.okn.us/kgf/fda-substance-kg/latest/export/data.hdt
publications:
- authors:
  - Grulke CM
  - Williams AJ
  - Thillanadarajah I
  - Richard AM
  doi: 10.1016/j.comtox.2019.100096
  id: https://pubmed.ncbi.nlm.nih.gov/33426407
  journal: Comput Toxicol
  preferred: true
  title: 'EPA''s DSSTox database: History of development of a curated chemistry resource
    supporting computational toxicology research'
  year: '2019'
- authors:
  - Williams AJ
  - Grulke CM
  - Edwards J
  - McEachran AD
  - Mansouri K
  - Baker NC
  - Patlewicz G
  - Shah I
  - Wambaugh JF
  - Judson RS
  - Richard AM
  doi: 10.1186/s13321-017-0247-6
  id: doi:10.1186/s13321-017-0247-6
  journal: Journal of Cheminformatics
  title: 'The CompTox Chemistry Dashboard: a community data resource for environmental
    chemistry'
  year: '2017'
---
# Distributed Structure-Searchable Toxicity (DSSTox) Database

EPA's Distributed Structure-Searchable Toxicity (DSSTox) database is a comprehensive public resource for high-quality chemical and chemistry data. From its inception in 2004, DSSTox has focused on quality data curation to resolve chemical identifier errors and ensure accurate chemical structure alignment with data important to assessing chemical risk.

## Key Features

- **Over 1.2 million curated substances** with quality-controlled chemical identifiers
- **Accurate structure-identifier mappings** including CAS RNs, IUPAC names, SMILES, InChIKeys
- **Multi-tiered quality control** with five QC levels conveying curator confidence
- **Integration with EPA tools** including CompTox Chemicals Dashboard, EcoTox Knowledgebase, and Chemical Exposure Knowledgebase
- **Public data access** through web applications, API, and downloadable files

## Background

DSSTox started as a manual curation of 7,000 chemicals and expanded using auto-loads from EPA's Substance Registry Services (SRS), the National Library of Medicine's ChemID, and PubChem. The curation process requires uniquely mapped identifiers (CAS RN, name, and structure) for each substance, rejecting content where any two identifiers conflict either within or across datasets.

## Information Resource ID

This resource has the Information Resource identifier: `infores:dsstoxdb`