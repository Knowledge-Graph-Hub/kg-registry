---
activity_status: orphaned
category: DataSource
contacts:
  - category: Organization
    contact_details:
      - contact_type: url
        value: http://biophysics.biol.uoa.gr
    label: Biophysics and Bioinformatics Laboratory, Department of Biology, National and Kapodistrian University of Athens
creation_date: '2025-10-30T00:00:00Z'
description: The Amyloidoses Collection (AmyCo) is a manually curated database of amyloidoses and other diseases related to amyloid deposition. It describes 75 diseases and 83 amyloidogenic proteins, with links to ICD-10, MeSH, OMIM, PubMed, AmyPro, and UniProtKB. The home page is still online, but its search, browse, and download pages are not.
domains:
  - biomedical
  - clinical
  - rare disease
id: amyco
infores_id: amyco
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
name: The Amyloidoses Collection (AmyCo) Database
homepage_url: http://bioinformatics.biol.uoa.gr/amyco/
synonyms:
  - AmyCo
products:
  - category: Product
    description: Manually curated disease-protein associations and annotations for
      amyloidoses and amyloid deposition-related diseases extracted from biomedical
      literature.
    format: http
    id: amyco.annotations
    latest_version: '1.1'
    name: AmyCo Curated Annotations
    original_source:
    - relation_type: prov:hadPrimarySource
      source: pubmed
    - relation_type: prov:hadPrimarySource
      source: amyco
    product_url: http://bioinformatics.biol.uoa.gr/amyco/
    secondary_source:
    - relation_type: prov:used
      source: icd10
    - relation_type: prov:used
      source: mesh
    - relation_type: prov:used
      source: omim
    - relation_type: prov:used
      source: uniprot
    - relation_type: prov:used
      source: amypro
    warnings:
    - The home page loads, but the search, browse, manual, and download pages returned
      HTTP 404 when checked on 2026-12-16.
  - category: Product
    description: Disease-gene associations from manually curated knowledge channel with
      evidence types and confidence scores (full dataset)
    format: tsv
    id: diseases.knowledge-full
    name: Knowledge Channel (Full)
    original_source:
    - relation_type: prov:hadPrimarySource
      source: diseases
    product_file_size: 6883980
    product_url: https://download.jensenlab.org/human_disease_knowledge_full.tsv
    secondary_source:
    - relation_type: prov:wasDerivedFrom
      source: amyco
  - category: Product
    description: Disease-gene associations from manually curated knowledge channel with
      evidence types and confidence scores (filtered non-redundant)
    format: tsv
    id: diseases.knowledge-filtered
    name: Knowledge Channel (Filtered)
    original_source:
    - relation_type: prov:hadPrimarySource
      source: diseases
    product_file_size: 602129
    product_url: https://download.jensenlab.org/human_disease_knowledge_filtered.tsv
    secondary_source:
    - relation_type: prov:wasDerivedFrom
      source: amyco
publications:
  - authors:
      - Nastou KC
      - Nasi GI
      - Tsiolaki PL
      - Litou ZI
      - Iconomidou VA
    id: doi:10.1080/13506129.2019.1603143
    doi: 10.1080/13506129.2019.1603143
    journal: Amyloid
    title: 'AmyCo: the amyloidoses collection'
    year: '2019'
taxon:
  - NCBITaxon:9606
version: '1.1'
warnings:
  - Only the AmyCo home page was reachable when checked on 2026-12-16. Its search, browse, manual, and download pages returned HTTP 404.
---

# The Amyloidoses Collection (AmyCo) Database

## Overview

The Amyloidoses Collection (AmyCo) is a specialized database containing manually curated data from biomedical literature focused on amyloidoses and other diseases related to amyloid deposition. Amyloid diseases represent a group of disorders characterized by abnormal protein folding and accumulation, including conditions such as Alzheimer's disease, amyloid light-chain (AL) amyloidosis, and other systemic and localized amyloidoses.

AmyCo provides manually curated disease-gene associations extracted from scientific articles, focusing specifically on the complex molecular mechanisms underlying amyloid formation and deposition in various tissues and organs. It classifies 75 diseases associated with amyloid deposition into two categories: amyloidosis and clinical conditions associated with amyloidosis.

## Key Features

### Manual Curation

- **Literature-based Annotations**: Curated data extracted from peer-reviewed biomedical publications
- **Disease-gene Associations**: Focus on genetic factors involved in amyloid diseases
- **Specialized Domain**: Concentrated expertise in amyloidoses and related pathologies

### Coverage

- Systemic amyloidoses
- Localized amyloidoses
- Hereditary and acquired forms
- Associated molecular pathways and genetic factors

## Integration

AmyCo data has been integrated into the [DISEASES database](https://diseases.jensenlab.org/) maintained by Jensen Lab at the Novo Nordisk Foundation Center for Protein Research. DISEASES aggregates disease-gene associations from multiple sources including text mining, manual curation, cancer mutations, and GWAS studies, providing a unified confidence-scored resource.

## Applications

### Research Support

- Understanding genetic basis of amyloid diseases
- Identifying candidate genes for amyloid-related disorders
- Supporting translational research in protein folding diseases

### Clinical Relevance

- Informing genetic testing strategies for hereditary amyloidoses
- Supporting differential diagnosis of amyloid conditions
- Guiding precision medicine approaches

## Current Status

The AmyCo home page is online at <http://bioinformatics.biol.uoa.gr/amyco/>. It describes version 1.1, released on 2 November 2018. The search, browse, manual, and download pages linked from it returned HTTP 404 when checked on 2026-12-16, so the curated entries cannot be read there.

Many of the associations can still be obtained from DISEASES. Its full knowledge-channel file listed 4,553 rows with AmyCo as their source on 2026-12-16.

## References

- **Primary Publication**: Nastou KC, Nasi GI, Tsiolaki PL, Litou ZI, Iconomidou VA. AmyCo: the amyloidoses collection. Amyloid. 2019 Sep;26(3):112-117. doi: 10.1080/13506129.2019.1603143. PMID: 31094220.

## Related Resources

- **[AmyPro](../amypro/amypro.html)**: proteins with validated amyloidogenic regions, linked from AmyCo entries
- **DISEASES**: Weekly updated database integrating AmyCo data with other disease-gene association sources
- **NCATS Translator**: Biomedical Data Translator project where AmyCo is registered as an information resource

## Information Resource ID

This resource has the Information Resource identifier: `infores:amyco`
