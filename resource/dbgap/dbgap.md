---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.ncbi.nlm.nih.gov/gap/
  id: ncbi
  label: dbGaP Team, National Center for Biotechnology Information (NCBI)
creation_date: '2026-10-04T00:00:00Z'
description: The database of Genotypes and Phenotypes (dbGaP) is NCBI's archive for
  data and results from studies of the interaction of genotype and phenotype in humans,
  including genome-wide association studies, medical sequencing, molecular diagnostic
  assays and associations between genotype and non-clinical traits. Study descriptions,
  protocols, data dictionaries and summary-level variable statistics are public, while
  individual-level genotype and phenotype data are distributed through controlled
  access under data use limitations set by each study. When checked on 2026-10-04
  the public FTP site held study directories for 3,322 phs accessions.
domains:
- biomedical
- genomics
- genetic variation
- genome-wide association studies
- clinical
fairsharing_id: FAIRsharing.88v2k0
homepage_url: https://www.ncbi.nlm.nih.gov/gap/
id: dbgap
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://www.ncbi.nlm.nih.gov/home/about/policies/
  label: Public Domain (U.S. Government work; NCBI and NLM Data Usage Policies) for
    public metadata; individual-level data are controlled access
name: dbGaP
products:
- category: GraphicalInterface
  description: dbGaP web portal for searching and browsing studies, variables, datasets,
    documents and analyses, with study pages linking to public summaries and to the
    controlled-access request system.
  format: http
  id: dbgap.portal
  name: dbGaP Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://www.ncbi.nlm.nih.gov/gap/
- category: GraphicalInterface
  description: dbGaP Advanced Search interface for faceted searching of studies by
    study design, molecular data type, consent and other attributes.
  format: http
  id: dbgap.advanced-search
  name: dbGaP Advanced Search
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://www.ncbi.nlm.nih.gov/gap/advanced_search/
- category: Product
  description: Public FTP directory of released studies, one directory per phs accession
    and version, holding GapExchange study XML, data dictionaries, variable summaries,
    release notes, manifests and study documents. Individual-level data are not included.
  format: mixed
  id: dbgap.ftp
  name: dbGaP Public Study Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://ftp.ncbi.nlm.nih.gov/dbgap/studies/
- category: Product
  description: Public FTP directory of GWAS analysis results and summary statistics
    released through dbGaP.
  format: mixed
  id: dbgap.gwas-analysis
  name: dbGaP GWAS Analysis Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://ftp.ncbi.nlm.nih.gov/dbgap/gwas_analysis/
- category: ProgrammingInterface
  description: dbGaP Study Metadata (SSTR) API returning JSON summaries of a study
    version, including name, BioProject links and consent groups, for example /api/v1/study/phs000001.v3.p1/summary.
  format: http
  id: dbgap.sstr-api
  name: dbGaP Study Metadata API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://www.ncbi.nlm.nih.gov/gap/sstr/
- category: ProgrammingInterface
  description: dbGaP FHIR API exposing study, subject and phenotype metadata as HL7
    FHIR resources; open studies are public and controlled studies require authorization.
  format: http
  id: dbgap.fhir-api
  name: dbGaP FHIR API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://dbgap-api.ncbi.nlm.nih.gov/fhir/x1/metadata
  repository: https://github.com/ncbi/DbGaP-FHIR-API-Docs
- category: GraphicalInterface
  description: dbGaP Authorized Access system, where approved investigators submit
    data access requests and download controlled-access individual-level data. Requires
    an eRA Commons or NIH login.
  format: http
  id: dbgap.authorized-access
  name: dbGaP Authorized Access
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://dbgap.ncbi.nlm.nih.gov/aa/wga.cgi?page=login
- category: DocumentationProduct
  description: dbGaP Study Submission Guide describing submission, data dictionaries,
    consent and file formats.
  format: http
  id: dbgap.submission-guide
  name: dbGaP Study Submission Guide
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbgap
  product_url: https://www.ncbi.nlm.nih.gov/gap/docs/submissionguide/
- category: Product
  description: Individual-level genotype and phenotype data available through dbGaP
  format: vcf
  id: gtex.dbgap-data
  name: GTEx dbGaP Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gtex
  product_url: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs000424
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: dbgap
- category: GraphicalInterface
  description: Web portal for searching and browsing integrated omics dataset metadata
    across repositories.
  format: http
  id: omicsdi.portal
  name: OmicsDI Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omicsdi
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: arrayexpress
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: ena
  - relation_type: prov:hadPrimarySource
    source: biostudies
  - relation_type: prov:hadPrimarySource
    source: massive
  - relation_type: prov:hadPrimarySource
    source: gnps
  - relation_type: prov:hadPrimarySource
    source: mw
  - relation_type: prov:hadPrimarySource
    source: paxdb
  - relation_type: prov:hadPrimarySource
    source: lincs
  - relation_type: prov:hadPrimarySource
    source: metabolights
  - relation_type: prov:hadPrimarySource
    source: ega
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: peptideatlas
  - relation_type: prov:hadPrimarySource
    source: biomodels
  - relation_type: prov:hadPrimarySource
    source: pride
  - relation_type: prov:hadPrimarySource
    source: iprox
  - relation_type: prov:hadPrimarySource
    source: fairdomhub
  - relation_type: prov:hadPrimarySource
    source: eva
  - relation_type: prov:hadPrimarySource
    source: node-omics
  - relation_type: prov:hadPrimarySource
    source: jpost
  - relation_type: prov:hadPrimarySource
    source: gpmdb
  - relation_type: prov:hadPrimarySource
    source: cellcollective
  - relation_type: prov:hadPrimarySource
    source: ecrin-mdr
  - relation_type: prov:hadPrimarySource
    source: panorama-public
  - relation_type: prov:hadPrimarySource
    source: physiome-model-repository
  - relation_type: prov:hadPrimarySource
    source: proteomexchange
  product_url: https://www.omicsdi.org/
- category: ProgrammingInterface
  connection_url: https://www.omicsdi.org/ws
  description: Swagger-documented web service for programmatic querying of OmicsDI
    dataset metadata.
  format: http
  id: omicsdi.api
  is_public: true
  name: OmicsDI API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omicsdi
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: arrayexpress
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: ena
  - relation_type: prov:hadPrimarySource
    source: biostudies
  - relation_type: prov:hadPrimarySource
    source: massive
  - relation_type: prov:hadPrimarySource
    source: gnps
  - relation_type: prov:hadPrimarySource
    source: mw
  - relation_type: prov:hadPrimarySource
    source: paxdb
  - relation_type: prov:hadPrimarySource
    source: lincs
  - relation_type: prov:hadPrimarySource
    source: metabolights
  - relation_type: prov:hadPrimarySource
    source: ega
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: peptideatlas
  - relation_type: prov:hadPrimarySource
    source: biomodels
  - relation_type: prov:hadPrimarySource
    source: pride
  - relation_type: prov:hadPrimarySource
    source: iprox
  - relation_type: prov:hadPrimarySource
    source: fairdomhub
  - relation_type: prov:hadPrimarySource
    source: eva
  - relation_type: prov:hadPrimarySource
    source: node-omics
  - relation_type: prov:hadPrimarySource
    source: jpost
  - relation_type: prov:hadPrimarySource
    source: gpmdb
  - relation_type: prov:hadPrimarySource
    source: cellcollective
  - relation_type: prov:hadPrimarySource
    source: ecrin-mdr
  - relation_type: prov:hadPrimarySource
    source: panorama-public
  - relation_type: prov:hadPrimarySource
    source: physiome-model-repository
  - relation_type: prov:hadPrimarySource
    source: proteomexchange
  product_url: https://www.omicsdi.org/ws/swagger-ui/index.html
- category: GraphicalInterface
  description: BDC PIC-SURE (Patient Information Commons Standard Unification of Research
    Elements) web interface for searching, filtering and exporting harmonized clinical
    and genomic variables across hosted studies. Open-access studies (such as 1000
    Genomes and BioLINCC training data) need no authorization; authorized access to
    controlled studies requires an approved dbGaP data access request.
  format: http
  id: biodata-catalyst.picsure
  name: BDC PIC-SURE
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biodata-catalyst
  - relation_type: prov:hadPrimarySource
    source: topmed
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  product_url: https://picsure.biodatacatalyst.nhlbi.nih.gov/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: dbgap
- category: ProgrammingInterface
  description: PIC-SURE REST API for programmatic query and export of BDC study variables,
    used through the PicSureClient and PicSureBdcAdapter Python packages (and an R
    client) with a personal access token from the PIC-SURE interface.
  format: http
  id: biodata-catalyst.picsure-api
  is_public: false
  name: BDC PIC-SURE API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biodata-catalyst
  - relation_type: prov:hadPrimarySource
    source: topmed
  product_url: https://picsure.biodatacatalyst.nhlbi.nih.gov/picsure/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: dbgap
  warnings:
  - API endpoint returned HTTP 401 Unauthorized for anonymous requests when checked
    on 2026-10-05; a PIC-SURE access token is required.
- category: GraphicalInterface
  description: BDC Gen3 data commons for browsing study metadata, checking authorized
    data access and exporting controlled-access TOPMed and other NHLBI study files
    to the analysis workspaces.
  format: http
  id: biodata-catalyst.gen3
  name: BDC Gen3 Data Commons
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biodata-catalyst
  - relation_type: prov:hadPrimarySource
    source: topmed
  product_url: https://gen3.biodatacatalyst.nhlbi.nih.gov/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: dbgap
- category: GraphicalInterface
  description: Cloud analysis workspaces available within BDC, the Seven Bridges BDC
    platform (https://platform.sb.biodatacatalyst.nhlbi.nih.gov/) and BDC Terra, where
    authorized users run workflows, notebooks and genomic tools on hosted data. Both
    require login.
  format: http
  id: biodata-catalyst.analysis-platforms
  name: BDC Analysis Platforms (Terra and Seven Bridges)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biodata-catalyst
  - relation_type: prov:hadPrimarySource
    source: topmed
  product_url: https://terra.biodatacatalyst.nhlbi.nih.gov/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: dbgap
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
- category: ProgrammingInterface
  connection_url: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  description: Entrez Programming Utilities (E-utilities), a set of server-side programs
    (EInfo, ESearch, ESummary, EFetch, ELink, EPost, EGQuery, ESpell, ECitMatch) with
    a fixed URL syntax for searching, linking and retrieving records from the 38 Entrez
    databases. Results are returned as XML, with JSON available for several utilities.
  format: mixed
  id: entrez.eutils
  name: Entrez E-utilities
  original_source:
  - relation_type: prov:hadPrimarySource
    source: entrez
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: gtr
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:hadPrimarySource
    source: cdd
  - relation_type: prov:hadPrimarySource
    source: genbank
  - relation_type: prov:hadPrimarySource
    source: ncbi-protein
  - relation_type: prov:hadPrimarySource
    source: bioproject
  - relation_type: prov:hadPrimarySource
    source: biosample
  product_url: https://www.ncbi.nlm.nih.gov/books/NBK25501/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: ncbigene
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
- category: GraphicalInterface
  description: NCBI global cross-database search page, which runs a single query against
    all Entrez databases and reports hit counts per database.
  format: http
  id: entrez.web
  name: Entrez Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: entrez
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: gtr
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:hadPrimarySource
    source: cdd
  - relation_type: prov:hadPrimarySource
    source: genbank
  - relation_type: prov:hadPrimarySource
    source: ncbi-protein
  - relation_type: prov:hadPrimarySource
    source: bioproject
  - relation_type: prov:hadPrimarySource
    source: biosample
  product_url: https://www.ncbi.nlm.nih.gov/search/
- category: ProgrammingInterface
  description: Entrez Direct (EDirect) command-line tools for Unix systems that wrap
    the E-utilities (esearch, efetch, elink, efilter, xtract and others) for pipeline
    access to Entrez databases.
  format: mixed
  id: entrez.edirect
  name: Entrez Direct (EDirect)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: entrez
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: gtr
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:hadPrimarySource
    source: cdd
  - relation_type: prov:hadPrimarySource
    source: genbank
  - relation_type: prov:hadPrimarySource
    source: ncbi-protein
  - relation_type: prov:hadPrimarySource
    source: bioproject
  - relation_type: prov:hadPrimarySource
    source: biosample
  product_url: https://www.ncbi.nlm.nih.gov/books/NBK179288/
  repository: https://github.com/ncbi/entrez-direct
publications:
- authors:
  - Matthew D Mailman
  - Michael Feolo
  - Yumi Jin
  - Masato Kimura
  - Kimberly Tryka
  - Rinat Bagoutdinov
  - Luning Hao
  - Anne Kiang
  - Justin Paschall
  - Lon Phan
  - Natalia Popova
  - Stephanie Pretel
  - Lora Ziyabari
  - Moira Lee
  - Yu Shao
  - Zhen Y Wang
  - Karl Sirotkin
  - Minghong Ward
  - Michael Kholodov
  - Kerry Zbicz
  - Jeffrey Beck
  - Michael Kimelman
  - Sergey Shevelev
  - Don Preuss
  - Eugene Yaschenko
  - Alan Graeff
  - James Ostell
  - Stephen T Sherry
  doi: 10.1038/ng1007-1181
  id: doi:10.1038/ng1007-1181
  journal: Nature Genetics
  preferred: true
  title: The NCBI dbGaP database of genotypes and phenotypes
  year: '2007'
- authors:
  - Kimberly A. Tryka
  - Luning Hao
  - Anne Sturcke
  - Yumi Jin
  - Zhen Y. Wang
  - Lora Ziyabari
  - Moira Lee
  - Natalia Popova
  - Nataliya Sharopova
  - Masato Kimura
  - Michael Feolo
  doi: 10.1093/nar/gkt1211
  id: doi:10.1093/nar/gkt1211
  journal: Nucleic Acids Research
  title: 'NCBI’s Database of Genotypes and Phenotypes: dbGaP'
  year: '2014'
rrid: SCR_002709
semantic_farm_prefixes:
- dbgap
synonyms:
- database of Genotypes and Phenotypes
- NCBI dbGaP
taxon:
- NCBITaxon:9606
---
# dbGaP

The database of Genotypes and Phenotypes (dbGaP) was developed by NCBI to archive and distribute the data and results of studies that investigate the interaction of genotype and phenotype in humans. It holds genome-wide association studies, medical sequencing and clinical studies, and molecular data from programs such as GTEx, TOPMed and Kids First.

## Access Tiers

- **Public**: study descriptions, protocols, questionnaires, data dictionaries, variable summaries and some GWAS analysis results. These are browsable on the portal and downloadable from the public FTP site.
- **Controlled access**: de-identified individual-level genotypes and phenotypes. Investigators apply through dbGaP Authorized Access, and each request is reviewed by a Data Access Committee against the study's consent groups and data use limitations.

## Accessions

Studies have `phs` accessions with version and participant set (for example `phs000001.v3.p1`). Datasets, variables, documents and analyses have `pht`, `phv`, `phd` and `pha` accessions.

## Programmatic Access

The Study Metadata (SSTR) API returns JSON study summaries, and the dbGaP FHIR API exposes study and phenotype metadata as FHIR resources. The public FTP site mirrors released study metadata by accession.