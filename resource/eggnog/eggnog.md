---
activity_status: active
category: DataSource
contacts:
  - category: Individual
    contact_details:
      - contact_type: email
        value: huerta@embl.de
    label: Jaime Huerta-Cepas
  - category: Individual
    contact_details:
      - contact_type: email
        value: bork@embl.de
    label: Peer Bork
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://eggnogdb.org/
    label: eggNOG Team, EMBL
creation_date: '2026-01-30T00:00:00Z'
description: A database of orthologous groups and functional annotations derived from comparative genomics, supporting cross-species gene function inference.
domains:
  - genomics
  - molecular evolution
homepage_url: https://eggnogdb.org/
id: eggnog
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: eggNOG
products:
  - category: GraphicalInterface
    description: Main web interface for browsing orthologous groups and functional annotations.
    format: http
    id: eggnog.portal
    name: eggNOG Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_url: https://eggnogdb.org/
  - category: Product
    description: Download interface for eggNOG annotation and orthology data releases.
    format: http
    id: eggnog.download
    name: eggNOG Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_url: https://eggnogdb.org/downloads/
  - category: Product
    compression: gzip
    description: All protein sequences covered in eggNOG 7.
    format: fasta
    id: eggnog.download.e7.proteins
    name: eggNOG 7 Proteins
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 12753324465
    product_url: https://eggnogdb.org/public/eggnog7/e7.proteins.fa.gz
  - category: Product
    description: Tar archive containing orthologous group FASTA sequence files.
    format: mixed
    id: eggnog.download.e7.og-fasta-sequences
    name: eggNOG 7 OG FASTA Sequences
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 28479795200
    product_url: https://eggnogdb.org/public/eggnog7/e7.og_fasta_sequences.tar
  - category: Product
    compression: gzip
    description: Orthologous group information table including KEGG and GO annotations.
    format: tsv
    id: eggnog.download.e7.og-info-kegg-go
    name: eggNOG 7 OG Info (KEGG/GO)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 967458606
    product_url: https://eggnogdb.org/public/eggnog7/e7.og_info_kegg_go.tsv.gz
  - category: Product
    compression: gzip
    description: Protein family information table.
    format: tsv
    id: eggnog.download.e7.protein-families
    name: eggNOG 7 Protein Families
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 807966782
    product_url: https://eggnogdb.org/public/eggnog7/e7.protein_families.tsv.gz
  - category: Product
    compression: gzip
    description: Table listing orthologous groups per protein family.
    format: tsv
    id: eggnog.download.e7.clu2ogs
    name: eggNOG 7 Protein Family to OGs
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 15838901
    product_url: https://eggnogdb.org/public/eggnog7/e7.clu2ogs.tsv.gz
  - category: Product
    compression: gzip
    description: Taxonomic information table for genomes included in eggNOG 7.
    format: tsv
    id: eggnog.download.e7.taxid-info
    name: eggNOG 7 Taxonomic Information
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 1270490
    product_url: https://eggnogdb.org/public/eggnog7/e7.taxid_info.tsv.gz
  - category: Product
    compression: gzip
    description: Protein family phylogenetic trees table.
    format: tsv
    id: eggnog.download.e7.trees
    name: eggNOG 7 Protein Family Trees
    original_source:
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 2753498624
    product_url: https://eggnogdb.org/public/eggnog7/e7.trees.tsv.gz
  - category: GraphProduct
    compression: gzip
    description: protein network data (full network, scored links between proteins)
    format: txt
    id: string.protein.links
    name: STRING Protein Links
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 138154280240
    product_url: https://stringdb-downloads.org/download/protein.links.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: protein network data (full network, incl. subscores per channel)
    format: txt
    id: string.protein.links.detailed
    name: STRING Protein Links Detailed
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 203534412387
    product_url: https://stringdb-downloads.org/download/protein.links.detailed.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: 'protein network data (full network, incl. distinction: direct vs. interologs)'
    format: txt
    id: string.protein.links.full
    name: STRING Protein Links Full
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 214269334954
    product_url: https://stringdb-downloads.org/download/protein.links.full.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: protein network data (physical subnetwork, scored links between proteins)
    format: txt
    id: string.protein.physical.links
    name: STRING Protein Physical Links
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 11867396121
    product_url: https://stringdb-downloads.org/download/protein.physical.links.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: protein network data (physical subnetwork, incl. subscores per channel)
    format: txt
    id: string.protein.physical.links.detailed
    name: STRING Protein Physical Links Detailed
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 14859366689
    product_url: https://stringdb-downloads.org/download/protein.physical.links.detailed.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: 'protein network data (physical subnetwork, incl. distinction: direct vs. interologs)'
    format: txt
    id: string.protein.physical.links.full
    name: STRING Protein Physical Links Full
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 15528028374
    product_url: https://stringdb-downloads.org/download/protein.physical.links.full.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: association scores between orthologous groups
    format: txt
    id: string.cog.links
    name: STRING COG Links
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 185338269
    product_url: https://stringdb-downloads.org/download/COG.links.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: association scores (incl. subscores per channel)
    format: txt
    id: string.cog.links.detailed
    name: STRING COG Links Detailed
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 250279091
    product_url: https://stringdb-downloads.org/download/COG.links.detailed.v12.0.txt.gz
  - category: GraphProduct
    compression: gzip
    description: 'full database, part II: the networks (nodes, edges, scores,...)'
    format: postgres
    id: string.database
    name: STRING Database Network Schema
    original_source:
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: cog
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: eggnog
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gene-expression-omnibus
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: progenomes
      - relation_type: prov:hadPrimarySource
        source: proteomehd
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: swissmodel
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_file_size: 281505096430
    product_url: https://stringdb-downloads.org/download/network_schema.v12.0.sql.gz
  - category: GraphicalInterface
    description: HCOP web search for orthologs of one or more genes (by symbol, name, Ensembl, NCBI Gene, or species database ID, with wildcards) between human and selected species, filterable by orthology source; supports direct-link URLs and tab-delimited export of results.
    format: http
    id: hcop.web
    name: HCOP Search
    original_source:
      - relation_type: prov:hadPrimarySource
        source: hcop
    product_url: https://www.genenames.org/tools/hcop/
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: eggnog
      - relation_type: prov:wasDerivedFrom
        source: ensembl
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: homologene
      - relation_type: prov:wasDerivedFrom
        source: inparanoid
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ncbigene.gene_orthologs
      - relation_type: prov:wasDerivedFrom
        source: oma
      - relation_type: prov:wasDerivedFrom
        source: orthodb
      - relation_type: prov:wasDerivedFrom
        source: orthomcl
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: phylomedb
      - relation_type: prov:wasDerivedFrom
        source: pombase
      - relation_type: prov:wasDerivedFrom
        source: treefam
      - relation_type: prov:wasDerivedFrom
        source: zfin
      - relation_type: prov:wasDerivedFrom
        source: mgi
      - relation_type: prov:wasDerivedFrom
        source: rgd
      - relation_type: prov:wasDerivedFrom
        source: sgd
      - relation_type: prov:wasDerivedFrom
        source: vgnc
      - relation_type: prov:wasDerivedFrom
        source: wormbase
      - relation_type: prov:wasDerivedFrom
        source: xenbase
  - category: MappingProduct
    compression: gzip
    description: All human ortholog assertions from HCOP for every ortholog species in one tab-delimited file (7 columns) with the ortholog species taxon ID, human and ortholog NCBI Gene and Ensembl gene IDs, and the assertion IDs.
    format: tsv
    id: hcop.all-seven-column
    name: HCOP All Species Orthologs (7 column)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: hcop
    product_file_size: 26393603
    product_url: https://storage.googleapis.com/public-download-files/hcop/human_all_hcop_seven_column.txt.gz
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: eggnog
      - relation_type: prov:wasDerivedFrom
        source: ensembl
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: homologene
      - relation_type: prov:wasDerivedFrom
        source: inparanoid
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ncbigene.gene_orthologs
      - relation_type: prov:wasDerivedFrom
        source: oma
      - relation_type: prov:wasDerivedFrom
        source: orthodb
      - relation_type: prov:wasDerivedFrom
        source: orthomcl
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: phylomedb
      - relation_type: prov:wasDerivedFrom
        source: pombase
      - relation_type: prov:wasDerivedFrom
        source: treefam
      - relation_type: prov:wasDerivedFrom
        source: zfin
      - relation_type: prov:wasDerivedFrom
        source: mgi
      - relation_type: prov:wasDerivedFrom
        source: rgd
      - relation_type: prov:wasDerivedFrom
        source: sgd
      - relation_type: prov:wasDerivedFrom
        source: vgnc
      - relation_type: prov:wasDerivedFrom
        source: wormbase
      - relation_type: prov:wasDerivedFrom
        source: xenbase
  - category: MappingProduct
    compression: gzip
    description: All human ortholog assertions from HCOP for every ortholog species in one tab-delimited file (16 columns), adding HGNC and species database IDs, approved symbols and names, chromosomal locations, and the list of supporting orthology sources to the 7-column file.
    format: tsv
    id: hcop.all-sixteen-column
    name: HCOP All Species Orthologs (16 column)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: hcop
    product_file_size: 41825073
    product_url: https://storage.googleapis.com/public-download-files/hcop/human_all_hcop_sixteen_column.txt.gz
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: eggnog
      - relation_type: prov:wasDerivedFrom
        source: ensembl
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: homologene
      - relation_type: prov:wasDerivedFrom
        source: inparanoid
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ncbigene.gene_orthologs
      - relation_type: prov:wasDerivedFrom
        source: oma
      - relation_type: prov:wasDerivedFrom
        source: orthodb
      - relation_type: prov:wasDerivedFrom
        source: orthomcl
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: phylomedb
      - relation_type: prov:wasDerivedFrom
        source: pombase
      - relation_type: prov:wasDerivedFrom
        source: treefam
      - relation_type: prov:wasDerivedFrom
        source: zfin
      - relation_type: prov:wasDerivedFrom
        source: mgi
      - relation_type: prov:wasDerivedFrom
        source: rgd
      - relation_type: prov:wasDerivedFrom
        source: sgd
      - relation_type: prov:wasDerivedFrom
        source: vgnc
      - relation_type: prov:wasDerivedFrom
        source: wormbase
      - relation_type: prov:wasDerivedFrom
        source: xenbase
  - category: Product
    description: HCOP bulk downloads page with pre-computed per-species files of human orthologs for each of the 19 ortholog species, as gzipped tab-delimited files in 6-column (raw assertions with Ensembl and NCBI Gene IDs) and 15-column (adding nomenclature, locations, and supporting sources) layouts, e.g. human_mouse_hcop_fifteen_column.txt.gz.
    format: http
    id: hcop.species-downloads
    name: HCOP Per-species Bulk Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: hcop
    product_url: https://www.genenames.org/download/hcop/tsv/
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: eggnog
      - relation_type: prov:wasDerivedFrom
        source: ensembl
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: homologene
      - relation_type: prov:wasDerivedFrom
        source: inparanoid
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ncbigene.gene_orthologs
      - relation_type: prov:wasDerivedFrom
        source: oma
      - relation_type: prov:wasDerivedFrom
        source: orthodb
      - relation_type: prov:wasDerivedFrom
        source: orthomcl
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: phylomedb
      - relation_type: prov:wasDerivedFrom
        source: pombase
      - relation_type: prov:wasDerivedFrom
        source: treefam
      - relation_type: prov:wasDerivedFrom
        source: zfin
      - relation_type: prov:wasDerivedFrom
        source: mgi
      - relation_type: prov:wasDerivedFrom
        source: rgd
      - relation_type: prov:wasDerivedFrom
        source: sgd
      - relation_type: prov:wasDerivedFrom
        source: vgnc
      - relation_type: prov:wasDerivedFrom
        source: wormbase
      - relation_type: prov:wasDerivedFrom
        source: xenbase
  - category: MappingProduct
    compression: zip
    description: Ortholog files per eggNOG taxonomic level, grouping PaxDb proteins into eggNOG orthologous groups for cross-species abundance comparison (v6.1).
    format: txt
    id: paxdb.orthologs
    name: PaxDb Orthologs
    original_source:
      - relation_type: prov:hadPrimarySource
        source: paxdb
      - relation_type: prov:hadPrimarySource
        source: eggnog
    product_file_size: 51657471
    product_url: https://pax-db.org/downloads/latest/paxdb-orthologs-v6.1.zip
publications:
  - authors:
      - Hernández-Plaza A
      - Szklarczyk D
      - Botas J
      - Cantalapiedra CP
      - Giner-Lamia J
      - Mende DR
      - Kirsch R
      - Rattei T
      - Letunic I
      - Jensen LJ
      - Bork P
      - von Mering C
      - Huerta-Cepas J
    doi: 10.1093/nar/gkac1022
    id: https://www.ncbi.nlm.nih.gov/pubmed/36399505
    journal: Nucleic Acids Res
    preferred: true
    title: 'eggNOG 6.0: enabling comparative genomics across 12,535 organisms'
    year: '2023'
semantic_farm_prefixes:
  - eggnog
synonyms:
  - eggNOG
  - 'Evolutionary Genealogy of Genes: Non-supervised Orthologous Groups'
---

# eggNOG

eggNOG is a resource of orthologous groups and functional annotations built from
large-scale comparative genomics across many taxa.
