---
activity_status: active
category: KnowledgeGraph
contacts:
  - category: Organization
    contact_details:
      - contact_type: github
        value: saezlab
      - contact_type: url
        value: https://saezlab.github.io/dorothea/
    label: Saez-Rodriguez Lab, Heidelberg University
creation_date: '2025-09-11T00:00:00Z'
description: DoRothEA is a curated resource of transcription factor (TF) – target gene (regulon) interactions with confidence scoring, enabling inference of TF activity from gene expression data. It integrates literature-curated interactions and various experimental evidence (e.g. ChIP-seq, TF binding motifs, perturbation data) to build context-agnostic and confidence-stratified regulons for multiple species. Frequently used with PROGENy to estimate pathway and TF activities.
domains:
  - genomics
  - gene regulation
homepage_url: https://saezlab.github.io/dorothea/
id: dorothea
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
license:
  id: https://github.com/saezlab/dorothea/blob/master/LICENSE
  label: GPL-3.0
name: DoRothEA
products:
  - category: GraphProduct
    description: Core TF–target regulon knowledge graph (multi-species) with confidence levels (A–E)
    format: r
    id: dorothea.graph
    name: DoRothEA Regulon Graph
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: hocomoco
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: tfacts
      - relation_type: prov:hadPrimarySource
        source: tred
    product_url: https://github.com/saezlab/dorothea/releases/tag/v1.0.0
  - category: ProcessProduct
    description: Bioconductor R data package containing human and mouse regulons for TF activity inference
    format: http
    id: dorothea.r-package
    name: DoRothEA R Package
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dorothea
    product_url: https://bioconductor.org/packages/release/data/experiment/html/dorothea.html
  - category: DocumentationProduct
    description: Project documentation, usage examples, and methodological notes
    format: http
    id: dorothea.docs
    name: DoRothEA Documentation
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dorothea
    product_url: https://saezlab.github.io/dorothea/articles/dorothea.html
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
  - category: Product
    description: Download page listing interaction tables, MITAB files, GMT gene sets, and binding site tables, GFF3 annotations, and FASTA sequences for each organism, split into small-scale, large-scale, and combined evidence.
    format: http
    id: tflink.downloads
    name: TFLink Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_url: https://tflink.net/download/
  - category: GraphProduct
    compression: gzip
    description: All TF-target gene interactions for Homo sapiens (small- and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target, detection methods, PubMed IDs, source databases, and a small-scale flag.
    format: tsv
    id: tflink.interactions.human
    name: TFLink Human Interactions
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 309414866
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Homo_sapiens_interactions_All_simpleFormat_v1.0.tsv.gz
  - category: GraphProduct
    compression: gzip
    description: All TF-target gene interactions for Mus musculus (small- and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target, detection methods, PubMed IDs, source databases, and a small-scale flag.
    format: tsv
    id: tflink.interactions.mouse
    name: TFLink Mouse Interactions
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 175017529
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Mus_musculus_interactions_All_simpleFormat_v1.0.tsv.gz
  - category: GraphProduct
    description: All TF-target gene interactions for Rattus norvegicus (small- and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target, detection methods, PubMed IDs, source databases, and a small-scale flag.
    format: tsv
    id: tflink.interactions.rat
    name: TFLink Rat Interactions
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 13039333
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Rattus_norvegicus_interactions_All_simpleFormat_v1.0.tsv
  - category: GraphProduct
    description: All TF-target gene interactions for Danio rerio (small- and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target, detection methods, PubMed IDs, source databases, and a small-scale flag.
    format: tsv
    id: tflink.interactions.zebrafish
    name: TFLink Zebrafish Interactions
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 3475764
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Danio_rerio_interactions_All_simpleFormat_v1.0.tsv
  - category: GraphProduct
    description: All TF-target gene interactions for Drosophila melanogaster (small- and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target, detection methods, PubMed IDs, source databases, and a small-scale flag.
    format: tsv
    id: tflink.interactions.fly
    name: TFLink Fruit Fly Interactions
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 56515864
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Drosophila_melanogaster_interactions_All_simpleFormat_v1.0.tsv
  - category: GraphProduct
    description: All TF-target gene interactions for Caenorhabditis elegans (small- and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target, detection methods, PubMed IDs, source databases, and a small-scale flag.
    format: tsv
    id: tflink.interactions.worm
    name: TFLink Nematode Interactions
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 48412163
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Caenorhabditis_elegans_interactions_All_simpleFormat_v1.0.tsv
  - category: GraphProduct
    description: All TF-target gene interactions for Saccharomyces cerevisiae (small- and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target, detection methods, PubMed IDs, source databases, and a small-scale flag.
    format: tsv
    id: tflink.interactions.yeast
    name: TFLink Yeast Interactions
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 44170257
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Saccharomyces_cerevisiae_interactions_All_simpleFormat_v1.0.tsv
  - category: GraphProduct
    compression: gzip
    description: All human TF-target gene interactions in PSI-MI MITAB 2.8 format.
    format: psi_mi_mitab
    id: tflink.interactions.human.mitab
    name: TFLink Human Interactions (MITAB)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 229583092
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Homo_sapiens_interactions_All_mitab_v1.0.tsv.gz
  - category: Product
    description: Human gene sets, one per transcription factor, listing its target genes by NCBI Gene ID, in GMT format. Versions keyed by UniProt ID and protein name are also offered.
    format: tsv
    id: tflink.gmt.human
    name: TFLink Human TF Target Gene Sets
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 37812545
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Homo_sapiens_interactions_All_GMT_ncbiGeneID_v1.0.gmt
  - category: Product
    compression: gzip
    description: Genomic locations of human TF binding sites, with the binding TF, target gene, and source database.
    format: tsv
    id: tflink.binding-sites.human
    name: TFLink Human Binding Sites
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 160559406
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Homo_sapiens_bindingSites_All_annotation_v1.0.tsv.gz
  - category: Product
    description: Human TF binding site locations as a GFF3 annotation file.
    format: gff
    id: tflink.binding-sites.human.gff3
    name: TFLink Human Binding Sites (GFF3)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 958134562
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Homo_sapiens_bindingSites_All_annotation_v1.0.gff3
  - category: Product
    description: Nucleotide sequences of human TF binding sites in FASTA format.
    format: fasta
    id: tflink.binding-sites.human.fasta
    name: TFLink Human Binding Site Sequences
    original_source:
      - relation_type: prov:hadPrimarySource
        source: tflink
      - relation_type: prov:hadPrimarySource
        source: dorothea
      - relation_type: prov:hadPrimarySource
        source: gtrd
      - relation_type: prov:hadPrimarySource
        source: htridb
      - relation_type: prov:hadPrimarySource
        source: jaspar
      - relation_type: prov:hadPrimarySource
        source: oreganno
      - relation_type: prov:hadPrimarySource
        source: redfly
      - relation_type: prov:hadPrimarySource
        source: remap
      - relation_type: prov:hadPrimarySource
        source: tred
      - relation_type: prov:hadPrimarySource
        source: trrust
      - relation_type: prov:hadPrimarySource
        source: yeastract
    product_file_size: 1138803022
    product_url: https://cdn.netbiol.org/tflink/download_files/TFLink_Homo_sapiens_bindingSites_All_v1.0.fasta
publications:
  - authors:
      - Luz Garcia-Alonso
      - Christian H. Holland
      - Mahmoud M. Ibrahim
      - Denes Turei
      - Julio Saez-Rodriguez
    doi: 10.1101/gr.240663.118
    id: doi:10.1101/gr.240663.118
    journal: Genome Research
    preferred: true
    title: Benchmark and integration of resources for the estimation of human transcription factor activities
    year: '2019'
  - authors:
      - Sophia Müller-Dott
      - Eirini Tsirvouli
      - Miguel Vázquez
      - Ricardo O. Ramirez Flores
      - Pau Badia-i-Mompel
      - Robin Fallegger
      - Astrid Lægreid
      - Julio Saez-Rodriguez
    doi: 10.1101/2023.03.30.534849
    id: doi:10.1101/2023.03.30.534849
    journal: bioRxiv
    title: Expanding the coverage of regulons from high-confidence prior knowledge for accurate estimation of transcription factor activities
    year: '2023'
repository: https://github.com/saezlab/dorothea/
taxon:
  - NCBITaxon:9606
  - NCBITaxon:10090
---

# DoRothEA

## Overview

DoRothEA provides a curated, confidence-stratified collection of transcription factor (TF) to target gene interactions (regulons) across species. It aggregates multiple evidence sources (literature curation, ChIP-seq, in silico TF binding predictions, expression perturbation signatures) to support robust TF activity inference from transcriptomic data.

## Contents

- TF–target interactions labeled with confidence levels (A–E)
- Multi-species coverage (human, mouse; others via orthology mapping)
- R data objects and utilities for integration in analysis pipelines

## Access

- GitHub repository (releases, source, issues)
- R package install via devtools / GitHub
- Documentation site with examples and method description

## Usage

Often paired with PROGENy for complementary pathway and TF activity inference. Users subset regulons by confidence level (e.g., A–C) to balance coverage and specificity.

## Citation

Please cite the 2019 Nature Communications paper and, where appropriate, the latest preprint/update.

## Automated Evaluation

- View the automated evaluation: [dorothea automated evaluation](dorothea_eval_automated.html)
