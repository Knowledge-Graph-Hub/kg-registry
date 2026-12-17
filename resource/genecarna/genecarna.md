---
activity_status: active
category: Aggregator
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.lifemapsc.com/
  label: LifeMap Sciences
creation_date: '2026-11-24T00:00:00Z'
description: GeneCaRNA is a gene-centric database of human non-coding RNA genes in
  the GeneCards Suite. It integrates RNAcentral with the non-coding RNA entries of
  HGNC, Ensembl, and NCBI Gene, and adds disease associations from MalaCards and regulatory
  elements from GeneHancer. The 2024 publication describes about 280,000 genes, including
  about 120,000 long non-coding RNA genes.
domains:
- genomics
- non-coding RNA
homepage_url: https://www.genecards.org/
id: genecarna
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://www.lifemapsc.com/genecards-suite-terms-of-use/
  label: Free for non-profit academic/hospital use; commercial license required (proprietary,
    LifeMap Sciences)
name: GeneCaRNA
products:
- category: GraphicalInterface
  description: Human non-coding RNA gene pages in the GeneCards web interface.
  format: http
  id: genecarna.portal
  name: GeneCaRNA in GeneCards
  original_source:
  - relation_type: prov:hadPrimarySource
    source: genecarna
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: rnacentral
  - relation_type: prov:hadPrimarySource
    source: genecards
  product_url: https://www.genecards.org/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: malacards
  - relation_type: prov:wasInfluencedBy
    source: genehancer
  warnings:
  - genecards.org returns HTTP 403 to automated clients, so this URL was not confirmed
    by an automated check on 2026-11-24.
publications:
- authors:
  - Ruth Barshir
  - Simon Fishilevich
  - Tsippi Iny-Stein
  - Ofer Zelig
  - Yaron Mazor
  - Yaron Guan-Golan
  - Marilyn Safran
  - Doron Lancet
  doi: 10.1016/j.jmb.2021.166913
  id: doi:10.1016/j.jmb.2021.166913
  journal: Journal of Molecular Biology
  preferred: true
  title: 'GeneCaRNA: A Comprehensive Gene-centric Database of Human Non-coding RNAs
    in the GeneCards Suite'
  year: '2021'
- authors:
  - Shalini Aggarwal
  - Chana Rosenblum
  - Marshall Gould
  - Shahar Ziman
  - Ruth Barshir
  - Ofer Zelig
  - Yaron Guan-Golan
  - Tsippi Iny-Stein
  - Marilyn Safran
  - Shmuel Pietrokovski
  - Doron Lancet
  doi: 10.3390/biomedicines12061305
  id: doi:10.3390/biomedicines12061305
  journal: Biomedicines
  title: Expanding and Enriching the LncRNA Gene–Disease Landscape Using the GeneCaRNA
    Database
  year: '2024'
taxon:
- NCBITaxon:9606
warnings:
- The GeneCards Suite terms of use prohibit automated scraping and prohibit use of the data
  for training AI models without written permission from LifeMap Sciences (read 2026-11-24).
---

# GeneCaRNA

GeneCaRNA is a member of the GeneCards Suite, for human non-coding RNA genes. It builds genes
from RNAcentral transcripts and from the non-coding RNA entries of HGNC, Ensembl and NCBI Gene.

The first publication (2021) describes 219,587 gene pages. The 2024 publication describes about 280,000 genes,
built from about 690,000 RNAcentral transcripts, and 1,547 long non-coding RNA genes linked to
diseases through MalaCards.

There is no open bulk download. The 2024 publication says that academic users can get the data under a collaboration
agreement, and that other users need a commercial license.
