---
activity_status: active
category: DataSource
contacts:
  - category: Organization
    contact_details:
      - contact_type: email
        value: info@ebi.ac.uk
      - contact_type: url
        value: https://www.ebi.ac.uk/ena/browser/support
    label: EMBL-EBI European Nucleotide Archive
creation_date: '2025-09-09T00:00:00Z'
description: The European Nucleotide Archive (ENA) is a comprehensive database providing free and open access to nucleotide sequence data, functional genomics data, and associated metadata. It is operated by EMBL-EBI and serves as an ELIXIR Core Data Resource and a Global Core Biodata Resource.
domains:
  - genomics
homepage_url: https://www.ebi.ac.uk/ena/browser/home
id: ena
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: European Nucleotide Archive (ENA)
products:
  - category: GraphicalInterface
    description: Web portal for searching, browsing, and viewing nucleotide sequence data and metadata.
    format: http
    id: ena.browser
    name: ENA Browser
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ena
    product_url: https://www.ebi.ac.uk/ena/browser/home
  - category: ProgrammingInterface
    description: REST API for programmatic access to ENA data, including sequence retrieval and metadata queries.
    format: http
    id: ena.api
    name: ENA REST API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ena
    product_url: https://www.ebi.ac.uk/ena/browser/api
  - category: Product
    description: FTP archive with nucleotide sequences, assemblies, and associated data files.
    format: http
    id: ena.ftp
    name: ENA FTP Archive
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ena
    product_url: ftp://ftp.ebi.ac.uk/pub/databases/ena
    warnings:
      - File was not able to be retrieved when checked on 2025-11-26_ Error connecting to URL_ No connection adapters were found for 'ftp_//ftp.ebi.ac.uk/pub/databases/ena'
  - category: GraphicalInterface
    description: Interface for setting up and managing pre-release and public Data Hubs for pathogen and other sequence data.
    format: http
    id: ena.datahubs
    name: ENA Data Hubs Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ena
    product_url: https://www.ebi.ac.uk/ena/browser/data-hubs
  - category: DocumentationProduct
    description: Documentation and help resources for ENA, including submission guidelines and API documentation.
    format: http
    id: ena.docs
    name: ENA Documentation
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ena
    product_url: https://www.ebi.ac.uk/ena/browser/support
  - category: DocumentationProduct
    description: Training resources for ENA users, including tutorials and webinars.
    format: http
    id: ena.training
    name: ENA Training
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ena
    product_url: https://www.ebi.ac.uk/training/services/ena
  - category: GraphicalInterface
    description: Web portal for searching and browsing ncRNA sequences, structures, and annotations
    format: http
    id: rnacentral.portal
    name: RNAcentral Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://rnacentral.org/
  - category: ProgrammingInterface
    description: REST API for programmatic access to RNAcentral data
    format: http
    id: rnacentral.api
    name: RNAcentral REST API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://rnacentral.org/api
  - category: Product
    description: FTP archive with current and archived release files (sequences and annotations)
    format: http
    id: rnacentral.ftp
    name: RNAcentral FTP Archive
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://ftp.ebi.ac.uk/pub/databases/RNAcentral
  - category: DataModelProduct
    description: Public PostgreSQL database for direct SQL access to RNAcentral data
    format: postgres
    id: rnacentral.public-db
    name: RNAcentral Public Postgres Database
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://rnacentral.org/help/public-database
  - category: GraphicalInterface
    description: Web-based interface for searching and browsing comprehensive gene-centric information integrating data from over 200 sources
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
  - category: ProgrammingInterface
    connection_url: http://togows.org/
    description: REST API for retrieving entries, or individual fields of entries, from UniProt, ENA, DDBJ, NCBI Nucleotide, NCBI Gene, dbSNP, PubMed, PDB and KEGG (entry endpoint), and for searching UniProt, ENA, NCBI Nucleotide, dbSNP, PubMed, OMIM and PDB (search endpoint), with JSON, Turtle, XML, GFF or FASTA output.
    format: http
    id: togows.rest-api
    is_public: true
    name: TogoWS REST API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: togows
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: dbsnp
      - relation_type: prov:hadPrimarySource
        source: pubmed
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: ddbj
    product_url: http://togows.org/help/
    warnings:
      - On 2026-10-03 PDB entry retrieval returned empty results, PDB search returned HTTP 500 and dbSNP entry retrieval returned HTTP 404; the other databases tested (UniProt, ENA, DDBJ, NCBI Nucleotide, NCBI Gene, PubMed, KEGG, OMIM search) responded normally.
  - category: GraphicalInterface
    description: Web portal for searching and browsing integrated omics dataset metadata across repositories.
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
    description: Swagger-documented web service for programmatic querying of OmicsDI dataset metadata.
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
    description: CNGBdb web portal for searching CNSA records and the integrated literature, gene, protein, sequence, organism, variation and other sub-databases, which include data from NCBI and EBI.
    format: http
    id: cngbdb.portal
    name: CNGBdb Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: cngbdb
      - relation_type: prov:wasDerivedFrom
        source: ncbi
      - relation_type: prov:wasDerivedFrom
        source: ena
    product_url: https://db.cngb.org/
  - category: GraphicalInterface
    description: Search interface for metadata across DDBJ, DRA, BioProject, BioSample and JGA (study, dataset and policy records), with entry pages linking related records.
    format: http
    id: ddbj.search
    name: DDBJ Search
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ddbj
      - relation_type: prov:wasInfluencedBy
        source: ena
      - relation_type: prov:wasInfluencedBy
        source: ncbi
    product_url: https://ddbj.nig.ac.jp/search
  - category: ProgrammingInterface
    connection_url: https://getentry.ddbj.nig.ac.jp/getentry/
    description: getentry, a web service and URL-based API for retrieving INSDC nucleotide entries, translated protein entries and related records by accession number, in flat file, FASTA and other formats.
    format: http
    id: ddbj.getentry
    is_public: true
    name: DDBJ getentry
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ddbj
      - relation_type: prov:wasInfluencedBy
        source: ena
      - relation_type: prov:wasInfluencedBy
        source: ncbi
    product_url: https://getentry.ddbj.nig.ac.jp/top-e.html
  - category: GraphicalInterface
    description: ARSA (All-round Retrieval of Sequence and Annotation), a keyword and field search over INSDC nucleotide sequence records held at DDBJ.
    format: http
    id: ddbj.arsa
    name: DDBJ ARSA
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ddbj
      - relation_type: prov:wasInfluencedBy
        source: ena
      - relation_type: prov:wasInfluencedBy
        source: ncbi
    product_url: https://ddbj.nig.ac.jp/arsa/
  - category: Product
    compression: gzip
    description: Release flat files of the DDBJ nucleotide sequence database (division files such as ddbjbct*.seq.gz, accession indexes and file lists for release 143 at time of curation), plus TLS, TSA and WGS file lists.
    format: mixed
    id: ddbj.release
    name: DDBJ Release Files
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ddbj
      - relation_type: prov:wasInfluencedBy
        source: ena
      - relation_type: prov:wasInfluencedBy
        source: ncbi
    product_url: https://ddbj.nig.ac.jp/public/ddbj_database/ddbj/
  - category: Product
    description: DDBJ Sequence Read Archive (DRA) download area with FASTQ, SRA and SRA Lite files and run metadata for high-throughput sequencing submissions, exchanged with NCBI SRA and ENA.
    format: mixed
    id: ddbj.dra
    name: DDBJ Sequence Read Archive (DRA)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ddbj
      - relation_type: prov:wasInfluencedBy
        source: sra
      - relation_type: prov:wasInfluencedBy
        source: ena
    product_url: https://ddbj.nig.ac.jp/public/ddbj_database/dra/
  - category: MappingProduct
    compression: gzip
    description: Tab-delimited table mapping UniProtKB accessions to identifiers in other databases, including Entrez Gene, RefSeq, PDB, Pfam, GO, PIRSF, UniRef, UniParc, NCBI Taxonomy, OMIM, Ensembl, PubMed, and EMBL/GenBank/DDBJ. The file is dated 2024-05-29.
    format: tsv
    id: pir.idmapping
    name: PIR ID Mapping Table
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pir
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: pirsf
      - relation_type: prov:hadPrimarySource
        source: uniref
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: pubmed
      - relation_type: prov:hadPrimarySource
        source: ena
    product_file_size: 12465900679
    product_url: ftp://ftp.proteininformationresource.org/databases/idmapping/idmapping.tb.gz
publications:
  - authors:
      - Burgin J
      - Ahamed A
      - Cummins C
      - Devraj R
      - Gueye K
      - Gupta D
      - Gupta V
      - Haseeb M
      - Ihsan M
      - Ivanov E
      - Jayathilaka S
      - Balavenkataraman Kadhirvelu V
      - Kumar M
      - Lathi A
      - Leinonen R
      - Mansurova M
      - McKinnon J
      - O'Cathail C
      - Paupério J
      - Pesant S
      - Rahman N
      - Rinck G
      - Selvakumar S
      - Suman S
      - Vijayaraja S
      - Waheed Z
      - Woollard P
      - Yuan D
      - Zyoud A
      - Burdett T
      - Cochrane G
    doi: 10.1093/nar/gkac1051
    id: https://www.ncbi.nlm.nih.gov/pubmed/36399492
    journal: Nucleic Acids Res
    preferred: true
    title: The European Nucleotide Archive in 2022
    year: '2023'
semantic_farm_prefixes:
  - ena.embl
---

# European Nucleotide Archive (ENA)

The European Nucleotide Archive (ENA) is a comprehensive database providing free and open access to nucleotide sequence data, functional genomics data, and associated metadata. It is operated by EMBL-EBI and serves as an ELIXIR Core Data Resource and a Global Core Biodata Resource. For more information, visit the [ENA Browser](https://www.ebi.ac.uk/ena/browser/home) or see the [documentation](https://www.ebi.ac.uk/ena/browser/support).
