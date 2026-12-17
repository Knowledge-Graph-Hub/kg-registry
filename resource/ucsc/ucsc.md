---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: genome@soe.ucsc.edu
  - contact_type: url
    value: https://genome.ucsc.edu/contacts.html
  label: UCSC Genome Browser Group
creation_date: '2026-06-17T00:00:00Z'
description: The UCSC Genome Browser is a web-based tool and data resource providing
  access to reference genome assemblies and an extensive collection of aligned annotation
  tracks for human and many other organisms. It supports interactive visualization,
  bulk data download, and programmatic access to genomic annotations.
domains:
- genomics
homepage_url: https://genome.ucsc.edu/
id: ucsc
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://genome.ucsc.edu/conditions.html
  label: Data free for any use, with restrictions on some genomes and tracks; browser
    software free for non-commercial use, commercial installation requires a license
name: UCSC Genome Browser
products:
- category: GraphicalInterface
  description: Interactive web browser for viewing reference genomes and annotation
    tracks.
  format: http
  id: ucsc.browser
  is_public: true
  name: UCSC Genome Browser
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://genome.ucsc.edu/
- category: GraphicalInterface
  description: Tool for extracting and downloading subsets of annotation track data.
  format: http
  id: ucsc.tablebrowser
  is_public: true
  name: UCSC Table Browser
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://genome.ucsc.edu/cgi-bin/hgTables
- category: Product
  description: Bulk downloads of genome assemblies and annotation tracks.
  format: mixed
  id: ucsc.downloads
  name: UCSC Genome Browser Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://hgdownload.soe.ucsc.edu/downloads.html
- category: ProgrammingInterface
  description: REST API for programmatic access to genome assemblies and annotation
    tracks.
  format: http
  id: ucsc.api
  is_public: true
  name: UCSC Genome Browser REST API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://api.genome.ucsc.edu/
- category: Product
  description: Genome assembly hubs for NCBI GenBank and RefSeq assemblies, browsable
    and downloadable by clade. The index listed 55,572 assembly hubs on 2026-12-16.
  format: http
  id: ucsc.genark
  name: GenArk Genome Archive
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://hgdownload.soe.ucsc.edu/hubs/
- category: Product
  description: Text list of all GenArk genome assembly hubs.
  format: txt
  id: ucsc.genark-list
  name: GenArk Assembly Hub List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_file_size: 6128407
  product_url: https://hgdownload.soe.ucsc.edu/hubs/UCSC_GI.assemblyHubList.txt
- category: ProgrammingInterface
  description: Public MySQL server for querying the annotation databases. The product
    URL is the page with connection details.
  format: http
  id: ucsc.mysql
  is_public: true
  name: UCSC Public MySQL Server
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://genome.ucsc.edu/goldenPath/help/mysql.html
- category: GraphicalInterface
  description: Web tool for converting genome coordinates and annotations between
    assemblies.
  format: http
  id: ucsc.liftover
  name: UCSC LiftOver
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://genome.ucsc.edu/cgi-bin/hgLiftOver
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
- category: ProgrammingInterface
  connection_url: http://togows.org/api/ucsc
  description: REST API over the public UCSC Genome Browser MySQL databases, for listing
    genome assemblies, tables and columns, querying table rows by column values, and
    retrieving genomic sequence ranges.
  format: http
  id: togows.ucsc-api
  is_public: true
  name: TogoWS UCSC API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: togows
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: http://togows.org/help/
- category: ProgrammingInterface
  description: MyGene.info REST API (v3) for gene query and annotation retrieval by
    Entrez or Ensembl gene id, with batch POST queries and field filtering. Returns
    JSON documents merged from the integrated sources.
  format: http
  id: mygene.api
  infores_id: mygene-info
  name: MyGene.info API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mygene
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pir
  - relation_type: prov:hadPrimarySource
    source: homologene
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: cpdb
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: clingen
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: unii
  - relation_type: prov:hadPrimarySource
    source: ucsc
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  - relation_type: prov:hadPrimarySource
    source: wikipedia
  product_url: https://mygene.info/v3/api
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
  compression: gzip
  description: CADD v1.7 precomputed raw and PHRED-scaled scores for all possible
    single nucleotide variants in the GRCh38 human reference genome, tab-separated
    and bgzip-compressed with a tabix index. A larger version including all annotations
    is also offered.
  format: tsv
  id: cadd.snvs.grch38
  name: CADD v1.7 Whole-Genome SNV Scores (GRCh38)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cadd
  - relation_type: prov:wasInfluencedBy
    source: ensembl
  - relation_type: prov:wasInfluencedBy
    source: ucsc
  - relation_type: prov:wasInfluencedBy
    source: encode
  product_file_size: 87473403655
  product_url: https://krishna.gs.washington.edu/download/CADD/v1.7/GRCh38/whole_genome_SNVs.tsv.gz
- category: Product
  compression: gzip
  description: CADD v1.7 precomputed raw and PHRED-scaled scores for all possible
    single nucleotide variants in the GRCh37 human reference genome, tab-separated
    and bgzip-compressed with a tabix index.
  format: tsv
  id: cadd.snvs.grch37
  name: CADD v1.7 Whole-Genome SNV Scores (GRCh37)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cadd
  - relation_type: prov:wasInfluencedBy
    source: ensembl
  - relation_type: prov:wasInfluencedBy
    source: ucsc
  - relation_type: prov:wasInfluencedBy
    source: encode
  product_file_size: 85228947819
  product_url: https://krishna.gs.washington.edu/download/CADD/v1.7/GRCh37/whole_genome_SNVs.tsv.gz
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
- category: DocumentationProduct
  description: GENCODE documentation on data access, file formats, tags, and biotypes,
    including links to Ensembl and UCSC Genome Browser views and track hubs for GENCODE
    annotation.
  format: http
  id: gencode.docs
  name: GENCODE Data Access Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gencode
  - relation_type: prov:wasInformedBy
    source: ensembl
  - relation_type: prov:wasInformedBy
    source: ucsc
  product_url: https://www.gencodegenes.org/pages/data_access.html
- category: GraphicalInterface
  description: Multi-assembly UCSC Genome Browser track hub for GPN-Star scores, hosted
    in the Hugging Face scores dataset and showing per-base logo and log-likelihood
    ratio tracks for the eight GPN-Star score sets.
  format: http
  id: gpn-star.ucsc-hub
  license:
    id: https://www.apache.org/licenses/LICENSE-2.0
    label: Apache 2.0
  name: GPN-Star UCSC Track Hub
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gpn-star
  - relation_type: prov:wasInfluencedBy
    source: ucsc
  product_url: https://genome.ucsc.edu/cgi-bin/hgTracks?hubUrl=https%3A%2F%2Fhuggingface.co%2Fdatasets%2Fsonglab%2Fgpn-star-scores%2Fresolve%2Fmain%2Fucsc%2Fhub.txt
- category: Product
  compression: targz
  description: Per-genome tRNAscan-SE result archive for the human GRCh38/hg38 assembly,
    downloaded from the genome's GtRNAdb page. It contains detailed and high-confidence
    tRNAscan-SE output (.out) and secondary structure (.ss) files, a BED file of tRNA
    gene coordinates, FASTA files of genomic, mature and filtered tRNA sequences,
    and a tRNA name map. Equivalent archives are linked from each genome page in GtRNAdb.
  format: mixed
  id: gtrnadb.hg38_trnascan_results
  name: GtRNAdb Human (hg38) tRNAscan-SE Results
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gtrnadb
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_file_size: 128829
  product_url: https://gtrnadb.org/genomes/eukaryota/Hsapi38/hg38-tRNAs.tar.gz
  secondary_source:
  - relation_type: prov:used
    source: trnascan-se
- category: GraphicalInterface
  description: Archived snapshot of the NFIRegulomeDB gene search interface in the
    Internet Archive Wayback Machine, preserved because the original site is defunct.
    The interface found genes regulated by selected transcription factor families
    or retrieved annotated control regions by gene name.
  format: http
  id: nfiregulomedb.portal
  name: NFIRegulomeDB web interface (Wayback Machine archive)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nfiregulomedb
  - relation_type: prov:hadPrimarySource
    source: ucsc
  product_url: https://web.archive.org/web/20150321060046/http://nfiregulome.ccr.buffalo.edu/basicquery1.0.php
  warnings:
  - The original nfiregulome.ccr.buffalo.edu site is no longer reachable; this product
    points to an Internet Archive Wayback Machine snapshot.
- category: GraphicalInterface
  description: Former integration with UCSC Genome Browser for genomic context visualization
  format: http
  id: lncrnadb.ucsc-integration
  name: UCSC Genome Browser Integration
  original_source:
  - relation_type: prov:hadPrimarySource
    source: lncrnadb
  secondary_source:
  - relation_type: prov:used
    source: ucsc
  warnings:
  - The lncRNAdb address now leads to an unrelated website. It was checked on 2026-12-16.
publications:
- authors:
  - Jonathan Casper
  - Matthew L Speir
  - Brian J Raney
  - Gerardo Perez
  - Luis R Nassar
  - Christopher M Lee
  - Angie S Hinrichs
  - Jairo Navarro Gonzalez
  - Clay Fischer
  - Mark Diekhans
  - Hiram Clawson
  - Anna Benet-Pages
  - Galt P Barber
  - Charles J Vaske
  - Marijke J van Baren
  - Karen Wang
  - Yesenia Joanna Puga Rodriguez
  - Jaidan Ashlyn Jenkins-Kiefer
  - Megna Chalamala
  - David Haussler
  - William James Kent
  - Maximilian Haeussler
  doi: 10.1093/nar/gkaf1250
  id: doi:10.1093/nar/gkaf1250
  journal: Nucleic Acids Research
  preferred: true
  title: 'The UCSC Genome Browser database: 2026 update'
  year: '2026'
- authors:
  - W. James Kent
  - Charles W. Sugnet
  - Terrence S. Furey
  - Krishna M. Roskin
  - Tom H. Pringle
  - Alan M. Zahler
  - David Haussler
  doi: 10.1101/gr.229102
  id: https://doi.org/10.1101/gr.229102
  journal: Genome Research
  title: The human genome browser at UCSC
  year: '2002'
- authors:
  - Hiram Clawson
  - Brian T. Lee
  - Brian J. Raney
  - Galt P. Barber
  - Jonathan Casper
  - Mark Diekhans
  - Clay Fischer
  - Jairo Navarro Gonzalez
  - Angie S. Hinrichs
  - Christopher M. Lee
  - Luis R. Nassar
  - Gerardo Perez
  - Brittney Wick
  - Daniel Schmelter
  - Matthew L. Speir
  - Joel Armstrong
  - Ann S. Zweig
  - Robert M. Kuhn
  - Bogdan M. Kirilenko
  - Michael Hiller
  - David Haussler
  - W. James Kent
  - Maximilian Haeussler
  doi: 10.1186/s13059-023-03057-x
  id: doi:10.1186/s13059-023-03057-x
  journal: Genome Biology
  title: 'GenArk: towards a million UCSC genome browsers'
  year: '2023'
repository: https://github.com/ucscGenomeBrowser/kent
rrid: SCR_005780
semantic_farm_prefixes:
- ucsc
---

# UCSC Genome Browser

The UCSC Genome Browser, developed and maintained at the University of California, Santa
Cruz, is one of the most widely used resources for the visualization and analysis of
genomic data. It provides reference genome assemblies for human and a large number of
other species, together with thousands of annotation tracks contributed by UCSC and the
wider community.

Key components include:

- The interactive Genome Browser for visualizing annotation tracks against a reference
  assembly
- The Table Browser for retrieving and filtering underlying track data
- Bulk downloads of assemblies and annotations via hgdownload
- A REST API for programmatic access
- GenArk, an archive of tens of thousands of genome assembly hubs built from NCBI assemblies
- A public MySQL server for direct queries
- LiftOver, for converting coordinates between assemblies

GeneCards integrates genomic annotation and mapping information from the UCSC Genome
Browser.

## Terms of use

The sequence and annotation data are free for any use, except where a genome or a contributed track states its
own restrictions. The browser software is free for academic, nonprofit and personal use. Commercial
installation of some programs, including BLAT and LiftOver, needs a license. Automated use
of the website is limited to one hit every 15 seconds and 5,000 hits per day.
