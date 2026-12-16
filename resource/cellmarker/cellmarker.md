---
activity_status: active
category: DataSource
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: zhangyp@hrbmu.edu.cn
  label: Yunpeng Zhang
- category: Individual
  contact_details:
  - contact_type: email
    value: lixia@hrbmu.edu.cn
  label: Xia Li
- category: Organization
  contact_details:
  - contact_type: url
    value: https://bio-bigdata.hrbmu.edu.cn/CellMarker/
  label: College of Bioinformatics Science and Technology, Harbin Medical University
creation_date: '2025-07-20T00:00:00Z'
description: CellMarker is a manually curated resource of cell markers for human and
  mouse tissues. CellMarker 3.0 covers 90,955 markers for 4,455 cell types in 930 tissues,
  in 1,329,284 tissue-cell type-marker entries. It adds markers computed from single-cell
  data by six algorithms, along with web tools for single-cell and spatial transcriptomics
  analysis.
domains:
- biomedical
- genomics
- biological systems
- cell biology
- single-cell analysis
homepage_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/
id: cellmarker
infores_id: cellmarker
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
name: CellMarker
products:
- category: Product
  compression: zip
  description: CellMarker 3.0 markers for human tissues, as a tab-delimited text file.
    Markers are cross-referenced to Uberon, Cell Ontology, NCBI Gene, UniProt, PubMed,
    and GEO.
  format: tsv
  id: cellmarker.human
  latest_version: '3.0'
  name: Human Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 48740702
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/human_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  compression: zip
  description: CellMarker 3.0 markers for mouse tissues, as a tab-delimited text file.
    Markers are cross-referenced to Uberon, Cell Ontology, NCBI Gene, UniProt, PubMed,
    and GEO.
  format: tsv
  id: cellmarker.mouse
  latest_version: '3.0'
  name: Mouse Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 23071482
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/mouse_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  compression: zip
  description: CellMarker 3.0 markers derived from single-cell sequencing studies in
    human and mouse, as a tab-delimited text file. Markers are cross-referenced to
    Uberon, Cell Ontology, NCBI Gene, UniProt, PubMed, and GEO.
  format: tsv
  id: cellmarker.singlecell
  latest_version: '3.0'
  name: Single Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 12101501
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/single_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  compression: zip
  description: Combined CellMarker 3.0 markers for human and mouse, as a tab-delimited
    text file. Markers are cross-referenced to Uberon, Cell Ontology, NCBI Gene,
    UniProt, PubMed, and GEO.
  format: tsv
  id: cellmarker.all
  latest_version: '3.0'
  name: All Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 71844168
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/all_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  compression: zip
  description: CellMarker 3.0 markers computed from single-cell data by six algorithms
    (Spapros, Seurat FindAllMarkers, SEMITONES, Cepo, CelliD, and COSG), as a
    tab-delimited text file.
  format: tsv
  id: cellmarker.computational
  latest_version: '3.0'
  name: Computational Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 65182361
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/method_cell_marker.zip
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: GraphicalInterface
  description: CellMarker 3.0 web tools for cell annotation, clustering, malignancy,
    differentiation, feature inspection, and cell communication, plus expression and
    chat tools for spatial transcriptomics. The tools are opened from the menu on the
    CellMarker home page.
  format: http
  id: cellmarker.act
  name: CellMarker Web Tools
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/
- category: ProcessProduct
  description: INDRA CoGEx is a graph database integrating causal relations, ontological
    relations, properties, and data, assembled at scale automatically from the scientific
    literature and structured sources. This is the code to build the graph.
  format: python
  id: indra.cogex.code
  name: INDRA CoGEx Build Code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: ccle
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: indra
  product_url: https://github.com/gyorilab/indra_cogex
- category: Product
  description: Harmonizome 3.0 processed dataset downloads, including dataset-specific
    association files and knowledge graph serialization downloads.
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
  description: Neo4j knowledge graph serialization of Harmonizome processed datasets,
    including genes, attributes, resources, datasets, and gene-attribute associations.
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
- category: GraphProduct
  description: Live TRAPI/BioThings metadata endpoint for the Multiomics BigGIM-DrugResponse
    KP, exposing the multiomics knowledge graph served by the Multiomics Provider
    (built from GTEx, TCGA, and drug-response data, with additional clinical-trials,
    drug-approval and knowledge-resource inputs).
  format: json
  id: multiomics-kp.graph
  name: Multiomics KP Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: tcga
  - relation_type: prov:hadPrimarySource
    source: gdsc
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: dailymed
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://biothings.transltr.io/biggim_drugresponse_kp/metadata
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: aact
  - relation_type: prov:wasInfluencedBy
    source: biogrid
  - relation_type: prov:wasInfluencedBy
    source: huri
  - relation_type: prov:wasInfluencedBy
    source: cellmarker
  - relation_type: prov:wasInfluencedBy
    source: drugcentral
  - relation_type: prov:wasInfluencedBy
    source: ttd
  - relation_type: prov:wasInfluencedBy
    source: pubmed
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
publications:
- authors:
  - Congxue Hu
  - Tengyue Li
  - Minghui Zhu
  - Liyuan Li
  - Bolin Ren
  - Kuan Yang
  - Zhenzhen Wang
  - Maohao Li
  - Baobin Qi
  - Yongjin Long
  - Na Lv
  - Xiaoxu Yang
  - Rui Fu
  - Jing Bai
  - Xia Li
  - Yunpeng Zhang
  doi: 10.1093/nar/gkag1040
  id: doi:10.1093/nar/gkag1040
  journal: Nucleic Acids Research
  preferred: true
  title: 'CellMarker 3.0: an updated resource of manually curated and computationally predicted
    cell markers in human/mouse and interactive web tools for single-cell and spatial
    transcriptomics analysis'
  year: '2026'
- authors:
  - Hu C
  - Li T
  - Xu Y
  - Zhang X
  - Li F
  - Bai J
  - Chen J
  - Jiang W
  - Yang K
  - Ou Q
  - Li X
  - Zhang Y
  doi: 10.1093/nar/gkac947
  id: doi:10.1093/nar/gkac947
  journal: Nucleic Acids Research
  title: 'CellMarker 2.0: an updated database of manually curated cell markers in
    human/mouse and web tools based on scRNA-seq data'
  year: '2023'
- authors:
  - Zhang X
  - Lan Y
  - Xu J
  - Quan F
  - Zhao E
  - Deng C
  - Luo T
  - Xu L
  - Liao G
  - Yan M
  - Ping Y
  - Li F
  - Shi A
  - Bai J
  - Zhao T
  - Li X
  - Xiao Y
  doi: 10.1093/nar/gky900
  id: doi:10.1093/nar/gky900
  journal: Nucleic Acids Research
  title: CellMarker - a manually curated resource of cell markers in human and mouse
  year: '2019'
rrid: SCR_018503
taxon:
- NCBITaxon:9606
- NCBITaxon:10090
version: '3.0'
---
# CellMarker

CellMarker is a curated resource of marker genes for cell types across human and mouse tissues. It is developed at Harbin Medical University.

## Overview

CellMarker 3.0 reports:
- 90,955 cell markers
- 4,455 cell types
- 930 tissues
- 1,329,284 tissue-cell type-marker entries

For comparison, CellMarker 2.0 reported 26,915 markers, 2,578 cell types, 656 tissues, and 83,361 entries.

Much of the growth comes from markers computed from single-cell data. Version 3.0 runs six algorithms for this: Spapros, Seurat FindAllMarkers, SEMITONES, Cepo, CelliD, and COSG. These computed markers can be downloaded separately.

## Features

Users can:
- Search and browse markers by tissue and cell type
- Download markers for human, mouse, single-cell studies, or all of them together
- Follow cross-references to Uberon, Cell Ontology, NCBI Gene, UniProt, PubMed, and GEO
- Run web tools for cell annotation, clustering, malignancy, differentiation, feature inspection, and cell communication
- Explore spatial transcriptomics data with the Spatial Expression and Spatial Chat tools

## Access

Each download is a zip archive that holds one tab-delimited text file. The files were generated in July 2026.

Older links to the CellMarker 2.0 host at `117.50.127.228` did not respond when checked on 2026-12-16. Use the links on this page instead.
