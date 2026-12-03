---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.orpha.net/en/institutions/get-in-touch/
  label: Orphanet
creation_date: '2025-07-10T00:00:00Z'
description: Orphanet is a unique resource for information and data on rare diseases
  and orphan drugs, aimed at improving diagnosis, care, and treatment of patients
  with rare diseases. It maintains the Orphanet rare disease nomenclature (ORPHAcodes),
  which is essential for improving the visibility of rare diseases in health and research
  information systems.
domains:
- biomedical
- clinical
- rare disease
homepage_url: https://www.orpha.net/
id: orphanet
infores_id: orphanet
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: Orphanet
products:
- category: GraphicalInterface
  description: Main Orphanet portal for rare disease and orphan drug information
  format: http
  id: orphanet.portal
  name: Orphanet Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orpha.net/
- category: GraphicalInterface
  description: Orphadata Science portal for Orphanet scientific knowledge files, ORDO,
    HOOM, and Orphapackets downloads
  format: http
  id: orphanet.orphadata_science
  name: Orphadata Science Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://sciences.orphadata.com/
- category: Product
  description: Orphanet scientific knowledge files for rare disease alignments, classifications,
    genes, phenotypes, functional consequences, epidemiology, and natural history
  format: xml
  id: orphanet.scientific_knowledge_files
  name: Orphanet Scientific Knowledge Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://sciences.orphadata.com/orphanet-scientific-knowledge-files/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hp
  - relation_type: prov:wasInformedBy
    source: mesh
  - relation_type: prov:wasInformedBy
    source: mondo
  - relation_type: prov:wasInformedBy
    source: omim
- category: DocumentationProduct
  description: Current Orphadata Science page for the Orphanet Rare Disease Ontology
    release, including ORDO 4.8 OWL downloads and release notes
  format: http
  id: orphanet.ordo_release
  name: ORDO Release Page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: ordo
  product_url: https://sciences.orphadata.com/ordo/
- category: Product
  description: XML dataset containing information on expert centers dedicated to the
    medical management and/or genetic counselling for rare diseases.
  format: xml
  id: orphanet.expertcenters
  name: Expert Centers Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on expert center networks for rare
    diseases.
  format: xml
  id: orphanet.expertcentersnetworks
  name: Expert Centers Networks Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on diagnostic tests and clinical
    laboratories for rare diseases.
  format: xml
  id: orphanet.diagnostictests
  name: Diagnostic Tests and Laboratories Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on patient organizations dedicated
    to rare diseases.
  format: xml
  id: orphanet.patientorganizations
  name: Patient Organizations Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on patient organization networks
    for rare diseases.
  format: xml
  id: orphanet.patientorganizationsnetworks
  name: Patient Organizations Networks Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on national research projects focused
    on rare diseases.
  format: xml
  id: orphanet.researchprojects
  name: National Research Projects Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on multinational research project
    networks for rare diseases.
  format: xml
  id: orphanet.researchprojectsnetworks
  name: Multinational Research Projects Networks Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on national clinical trials for
    rare diseases.
  format: xml
  id: orphanet.clinicaltrials
  name: National Clinical Trials Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on multinational clinical trial
    networks for rare diseases.
  format: xml
  id: orphanet.clinicaltrialsnetworks
  name: Multinational Clinical Trials Networks Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on patient registries for rare diseases.
  format: xml
  id: orphanet.patientregistries
  name: Patient Registries Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on patient registry networks for
    rare diseases.
  format: xml
  id: orphanet.patientregistriesnetworks
  name: Patient Registries Networks Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on biobanks dedicated to rare diseases.
  format: xml
  id: orphanet.biobanks
  name: Biobanks Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on biobank networks for rare diseases.
  format: xml
  id: orphanet.biobanksnetworks
  name: Biobanks Networks Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: Product
  description: XML dataset containing information on orphan drugs for rare diseases,
    including substances with orphan designation and/or marketing authorization.
  format: xml
  id: orphanet.orphandrugs
  name: Orphan Drugs Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/expert-resources/
- category: ProgrammingInterface
  description: Contact point for API-mediated or request-mediated access to Orphanet
    scientific knowledge, ORPHAcodes, and expert resources data.
  format: http
  id: orphanet.orphadataapi
  is_public: true
  name: Orphadata API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphadata.com/contact/
  warnings:
  - The former Orphadata API landing-page URL returned 404 when checked on 2026-06-02;
    the registry points to the Orphadata contact page for access questions.
- category: DataModelProduct
  description: The Orphanet nomenclature pack provides ORPHAcodes (unique identifiers)
    for rare diseases, along with mappings to other terminologies, and is released
    annually in July.
  format: mixed
  id: orphanet.nomenclature
  name: Orphanet Nomenclature Pack
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.orphacode.org/pack-nomenclature/
- category: ProgrammingInterface
  description: API for accessing the Orphanet nomenclature pack data, allowing flexible
    implementation into various healthcare information systems.
  format: http
  id: orphanet.orphacode_api
  name: ORPHAcodes API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://api.orphacode.org/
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
- category: Product
  description: Disease association data integrated from OMIM, MalaCards, ClinVar,
    Orphanet, DisGeNET and other disease databases
  format: http
  id: genecards.disease.associations
  name: GeneCards Disease Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: genecards
  - relation_type: prov:hadPrimarySource
    source: malacards
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_url: https://www.genecards.org/
  warnings:
  - The site returns HTTP 403 to automated clients (2026-03-30 and 2026-11-24), so
    this URL has not been confirmed by an automated check.
- category: Product
  description: History file tracking changes to Orphanet term mappings to CUIs
  format: txt
  id: medgen.ordo-history
  name: ORDO CUI History
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: ordo
  product_file_size: 1131602
  product_url: https://ftp.ncbi.nlm.nih.gov/pub/medgen/ORDO_CUI_history.txt
- category: GraphicalInterface
  description: Main Raras portal for searching rare diseases, symptoms, genes, and
    patient communities
  format: http
  id: raras.portal
  name: Raras Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: raras
  - relation_type: prov:wasInformedBy
    source: mondo
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: orphanet
  - relation_type: prov:wasInformedBy
    source: icd10
  - relation_type: prov:wasInformedBy
    source: icd11
  - relation_type: prov:wasInformedBy
    source: wikidata
  - relation_type: prov:wasInformedBy
    source: clinvar
  product_url: https://raras.org/
- category: GraphicalInterface
  description: Rare disease encyclopedia for browsing disease families, disease records,
    and related knowledge graph content
  format: http
  id: raras.encyclopedia
  name: Raras Encyclopedia
  original_source:
  - relation_type: prov:hadPrimarySource
    source: raras
  - relation_type: prov:wasInformedBy
    source: mondo
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: orphanet
  - relation_type: prov:wasInformedBy
    source: icd10
  - relation_type: prov:wasInformedBy
    source: icd11
  - relation_type: prov:wasInformedBy
    source: wikidata
  - relation_type: prov:wasInformedBy
    source: clinvar
  product_url: https://raras.org/explorar
- category: GraphProduct
  description: The OREGANO knowledge graph dataset integrating drug, protein, gene,
    and disease information for drug repositioning.
  format: http
  id: oregano.graph
  name: OREGANO Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oregano
  product_url: https://gitub.u-bordeaux.fr/erias/oregano/-/tree/master/Data_OREGANO/Graphs
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: cmaup
  - relation_type: prov:wasDerivedFrom
    source: ctd
  - relation_type: prov:wasDerivedFrom
    source: drugbank
  - relation_type: prov:wasDerivedFrom
    source: go
  - relation_type: prov:wasDerivedFrom
    source: hp
  - relation_type: prov:wasDerivedFrom
    source: npass
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  - relation_type: prov:wasDerivedFrom
    source: pharmgkb
  - relation_type: prov:wasDerivedFrom
    source: reactome
  - relation_type: prov:wasDerivedFrom
    source: sider
  - relation_type: prov:wasDerivedFrom
    source: ttd
  - relation_type: prov:wasDerivedFrom
    source: umls
  - relation_type: prov:wasDerivedFrom
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: bio2rdf
- category: GraphicalInterface
  description: Web-based interface for browsing and querying rare disease annotations
    including phenotypes, symptoms, genes, and genotypes with tree-structured disease
    organization
  format: http
  id: eram.web
  name: eRAM Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: eram
  product_url: http://119.3.41.228/eram/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: umls
  - relation_type: prov:wasInformedBy
    source: doid
  - relation_type: prov:wasInformedBy
    source: mesh
  - relation_type: prov:wasInformedBy
    source: orphanet
  - relation_type: prov:wasInformedBy
    source: hp
  - relation_type: prov:wasInformedBy
    source: mp
- category: Product
  description: Downloadable data files containing rare disease annotations, phenotypes,
    symptoms, genes, and genotypes
  format: mixed
  id: eram.downloads
  name: eRAM Data Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: eram
  product_url: http://119.3.41.228/eram/download.php
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: umls
  - relation_type: prov:wasDerivedFrom
    source: doid
  - relation_type: prov:wasDerivedFrom
    source: mesh
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  - relation_type: prov:wasDerivedFrom
    source: hp
  - relation_type: prov:wasDerivedFrom
    source: mp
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
  description: Human-scoped, Neo4j-ready subgraph of the BioBTree knowledge graph,
    exported as a biolink-typed KGX graph (~47M nodes / ~151M edges, ~9.6 GB compressed
    across node and edge files in both TSV and JSON Lines, plus a manifest). A practical
    projection of the full graph for human-centric biomedical use. Sources without
    compatible redistribution terms are excluded (full OMIM data, CTD, PanelApp, miRDB,
    and the SpliceAI and AlphaMissense variant-prediction layers). Published on Zenodo.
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
  description: KGX nodes file for EBI Gene2Phenotype KG
  format: kgx-jsonl
  id: kg-ebi-gene2pheno.nodes.kgx
  name: EBI gene2pheno KGX nodes
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-ebi-gene2pheno
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_file_size: 62139
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/ebi_gene2phenotype/EBIgene2pheno_kgx_nodes.jsonl
- category: GraphProduct
  description: KGX edges file for EBI Gene2Phenotype KG
  format: kgx-jsonl
  id: kg-ebi-gene2pheno.edges.kgx
  name: EBI gene2pheno KGX edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-ebi-gene2pheno
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_file_size: 133106
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/ebi_gene2phenotype/EBIgene2pheno_kgx_edges.jsonl
- category: GraphProduct
  description: TRAPI edges file for EBI Gene2Phenotype KG
  format: trapi-jsonl
  id: kg-ebi-gene2pheno.edges.trapi
  name: EBI gene2pheno TRAPI edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-ebi-gene2pheno
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_file_size: 142045
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/ebi_gene2phenotype/EBIgene2pheno_trapi_edges.jsonl
- category: GraphProduct
  description: KGX Distribution of KG-IDG
  format: kgx
  id: kg-idg.graph
  name: KGX Distribution of KG-IDG
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-idg
  - relation_type: prov:hadPrimarySource
    source: atc
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: hpa
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ogms
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: tcrd
  product_url: https://kg-hub.berkeleybop.io/kg-idg/current/kg-idg.tar.gz
  warnings:
  - 'File was not able to be retrieved when checked on 2026-11-30: HTTP 404 error
    when accessing file'
  - 'File was not able to be retrieved when checked on 2026-07-01: HTTP 404 error.
    The kg-hub.berkeleybop.io host is being reorganized and KG-IDG downloads are pending
    relocation to a new home; no live download is currently available.'
  - 'File was not able to be retrieved when checked on 2026-12-03: HTTP 404 error
    when accessing file'
- category: GraphProduct
  description: KGX distribution of the SRI-Reference KG
  format: kgx
  id: sri-reference-kg.graph
  name: SRI-Reference KG (KGX distribution)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sri-reference-kg
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: clingen
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: dictybase
  - relation_type: prov:hadPrimarySource
    source: flybase
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: pombase
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: sgd
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: wormbase
  - relation_type: prov:hadPrimarySource
    source: xenbase
  - relation_type: prov:hadPrimarySource
    source: zfin
  - relation_type: prov:hadPrimarySource
    source: phenio
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: bspo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: ddanat
  - relation_type: prov:hadPrimarySource
    source: ddpheno
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: dpo
  - relation_type: prov:hadPrimarySource
    source: eco
  - relation_type: prov:hadPrimarySource
    source: emapa
  - relation_type: prov:hadPrimarySource
    source: fbbt
  - relation_type: prov:hadPrimarySource
    source: fbdv
  - relation_type: prov:hadPrimarySource
    source: foodon
  - relation_type: prov:hadPrimarySource
    source: fypo
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: hsapdv
  - relation_type: prov:hadPrimarySource
    source: maxo
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: mpath
  - relation_type: prov:hadPrimarySource
    source: nbo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: oba
  - relation_type: prov:hadPrimarySource
    source: ordo
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: so
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: upheno
  - relation_type: prov:hadPrimarySource
    source: wbbt
  - relation_type: prov:hadPrimarySource
    source: wbls
  - relation_type: prov:hadPrimarySource
    source: wbphenotype
  - relation_type: prov:hadPrimarySource
    source: xao
  - relation_type: prov:hadPrimarySource
    source: xpo
  - relation_type: prov:hadPrimarySource
    source: zfa
  - relation_type: prov:hadPrimarySource
    source: zfs
  - relation_type: prov:hadPrimarySource
    source: zp
  - relation_type: prov:hadPrimarySource
    source: icd10cm
  - relation_type: prov:hadPrimarySource
    source: icd11
  - relation_type: prov:hadPrimarySource
    source: decipher
  - relation_type: prov:hadPrimarySource
    source: mmrrc
  - relation_type: prov:hadPrimarySource
    source: cureid
  - relation_type: prov:hadPrimarySource
    source: phenopacket-store
  product_file_size: 230046094
  product_url: https://data.monarchinitiative.org/monarch-kg-dev/latest/monarch-kg.tar.gz
- category: GraphProduct
  description: Integrated rare-disease knowledge graph produced by the RD-Clust workflow,
    connecting rare diseases to genes, phenotypes, Gene Ontology terms, drugs/ligands,
    and pathway interactions. Distributed as the processed disease ontograph within
    the RD-Clust repository.
  format: http
  id: ncatsgardkg.graph
  name: NCATS GARD Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ncatsgardkg
  - relation_type: prov:hadPrimarySource
    source: gard
  product_url: https://github.com/ncats/RD-Clust/tree/main/data/processed
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: hp
  - relation_type: prov:wasInfluencedBy
    source: go
  - relation_type: prov:wasInfluencedBy
    source: mondo
  - relation_type: prov:wasInfluencedBy
    source: orphanet
  - relation_type: prov:wasInfluencedBy
    source: ncbigene
  - relation_type: prov:wasInfluencedBy
    source: pharos
  - relation_type: prov:wasInfluencedBy
    source: chembl
  - relation_type: prov:wasInfluencedBy
    source: chebi
  - relation_type: prov:wasInfluencedBy
    source: pubchem
  - relation_type: prov:wasInfluencedBy
    source: pathwaycommons
- category: Product
  compression: gzip
  description: Rich Release Format (RRF) file containing definitions and descriptions
    with gzip compression
  format: txt
  id: medgen.mgdef
  name: MGDEF (Definitions)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: ordo
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: ghr
  - relation_type: prov:hadPrimarySource
    source: medlineplus
  - relation_type: prov:hadPrimarySource
    source: clinpgx
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: genereviews
  product_file_size: 5305829
  product_url: https://ftp.ncbi.nlm.nih.gov/pub/medgen/MGDEF.RRF.gz
- category: MappingProduct
  compression: gzip
  description: Mappings between MedGen CUIs and external source identifiers with gzip
    compression
  format: txt
  id: medgen.id-mappings
  name: MedGen ID Mappings
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: gard
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_file_size: 5806282
  product_url: https://ftp.ncbi.nlm.nih.gov/pub/medgen/MedGenIDMappings.txt.gz
- category: Product
  description: CSV format data files directory with additional data exports
  format: csv
  id: medgen.csv
  name: CSV Data Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: clinpgx
  - relation_type: prov:hadPrimarySource
    source: gard
  - relation_type: prov:hadPrimarySource
    source: ghr
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: medlineplus
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: ordo
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: sty
  - relation_type: prov:hadPrimarySource
    source: umls
  product_url: https://ftp.ncbi.nlm.nih.gov/pub/medgen/csv/
- category: Product
  description: Babel compendia, one file per Biolink type (for example Gene, Protein,
    Disease, ChemicalEntity, SmallMolecule, AnatomicalEntity). Each line is a JSON
    object for one clique, listing its identifiers with labels, descriptions and taxa,
    plus the preferred name and information content. Files carry a .txt extension;
    the Gene and Protein files (about 17.8 GB and 46.7 GB) are also split into parts.
  format: json
  id: babel.compendia
  latest_version: 2026jul22
  name: Babel Compendia
  original_source:
  - relation_type: prov:hadPrimarySource
    source: babel
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: unii
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: fma
  - relation_type: prov:hadPrimarySource
    source: rhea
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: meddra
  - relation_type: prov:hadPrimarySource
    source: wormbase
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: zfin
  - relation_type: prov:hadPrimarySource
    source: flybase
  - relation_type: prov:hadPrimarySource
    source: smpdb
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: complexportal
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: dictybase
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: efo
  - relation_type: prov:hadPrimarySource
    source: emapa
  - relation_type: prov:hadPrimarySource
    source: sgd
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: cl
  product_url: https://stars.renci.org/var/babel_outputs/latest/compendia/
- category: Product
  compression: zip
  description: Academic branch of dbNSFP (v5.4a at time of curation, about 50 GB),
    a ZIP of gzipped, tab-delimited per-chromosome variant tables, the gene table,
    column descriptions and the search_dbNSFP Java program. Variant tables are also
    offered as a single tabix-indexed BGZF file per genome build (GRCh37, GRCh38)
    for Ensembl VEP and SnpSift. Includes all upstream scores that are free for academic
    use. Free for academic and non-commercial users after registration with an institutional
    email; download links are issued on request.
  format: tsv
  id: dbnsfp.academic
  license:
    id: https://creativecommons.org/licenses/by-nc-nd/4.0/
    label: CC BY-NC-ND 4.0
  name: dbNSFP Academic Branch
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbnsfp
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  - relation_type: prov:hadPrimarySource
    source: alphamissense
  - relation_type: prov:hadPrimarySource
    source: clingen
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: cpdb
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: gencc
  - relation_type: prov:hadPrimarySource
    source: gencode
  - relation_type: prov:hadPrimarySource
    source: gnomad
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hgnc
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
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: topmed
  - relation_type: prov:hadPrimarySource
    source: ucsc
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: zfin
  product_url: https://www.dbnsfp.org/download
- category: Product
  compression: zip
  description: Commercial branch of dbNSFP (v5.4c at time of curation), in the same
    format as the academic branch but excluding CADD, VEST, M-CAP, MutScore, PolyPhen-2,
    PrimateAI and RGC Million Exome data, whose authors require separate commercial
    licenses. Available to subscribers under a paid license from Genos Bioinformatics.
  format: tsv
  id: dbnsfp.commercial
  license:
    id: https://www.dbnsfp.org/license
    label: Commercial license (Genos Bioinformatics LLC)
  name: dbNSFP Commercial Branch
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbnsfp
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  - relation_type: prov:hadPrimarySource
    source: alphamissense
  - relation_type: prov:hadPrimarySource
    source: clingen
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: cpdb
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: gencc
  - relation_type: prov:hadPrimarySource
    source: gencode
  - relation_type: prov:hadPrimarySource
    source: gnomad
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hgnc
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
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: topmed
  - relation_type: prov:hadPrimarySource
    source: ucsc
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: zfin
  product_url: https://www.dbnsfp.org/license
- category: Product
  compression: zip
  description: Full export of the Directory's ERIC schema as a ZIP archive of CSV
    files, one per table (Biobanks, Collections, CollectionFacts, Studies, Networks,
    Persons and others).
  format: csv
  id: bbmri-eric-directory.csv
  name: BBMRI-ERIC Directory CSV Export
  original_source:
  - relation_type: prov:hadPrimarySource
    source: bbmri-eric-directory
  - relation_type: prov:wasInfluencedBy
    source: icd10
  - relation_type: prov:wasInfluencedBy
    source: orphanet
  product_file_size: 0
  product_url: https://directory.bbmri-eric.eu/ERIC/api/zip
- category: GraphProduct
  description: RDF export of the Directory's ERIC schema serialized as Turtle, generated
    by MOLGENIS EMX2 from the Directory tables.
  format: ttl
  id: bbmri-eric-directory.ttl
  name: BBMRI-ERIC Directory RDF Export
  original_source:
  - relation_type: prov:hadPrimarySource
    source: bbmri-eric-directory
  - relation_type: prov:wasInfluencedBy
    source: icd10
  - relation_type: prov:wasInfluencedBy
    source: orphanet
  product_file_size: 0
  product_url: https://directory.bbmri-eric.eu/ERIC/api/ttl
- category: Product
  description: Downloadable Enrichr gene set libraries (more than 200 libraries across
    transcription, pathways, ontologies, diseases/drugs, cell types, crowd-contributed,
    and legacy categories), each retrievable as a GMT-style tab-delimited text file
    via the geneSetLibrary endpoint (e.g. geneSetLibrary?mode=text&libraryName=KEGG_2021_Human).
    Libraries are compiled from external databases including GO, KEGG, Reactome, WikiPathways,
    MSigDB, ChEA/ENCODE, GTEx, ARCHS4, LINCS L1000, GEO, DisGeNET, OMIM, GWAS Catalog,
    HPO, MGI, CellMarker, and others.
  format: txt
  id: enrichr.libraries
  name: Enrichr Gene Set Libraries
  original_source:
  - relation_type: prov:hadPrimarySource
    source: enrichr
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: achilles
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: ccle
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: hubmap
  - relation_type: prov:hadPrimarySource
    source: bioplanet
  - relation_type: prov:hadPrimarySource
    source: bioplex
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  - relation_type: prov:hadPrimarySource
    source: chea
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: ucsc
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: ukbiobank
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: kinomescan
  - relation_type: prov:hadPrimarySource
    source: homologene
  - relation_type: prov:hadPrimarySource
    source: humancyc
  - relation_type: prov:hadPrimarySource
    source: biogps
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: impc
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: pfam
  - relation_type: prov:hadPrimarySource
    source: jaspar
  - relation_type: prov:hadPrimarySource
    source: compartments
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: tissues
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: pfocr
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: ncipidkg
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: sigcom-lincs
  - relation_type: prov:hadPrimarySource
    source: cmap
  - relation_type: prov:hadPrimarySource
    source: motrpac
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: proteomicsdb
  - relation_type: prov:hadPrimarySource
    source: open-tggates
  - relation_type: prov:hadPrimarySource
    source: trrust
  - relation_type: prov:hadPrimarySource
    source: mint
  - relation_type: prov:hadPrimarySource
    source: mirtarbase
  - relation_type: prov:hadPrimarySource
    source: corum
  - relation_type: prov:hadPrimarySource
    source: glygen
  - relation_type: prov:hadPrimarySource
    source: geneshot
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: biocarta
  product_url: https://maayanlab.cloud/Enrichr/#libraries
- category: GraphicalInterface
  description: PanelApp web site for browsing, searching and downloading gene panels,
    viewing gene, STR and region ratings and evidence, and submitting expert reviews.
  format: http
  id: panelapp.portal
  name: PanelApp Web Site
  original_source:
  - relation_type: prov:hadPrimarySource
    source: panelapp
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_url: https://panelapp.genomicsengland.co.uk/
- category: ProgrammingInterface
  description: Public REST API (JSON, paginated) for panels, genes, STRs, regions,
    panel versions and the panels signed off for the NHS Genomic Medicine Service
    (/api/v1/panels/signedoff/).
  format: http
  id: panelapp.api
  is_public: true
  name: PanelApp REST API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: panelapp
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_url: https://panelapp.genomicsengland.co.uk/api/docs/
- category: Product
  description: Excel (.xls) workbook of confident gene-body part associations, including
    both typical and non-typical manifestations, version 12. Four worksheets give
    binary gene by body part matrices for organs, systems, regions and germ layers;
    rows are keyed by gene symbol and NCBI Entrez Gene ID.
  id: geneorganizer.gene-bodypart.confident-all
  name: Gene ORGANizer gene-body part associations, confident (typical and non-typical)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 3828736
  product_url: https://geneorganizer.huji.ac.il/assets/Uploads/GeneORGANizer-Confident-all-v12.xls
- category: Product
  description: Excel (.xls) workbook of confident gene-body part associations restricted
    to typical manifestations, version 12. Four worksheets give binary gene by body
    part matrices for organs, systems, regions and germ layers; rows are keyed by
    gene symbol and NCBI Entrez Gene ID.
  id: geneorganizer.gene-bodypart.confident-typical
  name: Gene ORGANizer gene-body part associations, confident (typical)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 3824640
  product_url: https://geneorganizer.huji.ac.il/assets/Uploads/GeneORGANizer-Confident-typical-v12.xls
- category: Product
  description: Excel (.xls) workbook of tentative gene-body part associations (typical
    manifestations), a broader and less strictly curated set, version 12. Four worksheets
    give binary gene by body part matrices for organs, systems, regions and germ layers;
    rows are keyed by gene symbol and NCBI Entrez Gene ID.
  id: geneorganizer.gene-bodypart.tentative-typical
  name: Gene ORGANizer gene-body part associations, tentative (typical)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 7813120
  product_url: https://geneorganizer.huji.ac.il/assets/Uploads/GeneORGANizer-Tentative-typical-v12.xls
- category: Product
  compression: gzip
  description: Gzip-compressed CSV of gene-disease-phenotype-organ associations (version
    12-1), the cross tabulation behind the gene-body part tables. Columns give gene
    symbol, NCBI Entrez ID, organ, HPO phenotype term and ID, disease name and ID
    (OMIM, ORPHANET or UMLS CUIs via DisGeNET), curation type and source database.
  format: csv
  id: geneorganizer.gene-disease-phenotype.organs
  name: Gene ORGANizer gene-disease-phenotype-organ associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 7833813
  product_url: https://geneorganizer.huji.ac.il/assets/Uploads/diseases-organs.v12-1.csv.gz
- category: Product
  compression: gzip
  description: Gzip-compressed CSV of gene-disease-phenotype-system associations (version
    12-1), the cross tabulation behind the gene-body part tables. Columns give gene
    symbol, NCBI Entrez ID, system, HPO phenotype term and ID, disease name and ID
    (OMIM, ORPHANET or UMLS CUIs via DisGeNET), curation type and source database.
  format: csv
  id: geneorganizer.gene-disease-phenotype.systems
  name: Gene ORGANizer gene-disease-phenotype-system associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 4001844
  product_url: https://geneorganizer.huji.ac.il/assets/Uploads/diseases-systems.v12-1.csv.gz
- category: Product
  compression: gzip
  description: Gzip-compressed CSV of gene-disease-phenotype-region associations (version
    12-1), the cross tabulation behind the gene-body part tables. Columns give gene
    symbol, NCBI Entrez ID, region, HPO phenotype term and ID, disease name and ID
    (OMIM, ORPHANET or UMLS CUIs via DisGeNET), curation type and source database.
  format: csv
  id: geneorganizer.gene-disease-phenotype.regions
  name: Gene ORGANizer gene-disease-phenotype-region associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 3802562
  product_url: https://geneorganizer.huji.ac.il/assets/Uploads/diseases-regions.v12-1.csv.gz
- category: Product
  compression: gzip
  description: Gzip-compressed CSV of gene-disease-phenotype-germ layer associations
    (version 12-1), the cross tabulation behind the gene-body part tables. Columns
    give gene symbol, NCBI Entrez ID, germ layer, HPO phenotype term and ID, disease
    name and ID (OMIM, ORPHANET or UMLS CUIs via DisGeNET), curation type and source
    database.
  format: csv
  id: geneorganizer.gene-disease-phenotype.germlayers
  name: Gene ORGANizer gene-disease-phenotype-germ layer associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneorganizer
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 3743605
  product_url: https://geneorganizer.huji.ac.il/assets/Uploads/diseases-germlayers.v12-1.csv.gz
- category: Product
  description: Text descriptions of diseases, including clinical descriptors from
    sources such as Mayo Clinic and Orphanet. Version 2.1 on Harvard Dataverse.
  format: tsv
  id: primekg.disease-features
  latest_version: '2.1'
  name: PrimeKG Disease Features
  original_source:
  - relation_type: prov:hadPrimarySource
    source: primekg
  - relation_type: prov:hadPrimarySource
    source: orphanet
  product_file_size: 113534270
  product_url: https://dataverse.harvard.edu/api/access/datafile/6180618
publications:
- authors:
  - Pavan S
  - Rommel K
  - Mateo Marquina ME
  - Höhn S
  - Lanneau V
  - Rath A
  doi: 10.1371/journal.pone.0170365
  id: https://www.ncbi.nlm.nih.gov/pubmed/28099516
  journal: PLoS One
  preferred: true
  title: 'Clinical Practice Guidelines for Rare Diseases: The Orphanet Database'
  year: '2017'
repository: https://github.com/Orphanet
rrid: SCR_006628
semantic_farm_prefixes:
- orphanet.ordo
- orpha
taxon:
- NCBITaxon:9606
version: December 2025
---
# Orphanet

Orphanet is a unique resource gathering and improving knowledge on rare diseases to enhance diagnosis, care, and treatment of patients with rare diseases. It aims to provide high-quality information on rare diseases and ensure equal access to knowledge for all stakeholders.

## Overview

Established in France by INSERM (French National Institute for Health and Medical Research) in 1997, Orphanet has evolved into a European endeavor, gradually growing to a Consortium of 40 countries worldwide. The Orphanet database contains information on:

- 6,528+ rare diseases
- 4,512+ genes
- 8,722+ expert centers
- 36,595+ diagnostic tests
- 30,456+ professionals
These counts are historical context from earlier Orphanet summaries and may differ
from the current public portal.

## Key Resources

### Orphanet Rare Disease Ontology (ORDO)

ORDO is a structured vocabulary for rare diseases derived from the Orphanet database. It captures relationships between diseases, genes, and other relevant features, providing integrated, re-usable data for computational analysis. The ontology is maintained by Orphanet and follows OBO guidelines.

### ORPHAcodes - Orphanet Nomenclature

The Orphanet nomenclature is a multilingual, standardized, controlled medical terminology specific to rare diseases. Each clinical entity is associated with a unique numerical identifier (ORPHAcode), preferred term, synonyms, and definition. The nomenclature pack includes files for implementing ORPHAcodes in health information systems.

### Orphanet Scientific Knowledge Base

This comprehensive collection of datasets provides structured information about rare diseases, including:
- Disease alignments with other terminologies (ICD-10, ICD-11, OMIM, UMLS, MONDO, MeSH, MedDRA, GARD)
- Classifications of rare diseases
- Gene associations
- Clinical signs and symptoms
- Functional consequences
- Epidemiological data
- Natural history information

## Recognition

Orphadata Science (which includes ORDO and the scientific knowledge files) has been recognized as:
- An ELIXIR Core Data Resource
- A Global Core Biodata Resource
- An IRDiRC Recognized Resource

## Data Access

All Orphanet data resources are available under the Creative Commons Attribution 4.0 International (CC BY 4.0) license, making them freely accessible for research and implementation. Data are updated bi-annually in July and December; the current Orphadata Science pages checked during this curation listed December 2025 releases for the scientific knowledge files and ORDO 4.8.