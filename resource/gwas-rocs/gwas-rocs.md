---
activity_status: inactive
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://gwasrocs.ca/contact
  label: Wishart Research Group, University of Alberta
creation_date: '2026-11-30T00:00:00Z'
description: The GWAS-ROCS Database is a freely available database of SNP-derived areas
  under the receiver operating characteristic curve (AUROCs) for disease risk prediction,
  from the Wishart Research Group at the University of Alberta. Its data come from,
  or are derived from, genome-wide association studies (GWAS) reported in PubMed and
  GWAS Central. It holds 579 simulated populations covering 219 conditions, and odds
  ratio, risk allele frequency, and p-value data for 2,886 unique SNPs, with simulated
  ROC curves, AUROCs, and SNP heritability scores for each study.
domains:
- genomics
- biomedical
homepage_url: https://gwasrocs.ca/
id: gwas-rocs
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
name: GWAS-ROCS Database
products:
- category: Product
  description: CSV file of all SNPs in GWAS-ROCS, with odds ratios, risk allele frequencies,
    and p-values from the source GWAS.
  format: csv
  id: gwas-rocs.snps
  name: GWAS-ROCS SNPs CSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gwas-rocs
  product_file_size: 124941
  product_url: https://gwasrocs.ca/system/downloads/current/all_snps.csv
- category: Product
  description: CSV file of all GWAS-ROCS study simulations, with AUROCs and SNP heritability
    scores for each study and condition.
  format: csv
  id: gwas-rocs.study_simulations
  name: GWAS-ROCS Study Simulations CSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gwas-rocs
  product_file_size: 125312
  product_url: https://gwasrocs.ca/system/downloads/current/all_study_simulations.csv
- category: Product
  compression: zip
  description: Archive of all simulated populations used to compute GWAS-ROCS ROC curves.
  format: mixed
  id: gwas-rocs.simulated_populations
  name: GWAS-ROCS Simulated Populations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gwas-rocs
  product_file_size: 79131582
  product_url: https://gwasrocs.ca/system/downloads/current/all_simulated_populations.zip
- category: Product
  compression: zip
  description: Archive of the simulated ROC curve plots for all GWAS-ROCS studies.
  format: mixed
  id: gwas-rocs.roc_plots
  name: GWAS-ROCS ROC Plots
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gwas-rocs
  product_file_size: 80837271
  product_url: https://gwasrocs.ca/system/downloads/current/all_roc_plots.zip
- category: Product
  description: TSV export of MarkerDB genetic biomarkers with associated conditions.
  format: tsv
  id: markerdb.sequence_variants.tsv
  name: MarkerDB Genetic Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 5293627
  product_url: https://markerdb.ca/pages/download_all_sequence_variants?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasInformedBy
    source: gwascatalog
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: ncbigene
  - relation_type: prov:wasInformedBy
    source: gwas-rocs
  warnings: []
- category: Product
  description: XML export of MarkerDB genetic biomarkers with associated conditions.
  format: xml
  id: markerdb.sequence_variants.xml
  name: MarkerDB Genetic Biomarkers XML
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 14065846
  product_url: https://markerdb.ca/pages/download_all_sequence_variants?format=xml
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasInformedBy
    source: gwascatalog
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: ncbigene
  - relation_type: prov:wasInformedBy
    source: gwas-rocs
- category: Product
  description: TSV export of MarkerDB genetic biomarkers in the risk category. An
    XML version is available with format=xml.
  format: tsv
  id: markerdb.risk_genetics.tsv
  name: MarkerDB Risk Genetic Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 1114132
  product_url: https://markerdb.ca/pages/download_all_risk_genetics?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasInformedBy
    source: gwascatalog
  - relation_type: prov:wasInformedBy
    source: gwas-rocs
publications:
- authors:
  - Jonas Patron
  - Arnau Serra-Cayuela
  - Beomsoo Han
  - Carin Li
  - David Scott Wishart
  doi: 10.1371/journal.pone.0220215
  id: doi:10.1371/journal.pone.0220215
  journal: PLOS ONE
  preferred: true
  title: Assessing the performance of genome-wide association studies for predicting
    disease risk
  year: '2019'
---
# GWAS-ROCS Database

The GWAS-ROCS Database, from the Wishart Research Group at the University of
Alberta, collects SNP-derived areas under the ROC curve (AUROCs) that measure how
well GWAS results predict disease risk. For each study it simulates a population
from reported odds ratios and risk allele frequencies, then reports the resulting
ROC curve, AUROC, and SNP heritability score. MarkerDB links many of its genetic
biomarker records to GWAS-ROCS.

The site describes the data as freely available, with commercial use requiring
explicit permission; no formal license is stated. When checked on 2026-11-30 the
site was still labeled version 1.0 and its download files were last modified on
2020-10-09, so the resource appears to be no longer updated.
