---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.internationalgenome.org/
  - contact_type: email
    value: info@1000genomes.org
  id: ebi
  label: International Genome Sample Resource (EMBL-EBI)
creation_date: '2025-09-04T00:00:00Z'
description: The International Genome Sample Resource (IGSR) maintains and shares
  the open human genetic variation resources built by the 1000 Genomes Project, updates
  them to current reference assemblies (e.g., GRCh38), and incorporates new data sets
  and populations. IGSR provides a searchable data portal, bulk download methods,
  and guidance for proper reuse and citation.
domains:
- genomics
- genetic variation
- population genetics
- organisms
- human populations
homepage_url: https://www.internationalgenome.org/
id: 1000genomes
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://www.internationalgenome.org/IGSR_disclaimer
  label: IGSR Data Disclaimer / Terms of Use
name: 1000 Genomes Project (IGSR)
products:
- category: GraphicalInterface
  description: Main IGSR website with links to data portal, help, and announcements
  format: http
  id: 1000genomes.portal
  name: IGSR Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  product_url: https://www.internationalgenome.org/
- category: GraphicalInterface
  description: Interactive data portal to browse IGSR/1000 Genomes data by sample,
    population, technology, data type, and collection
  format: http
  id: 1000genomes.data-portal
  name: IGSR Data Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  product_url: https://www.internationalgenome.org/data-portal
- category: Product
  description: Primary FTP site hosting IGSR and 1000 Genomes Project data collections
    and releases
  format: http
  id: 1000genomes.ftp
  name: IGSR FTP Site
  original_source:
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  product_url: http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/
- category: DocumentationProduct
  description: Instructions for accessing IGSR data via Globus or Aspera (recommended
    for bulk transfers)
  format: http
  id: 1000genomes.globus-docs
  name: Globus Access Instructions
  original_source:
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  product_url: https://www.internationalgenome.org/faq/what-tools-can-i-use-to-download-igsr-data
- category: Product
  description: Mirror of original 1000 Genomes Project data at NCBI
  format: http
  id: 1000genomes.ncbi-mirror
  name: NCBI Mirror
  original_source:
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  product_url: https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/
- category: Product
  description: The EPA has developed the Adverse Outcome Pathway Database (AOP-DB)
    to better characterize adverse outcomes of toxicological interest that are relevant
    to human health and the environment. Since its inception, the AOP-DB has been
    developed with the aim of integrating AOP molecular target information with other
    publicly available datasets to facilitate computational analyses of AOP information.
  format: http
  id: aop-db.data
  name: AOP-DB Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: 1000genomes
  - relation_type: prov:hadPrimarySource
    source: aop-db
  - relation_type: prov:hadPrimarySource
    source: aop-wiki
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: toxcast
  product_url: https://catalog.data.gov/dataset/adverse-outcome-pathway-database-aop-db-version-2
- category: Product
  compression: zip
  description: Bulk downloadable ActiveDriverDB datasets, including cancer, disease,
    and population mutations affecting PTM sites and kinase-target site-specific networks.
  format: tsv
  id: activedriverdb.downloads
  name: ActiveDriverDB Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: activedriverdb
  product_url: https://activedriverdb.org/download/
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: 1000genomes
  - relation_type: prov:wasDerivedFrom
    source: clinvar
  - relation_type: prov:wasDerivedFrom
    source: phosphositeplus
  - relation_type: prov:wasDerivedFrom
    source: tcga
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
- category: GraphicalInterface
  description: BDC PIC-SURE (Patient Information Commons Standard Unification of Research
    Elements) web interface for searching, filtering and exporting harmonized clinical and
    genomic variables across hosted studies. Open-access studies (such as 1000 Genomes and
    BioLINCC training data) need no authorization; authorized access to controlled studies
    requires an approved dbGaP data access request.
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
publications:
- authors:
  - Fairley S
  - Lowy-Gallego E
  - Perry E
  - Flicek P
  doi: 10.1093/nar/gkz836
  id: https://www.ncbi.nlm.nih.gov/pubmed/31584097
  journal: Nucleic Acids Res
  preferred: true
  title: The International Genome Sample Resource (IGSR) collection of open human
    genomic variation resources
  year: '2020'
semantic_farm_prefixes:
- igsr
taxon:
- NCBITaxon:9606
---
# 1000 Genomes Project (IGSR)

## Overview

The International Genome Sample Resource (IGSR) at EMBL-EBI maintains and extends the 1000 Genomes Project’s openly consented human variation resources. IGSR realigns data to current references (e.g., GRCh38), integrates high-coverage data sets (e.g., NYGC 30x), and adds collections from projects like HGDP, SGDP, GGVP, and HGSVC.

## Access

- Portal: main site with links to data and help
- Data Portal: browse by sample, population, technology, data type, and collection
- Bulk download: Globus (recommended), FTP, or Aspera
- Mirrors: NCBI and DDBJ, plus AWS Open Data

## Terms and citation

Use is governed by the IGSR Data Disclaimer/Terms of Use. Please cite the IGSR NAR publication and collection-specific publications as appropriate.