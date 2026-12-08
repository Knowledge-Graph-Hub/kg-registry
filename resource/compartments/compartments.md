---
activity_status: active
category: DataSource
contacts:
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://jensenlab.org/
    label: Jensen Lab, Novo Nordisk Foundation Center for Protein Research
creation_date: '2025-07-08T00:00:00Z'
description: COMPARTMENTS is an evidence-weighted subcellular localization knowledge resource that integrates experimental data, manual curation, high-throughput localization screens, automatic text mining, and sequence-based predictions to assign proteins to cellular compartments with confidence scores.
domains:
  - proteomics
  - systems biology
  - biological systems
  - cell biology
homepage_url: https://compartments.jensenlab.org/
id: compartments
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: COMPARTMENTS
products:
  - category: Product
    description: Network embeddings of the Bioteque graph that represent biological entities and their associations
    format: mixed
    id: bioteque.embeddings
    name: Bioteque Embeddings
    original_source:
      - relation_type: prov:hadPrimarySource
        source: achilles
      - relation_type: prov:hadPrimarySource
        source: bioteque
      - relation_type: prov:hadPrimarySource
        source: bto
      - relation_type: prov:hadPrimarySource
        source: ccle
      - relation_type: prov:hadPrimarySource
        source: cellosaurus
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: chemicalchecker
      - relation_type: prov:hadPrimarySource
        source: clue
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: corum
      - relation_type: prov:hadPrimarySource
        source: cosmic
      - relation_type: prov:hadPrimarySource
        source: creeds
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: depmap
      - relation_type: prov:hadPrimarySource
        source: disgenet
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: drugbank
      - relation_type: prov:hadPrimarySource
        source: drugcentral
      - relation_type: prov:hadPrimarySource
        source: gdsc
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: hpa
      - relation_type: prov:hadPrimarySource
        source: huri
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: lincs
      - relation_type: prov:hadPrimarySource
        source: offsides
      - relation_type: prov:hadPrimarySource
        source: omnipath
      - relation_type: prov:hadPrimarySource
        source: opentargets
      - relation_type: prov:hadPrimarySource
        source: pharmacodb
      - relation_type: prov:hadPrimarySource
        source: prism
      - relation_type: prov:hadPrimarySource
        source: progeny
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: repodb
      - relation_type: prov:hadPrimarySource
        source: repohub
      - relation_type: prov:hadPrimarySource
        source: sider
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: tissues
    product_url: https://bioteque.irbbarcelona.org/downloads/embeddings
  - category: GraphicalInterface
    description: Web interface for exploring protein subcellular localization evidence across integrated sources.
    format: http
    id: compartments.portal
    name: COMPARTMENTS Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: compartments
    product_url: https://compartments.jensenlab.org/
  - category: Product
    description: Bulk data downloads of localization scores and evidence files.
    format: tsv
    id: compartments.downloads
    name: COMPARTMENTS Bulk Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: compartments
    product_url: https://compartments.jensenlab.org/Downloads
    warnings:
      - File was not able to be retrieved when checked on 2025-09-16_ No Content-Length header found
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
  - category: Product
    description: Harmonizome 3.0 processed dataset downloads, including dataset-specific association files and knowledge graph serialization downloads.
    format: mixed
    id: harmonizome.downloads
    name: Harmonizome Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: harmonizome
    product_url: https://maayanlab.cloud/Harmonizome/download
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: achilles
      - relation_type: prov:wasDerivedFrom
        source: biogps
      - relation_type: prov:wasDerivedFrom
        source: ccle
      - relation_type: prov:wasDerivedFrom
        source: cellmarker
      - relation_type: prov:wasDerivedFrom
        source: chea
      - relation_type: prov:wasDerivedFrom
        source: clinvar
      - relation_type: prov:wasDerivedFrom
        source: cmap
      - relation_type: prov:wasDerivedFrom
        source: compartments
      - relation_type: prov:wasDerivedFrom
        source: corum
      - relation_type: prov:wasDerivedFrom
        source: cosmic
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: depmap
      - relation_type: prov:wasDerivedFrom
        source: diseases
      - relation_type: prov:wasDerivedFrom
        source: disgenet
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: encode
      - relation_type: prov:wasDerivedFrom
        source: gdsc
      - relation_type: prov:wasDerivedFrom
        source: gene-expression-omnibus
      - relation_type: prov:wasDerivedFrom
        source: glygen
      - relation_type: prov:wasDerivedFrom
        source: go
      - relation_type: prov:wasDerivedFrom
        source: gtex
      - relation_type: prov:wasDerivedFrom
        source: gwascatalog
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: hp
      - relation_type: prov:wasDerivedFrom
        source: hpa
      - relation_type: prov:wasDerivedFrom
        source: hubmap
      - relation_type: prov:wasDerivedFrom
        source: impc
      - relation_type: prov:wasDerivedFrom
        source: interpro
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: lincs-l1000
      - relation_type: prov:wasDerivedFrom
        source: mirtarbase
      - relation_type: prov:wasDerivedFrom
        source: motrpac
      - relation_type: prov:wasDerivedFrom
        source: mp
      - relation_type: prov:wasDerivedFrom
        source: msigdb
      - relation_type: prov:wasDerivedFrom
        source: omim
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: pathwaycommons
      - relation_type: prov:wasDerivedFrom
        source: pfocr
      - relation_type: prov:wasDerivedFrom
        source: phosphositeplus
      - relation_type: prov:wasDerivedFrom
        source: pid
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: tcga
      - relation_type: prov:wasDerivedFrom
        source: tissues
      - relation_type: prov:wasDerivedFrom
        source: wikipathways
  - category: GraphProduct
    description: Neo4j knowledge graph serialization of Harmonizome processed datasets, including genes, attributes, resources, datasets, and gene-attribute associations.
    dump_format: neo4j
    format: neo4j
    id: harmonizome.kg-neo4j
    latest_version: '3.0'
    name: Harmonizome Knowledge Graph Neo4j Database
    original_source:
      - relation_type: prov:hadPrimarySource
        source: harmonizome
    product_url: https://harmonizome-kg.maayanlab.cloud/
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: achilles
      - relation_type: prov:wasDerivedFrom
        source: biogps
      - relation_type: prov:wasDerivedFrom
        source: ccle
      - relation_type: prov:wasDerivedFrom
        source: cellmarker
      - relation_type: prov:wasDerivedFrom
        source: chea
      - relation_type: prov:wasDerivedFrom
        source: clinvar
      - relation_type: prov:wasDerivedFrom
        source: cmap
      - relation_type: prov:wasDerivedFrom
        source: compartments
      - relation_type: prov:wasDerivedFrom
        source: corum
      - relation_type: prov:wasDerivedFrom
        source: cosmic
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: depmap
      - relation_type: prov:wasDerivedFrom
        source: diseases
      - relation_type: prov:wasDerivedFrom
        source: disgenet
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: encode
      - relation_type: prov:wasDerivedFrom
        source: gdsc
      - relation_type: prov:wasDerivedFrom
        source: gene-expression-omnibus
      - relation_type: prov:wasDerivedFrom
        source: glygen
      - relation_type: prov:wasDerivedFrom
        source: go
      - relation_type: prov:wasDerivedFrom
        source: gtex
      - relation_type: prov:wasDerivedFrom
        source: gwascatalog
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: hp
      - relation_type: prov:wasDerivedFrom
        source: hpa
      - relation_type: prov:wasDerivedFrom
        source: hubmap
      - relation_type: prov:wasDerivedFrom
        source: impc
      - relation_type: prov:wasDerivedFrom
        source: interpro
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: lincs-l1000
      - relation_type: prov:wasDerivedFrom
        source: mirtarbase
      - relation_type: prov:wasDerivedFrom
        source: motrpac
      - relation_type: prov:wasDerivedFrom
        source: mp
      - relation_type: prov:wasDerivedFrom
        source: msigdb
      - relation_type: prov:wasDerivedFrom
        source: omim
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: pathwaycommons
      - relation_type: prov:wasDerivedFrom
        source: pfocr
      - relation_type: prov:wasDerivedFrom
        source: phosphositeplus
      - relation_type: prov:wasDerivedFrom
        source: pid
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: tcga
      - relation_type: prov:wasDerivedFrom
        source: tissues
      - relation_type: prov:wasDerivedFrom
        source: wikipathways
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
  - category: Product
    description: Downloadable Enrichr gene set libraries (more than 200 libraries across transcription, pathways, ontologies, diseases/drugs, cell types, crowd-contributed, and legacy categories), each retrievable as a GMT-style tab-delimited text file via the geneSetLibrary endpoint (e.g. geneSetLibrary?mode=text&libraryName=KEGG_2021_Human). Libraries are compiled from external databases including GO, KEGG, Reactome, WikiPathways, MSigDB, ChEA/ENCODE, GTEx, ARCHS4, LINCS L1000, GEO, DisGeNET, OMIM, GWAS Catalog, HPO, MGI, CellMarker, and others.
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
    description: Web interface for searching, browsing, and analyzing protein target information with advanced filtering, visualizations, and data export capabilities across the druggable genome
    format: http
    id: pharos.portal
    name: Pharos Web Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharos
      - relation_type: prov:hadPrimarySource
        source: tcrd
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: chembl
      - relation_type: prov:hadPrimarySource
        source: drugcentral
      - relation_type: prov:hadPrimarySource
        source: gtopdb
      - relation_type: prov:hadPrimarySource
        source: pubchem
      - relation_type: prov:hadPrimarySource
        source: disgenet
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: eram
      - relation_type: prov:hadPrimarySource
        source: monarchinitiative
      - relation_type: prov:hadPrimarySource
        source: gwascatalog
      - relation_type: prov:hadPrimarySource
        source: tiga
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: hpa
      - relation_type: prov:hadPrimarySource
        source: human-proteome-map
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: archs4
      - relation_type: prov:hadPrimarySource
        source: ccle
      - relation_type: prov:hadPrimarySource
        source: cspa
      - relation_type: prov:hadPrimarySource
        source: harmonizome
      - relation_type: prov:hadPrimarySource
        source: lincs-l1000
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: bioplex
      - relation_type: prov:hadPrimarySource
        source: impc
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: homologene
      - relation_type: prov:hadPrimarySource
        source: hcop
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: glygen
      - relation_type: prov:hadPrimarySource
        source: darkkinasekb
      - relation_type: prov:hadPrimarySource
        source: pubmed
      - relation_type: prov:hadPrimarySource
        source: pubtator
    product_url: https://pharos.nih.gov/
  - category: Product
    description: Target Central Resource Database (TCRD) downloadable database files containing comprehensive protein target information including druggability classifications, expression data, disease associations, and chemical probe information
    format: http
    id: pharos.tcrd.download
    name: TCRD Database Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharos
      - relation_type: prov:hadPrimarySource
        source: tcrd
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: chembl
      - relation_type: prov:hadPrimarySource
        source: drugcentral
      - relation_type: prov:hadPrimarySource
        source: gtopdb
      - relation_type: prov:hadPrimarySource
        source: pubchem
      - relation_type: prov:hadPrimarySource
        source: disgenet
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: eram
      - relation_type: prov:hadPrimarySource
        source: monarchinitiative
      - relation_type: prov:hadPrimarySource
        source: gwascatalog
      - relation_type: prov:hadPrimarySource
        source: tiga
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: hpa
      - relation_type: prov:hadPrimarySource
        source: human-proteome-map
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: archs4
      - relation_type: prov:hadPrimarySource
        source: ccle
      - relation_type: prov:hadPrimarySource
        source: cspa
      - relation_type: prov:hadPrimarySource
        source: harmonizome
      - relation_type: prov:hadPrimarySource
        source: lincs-l1000
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: bioplex
      - relation_type: prov:hadPrimarySource
        source: impc
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: homologene
      - relation_type: prov:hadPrimarySource
        source: hcop
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: glygen
      - relation_type: prov:hadPrimarySource
        source: darkkinasekb
      - relation_type: prov:hadPrimarySource
        source: pubmed
      - relation_type: prov:hadPrimarySource
        source: pubtator
    product_url: https://opendata.ncats.nih.gov/public/pharos/
    warnings:
      - The Pharos footer still links the historical Juniper TCRD download host, but the about page points Pharos data downloads to NCATS OpenData; the registry uses the NCATS OpenData URL.
  - category: ProgrammingInterface
    connection_url: https://pharos-api.ncats.io/graphql
    description: GraphQL API for programmatic access to Pharos and TCRD data enabling custom queries and integrations. The pharos.nih.gov/graphql page is the in-browser explorer; queries are served by the pharos-api.ncats.io/graphql endpoint used by the Pharos frontend.
    format: graphql
    id: pharos.api
    name: Pharos GraphQL API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharos
      - relation_type: prov:hadPrimarySource
        source: tcrd
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: chembl
      - relation_type: prov:hadPrimarySource
        source: drugcentral
      - relation_type: prov:hadPrimarySource
        source: gtopdb
      - relation_type: prov:hadPrimarySource
        source: pubchem
      - relation_type: prov:hadPrimarySource
        source: disgenet
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: eram
      - relation_type: prov:hadPrimarySource
        source: monarchinitiative
      - relation_type: prov:hadPrimarySource
        source: gwascatalog
      - relation_type: prov:hadPrimarySource
        source: tiga
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: hpa
      - relation_type: prov:hadPrimarySource
        source: human-proteome-map
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: archs4
      - relation_type: prov:hadPrimarySource
        source: ccle
      - relation_type: prov:hadPrimarySource
        source: cspa
      - relation_type: prov:hadPrimarySource
        source: harmonizome
      - relation_type: prov:hadPrimarySource
        source: lincs-l1000
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: bioplex
      - relation_type: prov:hadPrimarySource
        source: impc
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: homologene
      - relation_type: prov:hadPrimarySource
        source: hcop
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: glygen
      - relation_type: prov:hadPrimarySource
        source: darkkinasekb
      - relation_type: prov:hadPrimarySource
        source: pubmed
      - relation_type: prov:hadPrimarySource
        source: pubtator
    product_url: https://pharos.nih.gov/graphql
publications:
  - authors:
      - Binder JX
      - Pletscher-Frankild S
      - Tsafou K
      - Stolte C
      - O'Donoghue SI
      - Schneider R
      - Jensen LJ
    doi: 10.1093/database/bau012
    id: https://www.ncbi.nlm.nih.gov/pubmed/24573882
    journal: Database (Oxford)
    preferred: true
    title: 'COMPARTMENTS: unification and visualization of protein subcellular localization evidence'
    year: '2014'
rrid: SCR_015561
---

# COMPARTMENTS
