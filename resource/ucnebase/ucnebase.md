---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://epd.expasy.org/ucnebase/
  - contact_type: email
    value: ask-epd@googlegroups.com
  label: Swiss Institute of Bioinformatics
creation_date: '2026-06-17T00:00:00Z'
description: UCNEbase is a database of ultraconserved non-coding elements (UCNEs)
  and genomic regulatory blocks. It covers 4351 human non-coding regions longer than
  200 bp with at least 95% sequence identity between human and chicken, together with
  their homologs in other, mostly vertebrate, genomes, and organizes them into clusters
  named after their putative target genes.
domains:
- genomics
- gene regulation
- molecular evolution
homepage_url: https://epd.expasy.org/ucnebase/
id: ucnebase
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: UCNEbase
products:
- category: GraphicalInterface
  description: Web interface for browsing ultraconserved non-coding elements and genomic
    regulatory blocks.
  format: http
  id: ucnebase.site
  name: UCNEbase Website
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_url: https://epd.expasy.org/ucnebase/
- category: Product
  description: Download page for UCNE and cluster coordinates, homologs and paralogs,
    sequences, UCSC custom tracks, and MySQL source files.
  format: mixed
  id: ucnebase.downloads
  name: UCNEbase Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_url: https://epd.expasy.org/ucnebase/download.php
- category: Product
  description: Genomic coordinates (hg19 assembly), names, and identifiers of human
    UCNEs, in BED format.
  format: tsv
  id: ucnebase.ucnes.hg19
  name: UCNEbase Human UCNE Coordinates
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_file_size: 190509
  product_url: https://epd.expasy.org/ucnebase/data/download/ucnes/hg19_UCNE_coord.bed
- category: Product
  description: Genomic coordinates (hg19 assembly), names, and identifiers of human
    UCNE clusters, which correspond to genomic regulatory blocks.
  format: tsv
  id: ucnebase.clusters.hg19
  name: UCNEbase Human UCNE Cluster Coordinates
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_file_size: 8360
  product_url: https://epd.expasy.org/ucnebase/data/download/clusters/hg19_clusters_coord.bed
- category: Product
  compression: gzip
  description: Sequences of human UCNEs (hg19 assembly) in FASTA format.
  format: fasta
  id: ucnebase.fasta.hg19
  name: UCNEbase Human UCNE Sequences
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_file_size: 545832
  product_url: https://epd.expasy.org/ucnebase/data/download/fasta/hg19_UCNEs.fasta.gz
- category: Product
  compression: gzip
  description: SQL source of the UCNEbase MySQL database, database version 2.0.
  format: mysql
  id: ucnebase.mysql
  name: UCNEbase MySQL Database
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_file_size: 13470440
  product_url: https://epd.expasy.org/ucnebase/data/download/mysql_data/UCNEbase_v_2_0.sql.gz
- category: Product
  description: Zenodo archive of UCNEbase release 1.0.1, with coordinates, clusters,
    sequences, UCSC custom tracks, MySQL source files, and documentation.
  format: mixed
  id: ucnebase.zenodo
  latest_version: 1.0.1
  name: UCNEbase Zenodo Archive
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_url: https://doi.org/10.5281/zenodo.17747734
- category: DocumentationProduct
  description: PDF documentation for UCNEbase.
  format: pdf
  id: ucnebase.docs
  name: UCNEbase Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ucnebase
  product_file_size: 1185342
  product_url: https://epd.expasy.org/ucnebase/data/ftp/UCNEbase_doc.pdf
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
publications:
- authors:
  - Slavica Dimitrieva
  - Philipp Bucher
  doi: 10.1093/nar/gks1092
  id: https://doi.org/10.1093/nar/gks1092
  journal: Nucleic Acids Research
  preferred: true
  title: UCNEbase--a database of ultraconserved non-coding elements and genomic regulatory
    blocks
  year: '2013'
- authors:
  - Slavica Dimitrieva
  - Philipp Bucher
  doi: 10.1093/bioinformatics/bts400
  id: https://doi.org/10.1093/bioinformatics/bts400
  journal: Bioinformatics
  title: Genomic context analysis reveals dense interaction network between vertebrate
    ultraconserved non-coding elements
  year: '2012'
taxon:
- NCBITaxon:7742
version: 1.0.1
---
# UCNEbase

UCNEbase is a database of ultraconserved non-coding elements (UCNEs), maintained by the
EPD group at the Swiss Institute of Bioinformatics. UCNEs are non-coding DNA segments that
are extremely conserved between distant vertebrate species and are frequently associated
with the regulation of developmental genes.

Content includes:

- 4351 ultraconserved non-coding elements, with homologs in other genomes
- Organization of UCNEs into genomic regulatory blocks around target genes
- Browsable annotations and links to genome browsers

The current release is version 1.0.1 (March 2023), which is also archived on
[Zenodo](https://doi.org/10.5281/zenodo.17747734).

GeneCards integrates ultraconserved non-coding element annotations from UCNEbase.