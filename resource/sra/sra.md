---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: sra@ncbi.nlm.nih.gov
  - contact_type: url
    value: https://www.ncbi.nlm.nih.gov/sra/docs/
  label: NCBI SRA
creation_date: '2026-05-21T00:00:00Z'
description: The Sequence Read Archive (SRA) is NCBI's public archive of high-throughput
  sequencing data and part of the International Nucleotide Sequence Database Collaboration,
  providing searchable access to raw sequence runs, metadata, cloud delivery, and
  download tooling.
domains:
- genomics
- organisms
homepage_url: https://www.ncbi.nlm.nih.gov/sra
id: sra
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
name: Sequence Read Archive
products:
- category: GraphicalInterface
  description: Main SRA search and browse interface for studies, experiments, runs,
    and associated metadata.
  format: http
  id: sra.portal
  name: SRA Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sra
  product_url: https://www.ncbi.nlm.nih.gov/sra
- category: DocumentationProduct
  description: Official SRA documentation covering submission, search, download, cloud
    usage, and archive behavior.
  format: http
  id: sra.docs
  name: SRA Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sra
  product_url: https://www.ncbi.nlm.nih.gov/sra/docs/
- category: GraphicalInterface
  description: SRA Run Selector interface for exporting run-level metadata tables
    and filtering search results.
  format: http
  id: sra.run_selector
  name: SRA Run Selector
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sra
  product_url: https://www.ncbi.nlm.nih.gov/Traces/study/
- category: Product
  description: Latest human gene-level ARCHS4 expression matrix in HDF5 format using
    Ensembl 107 annotations
  format: hdf5
  id: archs4.human.gene_counts
  name: ARCHS4 Human Gene Counts
  original_source:
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  product_file_size: 61899310543
  product_url: https://s3.dev.maayanlab.cloud/archs4/files/human_gene_v2.latest.h5
- category: Product
  description: Latest mouse gene-level ARCHS4 expression matrix in HDF5 format using
    Ensembl 107 annotations
  format: hdf5
  id: archs4.mouse.gene_counts
  name: ARCHS4 Mouse Gene Counts
  original_source:
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  product_file_size: 49065676268
  product_url: https://s3.dev.maayanlab.cloud/archs4/files/mouse_gene_v2.latest.h5
- category: Product
  description: Latest human transcript-level ARCHS4 expression matrix in HDF5 format
    using Ensembl 107 annotations
  format: hdf5
  id: archs4.human.transcript_counts
  name: ARCHS4 Human Transcript Counts
  original_source:
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  product_file_size: 192013010374
  product_url: https://s3.dev.maayanlab.cloud/archs4/files/human_transcript_v2.latest.h5
- category: Product
  description: Latest mouse transcript-level ARCHS4 expression matrix in HDF5 format
    using Ensembl 107 annotations
  format: hdf5
  id: archs4.mouse.transcript_counts
  name: ARCHS4 Mouse Transcript Counts
  original_source:
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  product_file_size: 113637723557
  product_url: https://s3.dev.maayanlab.cloud/archs4/files/mouse_transcript_v2.latest.h5
- category: Product
  description: Collection page for ARCHS4 Zoo downloads covering selected additional
    species beyond human and mouse
  format: hdf5
  id: archs4.zoo
  name: ARCHS4 Zoo Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  product_url: https://archs4.org/zoo
- category: Product
  description: Computational pipeline for gathering publicly available RNA-seq data,
    aligning reads, performing quality control, computing iModulons using independent
    component analysis, and formatting dashboard files. Enables users to generate
    their own iModulon decompositions from transcriptomic datasets.
  format: http
  id: imodulondb.imodulonminer
  name: iModulonMiner Pipeline
  original_source:
  - relation_type: prov:hadPrimarySource
    source: imodulondb
  product_url: https://github.com/SBRG/iModulonMiner
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: sra
- category: Product
  description: Modulome workflow for scraping publicly available data for an organism,
    aligning reads, quality control, and computing iModulons. Used to expand iModulonDB
    across the prokaryotic evolutionary tree by processing data from the Sequence
    Read Archive.
  format: http
  id: imodulondb.modulome_workflow
  name: Modulome Workflow
  original_source:
  - relation_type: prov:hadPrimarySource
    source: imodulondb
  product_url: https://github.com/avsastry/modulome-workflow
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: sra
- category: Product
  description: Downloadable transcriptomic datasets and iModulon decompositions for
    15 organisms including E. coli, B. subtilis, S. aureus, M. tuberculosis, P. aeruginosa,
    P. putida, and others. Includes gene expression matrices, iModulon activity matrices,
    gene weights, and metadata for over 9500 expression profiles from 525 studies.
  format: mixed
  id: imodulondb.datasets
  name: iModulonDB Datasets
  original_source:
  - relation_type: prov:hadPrimarySource
    source: imodulondb
  product_url: https://imodulondb.org/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: biocyc
  - relation_type: prov:wasDerivedFrom
    source: sra
  - relation_type: prov:wasInformedBy
    source: string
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
- category: GraphicalInterface
  description: ChIP-Atlas web portal with the Peak Browser, Target Genes, Colocalization,
    Enrichment Analysis, Diff Analysis and experiment search tools for exploring reprocessed
    public ChIP-seq, ATAC-seq, DNase-seq and Bisulfite-seq data.
  format: http
  id: chip-atlas.portal
  name: ChIP-Atlas Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: sra
  product_url: https://chip-atlas.org/
- category: Product
  description: Metadata table describing every ChIP-seq, ATAC-seq, DNase-seq and Bisulfite-seq
    experiment (SRX, DRX or ERX accession) in ChIP-Atlas, including genome assembly,
    curated antigen and cell type classes, and processing statistics.
  format: tsv
  id: chip-atlas.experimentlist
  name: ChIP-Atlas experimentList.tab
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: sra
  product_file_size: 359471390
  product_url: https://chip-atlas.dbcls.jp/data/metadata/experimentList.tab
- category: Product
  description: Peak calls (MACS2, BED4 and BigBed) and coverage tracks (BigWig) for
    each individual experiment, at MACS2 Q-value thresholds of 1e-05, 1e-10 and 1e-20,
    plus methylation rate, coverage and hypo-, partially and hyper-methylated region
    files for Bisulfite-seq. Files are addressed by genome assembly and experiment
    accession under the data directory.
  format: mixed
  id: chip-atlas.peaks.each
  name: ChIP-Atlas Per-Experiment Peak Calls and Coverage
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: sra
  product_url: https://chip-atlas.dbcls.jp/data/
- category: Product
  description: Assembled BED9 peak-call files used in the Peak Browser, concatenating
    peaks across experiments by antigen or track type and cell type class, with sample
    metadata in GFF3-style attributes for display in IGV. Files are named as listed
    in fileList.tab; the URL given is one example file.
  format: txt
  id: chip-atlas.peaks.assembled
  name: ChIP-Atlas Assembled Peak-call Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: sra
  product_file_size: 637430253
  product_url: https://chip-atlas.dbcls.jp/data/hg19/assembled/Oth.ALL.05.GATA2.AllCell.bed
- category: Product
  compression: gzip
  description: Lighter version of all peak-call data for each genome assembly and
    significance threshold, as gzipped BED files with experiment accessions in place
    of full metadata.
  format: txt
  id: chip-atlas.peaks.light
  name: ChIP-Atlas All Peaks (Light)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: sra
  product_file_size: 21398659343
  product_url: https://chip-atlas.dbcls.jp/data/hg38/allPeaks_light/allPeaks_light.hg38.05.bed.gz
- category: Product
  description: Predicted target genes of each transcription factor or other DNA-binding
    protein, as TSV tables of binding scores near transcription start sites within
    1, 5 or 10 kb, across all experiments for that protein. Files follow the pattern
    [Genome]/target/[Protein].[Distance].tsv; the URL given is one example file.
  format: tsv
  id: chip-atlas.targetgenes
  name: ChIP-Atlas Target Genes
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: sra
  product_file_size: 2603130
  product_url: https://chip-atlas.dbcls.jp/data/hg19/target/POU5F1.5.tsv
- category: Product
  description: Colocalization scores between pairs of transcription factors or other
    DNA-binding proteins within each cell type class, as TSV tables per protein and
    cell type class. Files follow the pattern [Genome]/colo/[Protein].[Cell_type_class].tsv;
    the URL given is one example file.
  format: tsv
  id: chip-atlas.colocalization
  name: ChIP-Atlas Colocalization
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: sra
  product_file_size: 270398
  product_url: https://chip-atlas.dbcls.jp/data/hg19/colo/POU5F1.Pluripotent_stem_cell.tsv
- category: Product
  description: DDBJ Sequence Read Archive (DRA) download area with FASTQ, SRA and
    SRA Lite files and run metadata for high-throughput sequencing submissions, exchanged
    with NCBI SRA and ENA.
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
- category: Product
  description: GTRD bulk download directory with plain-text results of uniform annotation
    and analysis, including experiment metadata, peak and meta-cluster intervals for
    ChIP-seq, ChIP-exo, DNase-seq, and MNase-seq, bigBed files, target gene lists,
    and genome browser track hubs. Raw data were obtained from GEO, SRA, ENCODE, and
    modENCODE.
  format: http
  id: gtrd.downloads
  name: GTRD Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gtrd
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
  - relation_type: prov:wasDerivedFrom
    source: sra
  - relation_type: prov:wasDerivedFrom
    source: encode
  - relation_type: prov:wasDerivedFrom
    source: modencode
  product_url: https://gtrd.biouml.org/downloads/current/
- category: Product
  description: Per-species archives of transcription factor ChIP-seq peaks called
    with GEM, MACS2, PICS, and SISSRs on uniformly reprocessed ChIP-seq data from
    GEO, SRA, ENCODE, and modENCODE.
  format: http
  id: gtrd.chip-seq_peaks
  name: GTRD ChIP-seq Peaks
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gtrd
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
  - relation_type: prov:wasDerivedFrom
    source: sra
  - relation_type: prov:wasDerivedFrom
    source: encode
  - relation_type: prov:wasDerivedFrom
    source: modencode
  product_url: http://gtrd.biouml.org:8888/downloads/current/intervals/chip-seq/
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
publications:
- authors:
  - Katz K
  - Shutov O
  - Lapoint R
  - Kimelman M
  - Brister JR
  - O'Sullivan C
  doi: 10.1093/nar/gkab1053
  id: https://www.ncbi.nlm.nih.gov/pubmed/34850094
  journal: Nucleic Acids Res
  preferred: true
  title: 'The Sequence Read Archive: a decade more of explosive growth'
  year: '2022'
rrid: SCR_004891
synonyms:
- SRA
- Sequence Read Archive
---
# Sequence Read Archive

SRA is the largest public repository of high-throughput sequencing data and serves as
NCBI's contribution to the INSDC sequence archive ecosystem. It supports archival storage,
search, metadata export, toolkit-based download, cloud access patterns, and controlled-access
handling for sensitive human data via dbGaP-linked workflows.

The ARCHS4 products listed here are downstream matrices built from SRA and GEO RNA-seq inputs.
They remain attached as derived products because SRA is a direct upstream source of the sequence
data used in those uniformly processed expression releases.