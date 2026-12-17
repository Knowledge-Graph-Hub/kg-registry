---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: benoit.ballester@inserm.fr
  - contact_type: url
    value: https://remap.univ-amu.fr/contact_page
  label: ReMap Team
creation_date: '2026-05-21T00:00:00Z'
description: ReMap is a curated regulatory genomics resource that integrates public
  DNA-binding sequencing experiments to produce high-quality catalogs of transcriptional
  regulator binding regions across human, mouse, Drosophila, and Arabidopsis.
domains:
- genomics
- systems biology
- gene regulation
homepage_url: https://remap.univ-amu.fr/
id: remap
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by-nc/4.0/
  label: CC BY-NC 4.0
name: ReMap
products:
- category: GraphicalInterface
  description: Main ReMap portal for searching transcriptional regulators, tissues,
    and DNA-binding datasets.
  format: http
  id: remap.portal
  name: ReMap Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_url: https://remap.univ-amu.fr/
- category: ProgrammingInterface
  description: ReMap REST interface for programmatic access to search, annotation,
    and regulatory region endpoints.
  format: http
  id: remap.api
  name: ReMap REST API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_url: https://remap.univ-amu.fr/rest_page
- category: Product
  description: ReMap download page for binding region catalogs, track hubs, and associated
    release files, built from ChIP-seq, ChIP-exo and DAP-seq datasets in GEO and ENCODE.
    The 2015, 2018, 2020, and 2022 releases are available.
  format: http
  id: remap.downloads
  latest_version: '2022'
  name: ReMap Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: encode
  product_url: https://remap.univ-amu.fr/download_page
- category: Product
  compression: gzip
  description: All transcriptional regulator binding peaks for human on the hg38 assembly,
    in BED format, from ReMap 2022.
  format: txt
  id: remap.hg38.all
  latest_version: '2022'
  name: ReMap 2022 All Peaks (hg38)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 4521201346
  product_url: https://remap.univ-amu.fr/storage/remap2022/hg38/MACS2/remap2022_all_macs2_hg38_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Merged, non-redundant transcriptional regulator binding peaks for human
    on the hg38 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.hg38.nr
  latest_version: '2022'
  name: ReMap 2022 Merged Peaks (hg38)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 1456682065
  product_url: https://remap.univ-amu.fr/storage/remap2022/hg38/MACS2/remap2022_nr_macs2_hg38_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Cis-regulatory modules (CRMs), regions bound by several transcriptional
    regulators, for human on the hg38 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.hg38.crm
  latest_version: '2022'
  name: ReMap 2022 CRMs (hg38)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 199805648
  product_url: https://remap.univ-amu.fr/storage/remap2022/hg38/MACS2/remap2022_crm_macs2_hg38_v1_0.bed.gz
- category: Product
  compression: gzip
  description: All transcriptional regulator binding peaks for mouse on the mm10 assembly,
    in BED format, from ReMap 2022.
  format: txt
  id: remap.mm10.all
  latest_version: '2022'
  name: ReMap 2022 All Peaks (mm10)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 3175644472
  product_url: https://remap.univ-amu.fr/storage/remap2022/mm10/MACS2/remap2022_all_macs2_mm10_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Merged, non-redundant transcriptional regulator binding peaks for mouse
    on the mm10 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.mm10.nr
  latest_version: '2022'
  name: ReMap 2022 Merged Peaks (mm10)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 893789609
  product_url: https://remap.univ-amu.fr/storage/remap2022/mm10/MACS2/remap2022_nr_macs2_mm10_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Cis-regulatory modules (CRMs), regions bound by several transcriptional
    regulators, for mouse on the mm10 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.mm10.crm
  latest_version: '2022'
  name: ReMap 2022 CRMs (mm10)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 127391287
  product_url: https://remap.univ-amu.fr/storage/remap2022/mm10/MACS2/remap2022_crm_macs2_mm10_v1_0.bed.gz
- category: Product
  compression: gzip
  description: All transcriptional regulator binding peaks for Drosophila melanogaster
    on the dm6 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.dm6.all
  latest_version: '2022'
  name: ReMap 2022 All Peaks (dm6)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 528525581
  product_url: https://remap.univ-amu.fr/storage/remap2022/dm6/MACS2/remap2022_all_macs2_dm6_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Merged, non-redundant transcriptional regulator binding peaks for Drosophila
    melanogaster on the dm6 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.dm6.nr
  latest_version: '2022'
  name: ReMap 2022 Merged Peaks (dm6)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 228031644
  product_url: https://remap.univ-amu.fr/storage/remap2022/dm6/MACS2/remap2022_nr_macs2_dm6_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Cis-regulatory modules (CRMs), regions bound by several transcriptional
    regulators, for Drosophila melanogaster on the dm6 assembly, in BED format, from
    ReMap 2022.
  format: txt
  id: remap.dm6.crm
  latest_version: '2022'
  name: ReMap 2022 CRMs (dm6)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 37046824
  product_url: https://remap.univ-amu.fr/storage/remap2022/dm6/MACS2/remap2022_crm_macs2_dm6_v1_0.bed.gz
- category: Product
  compression: gzip
  description: All transcriptional regulator binding peaks for Arabidopsis thaliana
    on the TAIR10 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.tair10.all
  latest_version: '2022'
  name: ReMap 2022 All Peaks (TAIR10)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 116236933
  product_url: https://remap.univ-amu.fr/storage/remap2022/tair10/tf/MACS2/remap2022_all_macs2_TAIR10_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Merged, non-redundant transcriptional regulator binding peaks for Arabidopsis
    thaliana on the TAIR10 assembly, in BED format, from ReMap 2022.
  format: txt
  id: remap.tair10.nr
  latest_version: '2022'
  name: ReMap 2022 Merged Peaks (TAIR10)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 56023086
  product_url: https://remap.univ-amu.fr/storage/remap2022/tair10/tf/MACS2/remap2022_nr_macs2_TAIR10_v1_0.bed.gz
- category: Product
  compression: gzip
  description: Cis-regulatory modules (CRMs), regions bound by several transcriptional
    regulators, for Arabidopsis thaliana on the TAIR10 assembly, in BED format, from
    ReMap 2022.
  format: txt
  id: remap.tair10.crm
  latest_version: '2022'
  name: ReMap 2022 CRMs (TAIR10)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_file_size: 9575440
  product_url: https://remap.univ-amu.fr/storage/remap2022/tair10/tf/MACS2/remap2022_crm_macs2_TAIR10_v1_0.bed.gz
- category: ProcessProduct
  description: R package for testing genomic regions for enrichment of ReMap transcriptional
    regulator binding peaks.
  format: r
  id: remap.enrich
  license:
    id: https://www.gnu.org/licenses/gpl-3.0.html
    label: GPL-3.0
  name: ReMapEnrich
  original_source:
  - relation_type: prov:hadPrimarySource
    source: remap
  product_url: https://github.com/remap-cisreg/ReMapEnrich
  repository: https://github.com/remap-cisreg/ReMapEnrich
- category: GraphProduct
  description: Neo4j knowledge graph integrating transcription factor target libraries,
    coexpression networks, and benchmark datasets used by the ChEA3 resource
  dump_format: neo4j
  format: neo4j
  id: chea-kg.graph
  name: ChEA-KG Database
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chea-kg
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: remap
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: enrichr
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: tcga
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: chea
- category: Product
  description: Download catalog for ChEA3 transcription factor target libraries, benchmark
    datasets, and additional supporting libraries
  format: http
  id: chea-kg.libraries
  name: ChEA-KG Library Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chea-kg
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: remap
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: enrichr
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: tcga
  product_url: https://maayanlab.cloud/chea3/index.html#content4-13
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: chea
- category: Product
  description: Download catalog for ChEA3 transcription factor target libraries and
    benchmark datasets
  format: http
  id: chea.libraries
  name: ChEA Library Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chea
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: remap
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: enrichr
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: tcga
  product_url: https://maayanlab.cloud/chea3/index.html#content4-13
- category: GraphProduct
  description: Core TF–target regulon knowledge graph (multi-species) with confidence
    levels (A–E)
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
- category: Product
  description: Download page listing interaction tables, MITAB files, GMT gene sets,
    and binding site tables, GFF3 annotations, and FASTA sequences for each organism,
    split into small-scale, large-scale, and combined evidence.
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
  description: All TF-target gene interactions for Homo sapiens (small- and large-scale
    evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target,
    detection methods, PubMed IDs, source databases, and a small-scale flag.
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
  description: All TF-target gene interactions for Mus musculus (small- and large-scale
    evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target,
    detection methods, PubMed IDs, source databases, and a small-scale flag.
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
  description: All TF-target gene interactions for Rattus norvegicus (small- and large-scale
    evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target,
    detection methods, PubMed IDs, source databases, and a small-scale flag.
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
  description: All TF-target gene interactions for Danio rerio (small- and large-scale
    evidence combined), with UniProt IDs, NCBI Gene IDs, and names of TF and target,
    detection methods, PubMed IDs, source databases, and a small-scale flag.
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
  description: All TF-target gene interactions for Drosophila melanogaster (small-
    and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names
    of TF and target, detection methods, PubMed IDs, source databases, and a small-scale
    flag.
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
  description: All TF-target gene interactions for Caenorhabditis elegans (small-
    and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names
    of TF and target, detection methods, PubMed IDs, source databases, and a small-scale
    flag.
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
  description: All TF-target gene interactions for Saccharomyces cerevisiae (small-
    and large-scale evidence combined), with UniProt IDs, NCBI Gene IDs, and names
    of TF and target, detection methods, PubMed IDs, source databases, and a small-scale
    flag.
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
  description: Human gene sets, one per transcription factor, listing its target genes
    by NCBI Gene ID, in GMT format. Versions keyed by UniProt ID and protein name
    are also offered.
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
  description: Genomic locations of human TF binding sites, with the binding TF, target
    gene, and source database.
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
  - Hammal F
  - de Langen P
  - Bergon A
  - Lopez F
  - Ballester B
  doi: 10.1093/nar/gkab996
  id: https://doi.org/10.1093/nar/gkab996
  journal: Nucleic Acids Research
  preferred: true
  title: 'ReMap 2022: a database of Human, Mouse, Drosophila and Arabidopsis regulatory
    regions from an integrative analysis of DNA-binding sequencing experiments'
  year: '2022'
- authors:
  - Jeanne Chèneby
  - Zacharie Ménétrier
  - Martin Mestdagh
  - Thomas Rosnet
  - Allyssa Douida
  - Wassim Rhalloussi
  - Aurélie Bergon
  - Fabrice Lopez
  - Benoit Ballester
  doi: 10.1093/nar/gkz945
  id: doi:10.1093/nar/gkz945
  journal: Nucleic Acids Research
  title: 'ReMap 2020: a database of regulatory regions from an integrative analysis
    of Human and Arabidopsis DNA-binding sequencing experiments'
  year: '2019'
- authors:
  - Jeanne Chèneby
  - Marius Gheorghe
  - Marie Artufel
  - Anthony Mathelier
  - Benoit Ballester
  doi: 10.1093/nar/gkx1092
  id: doi:10.1093/nar/gkx1092
  journal: Nucleic Acids Research
  title: 'ReMap 2018: an updated atlas of regulatory regions from an integrative analysis
    of DNA-binding ChIP-seq experiments'
  year: '2018'
- authors:
  - Aurélien Griffon
  - Quentin Barbier
  - Jordi Dalino
  - Jacques van Helden
  - Salvatore Spicuglia
  - Benoit Ballester
  doi: 10.1093/nar/gku1280
  id: doi:10.1093/nar/gku1280
  journal: Nucleic Acids Research
  title: Integrative analysis of public ChIP-seq experiments reveals a complex multi-cell
    regulatory landscape
  year: '2015'
repository: https://github.com/remap-cisreg/remap-pipeline
synonyms:
- ReMap 2022
taxon:
- NCBITaxon:9606
- NCBITaxon:10090
- NCBITaxon:7227
- NCBITaxon:3702
---

# ReMap

ReMap curates and reprocesses public ChIP-seq, ChIP-exo, and DAP-seq experiments to
produce species-specific catalogs of transcriptional regulator binding regions. The
current public site supports search, download, track hubs, and API-style access for
human, mouse, Drosophila, and Arabidopsis regulatory atlases.

ReMap 2022 is the fourth and current release. Each species has three main files: all peaks, merged (non-redundant)
peaks, and cis-regulatory modules. The download page also has mouse files lifted to mm39, Arabidopsis
histone catalogs, files for single regulators, and the 2015, 2018 and 2020 releases. The
catalogs are under CC BY-NC 4.0; the ReMapEnrich and remap-pipeline software is under GPL version 3.

This resource is also an upstream source for ChEA-family transcription factor target
libraries in KG-Registry, so those downstream products remain attached here with explicit
provenance back to ReMap and the derivative resources that consume it.
