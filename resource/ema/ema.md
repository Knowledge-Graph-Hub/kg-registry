---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.ema.europa.eu/
  label: European Medicines Agency
creation_date: '2026-06-02T00:00:00Z'
description: The European Medicines Agency is the European Union agency responsible
  for scientific evaluation, supervision, and safety monitoring of medicines in the
  EU and EEA, including public medicine pages, EPARs, regulatory data, and pharmacovigilance
  resources.
domains:
- pharmacology
- clinical
- biomedical
- pharmacovigilance
homepage_url: https://www.ema.europa.eu/
id: ema
last_modified_date: '2026-09-23T00:00:00Z'
layout: resource_detail
license:
  id: https://www.ema.europa.eu/en/about-us/about-website/legal-notice
  label: EMA legal notice - public information may be reproduced/distributed for
    non-commercial and commercial purposes provided EMA is acknowledged as the source
name: European Medicines Agency
products:
- category: GraphicalInterface
  description: EMA medicines portal for searching centrally authorised medicines,
    medicines under evaluation, herbal medicines, EPARs, product information, and
    other regulatory medicine records.
  format: http
  id: ema.medicines
  name: EMA Medicines Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ema
  product_url: https://www.ema.europa.eu/en/medicines
- category: Product
  description: EMA downloadable medicine data tables covering human medicines, veterinary
    medicines, opinions for medicines used outside the EU, and herbal medicines.
  format: mixed
  id: ema.medicine-data
  name: EMA Downloadable Medicine Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ema
  product_url: https://www.ema.europa.eu/en/medicines/download-medicine-data
- category: Product
  description: Public data from the EMA Article 57 database on all medicines authorised
    in the European Union.
  format: mixed
  id: ema.article-57
  name: EMA Article 57 Authorised Medicines Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ema
  product_url: https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/data-medicines-iso-idmp-standards-post-authorisation/public-data-article-57-database
- category: Product
  description: EMA regulatory source extract from the medic v1.0.1 release
  format: xlsx
  id: medi.ema
  latest_version: v1.0.1
  name: MeDI EMA Extract
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 507869
  product_url: https://github.com/marcello-deluca/medic/releases/download/v1.0.1/ema.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: ema
  warnings:
  - The medic repository returned HTTP 404 when checked on 2026-12-16, so this link
    no longer works.
- category: GraphicalInterface
  description: KLOCD web interface for searching its drug, chemical, gene expression
    dataset, disease, toxicant, literature, patent and organ-on-chip model sub-databases,
    built from PubMed, PubChem, TogoWS, UniChem, DrugBank, ChEMBL, ClinicalTrials.gov,
    AACT, the European Medicines Agency, CTD, NCBI GEO, openFDA and Disease Ontology,
    among other public sources.
  format: http
  id: klocd.portal
  name: KLOCD Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: klocd
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: togows
  - relation_type: prov:hadPrimarySource
    source: unichem
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: ema
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: openfda
  - relation_type: prov:hadPrimarySource
    source: doid
  product_url: http://www.organchip.cn/
- category: Product
  description: Drug indications extracted from US, European, and Japanese regulatory
    sources and mapped to Mondo disease terms, from the v1.4.1 release of the archived
    MATRIX Indication List repository.
  format: xlsx
  id: medi.indication_list
  latest_version: v1.4.1
  name: MATRIX Indication List v1.4.1
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medi
  product_file_size: 2139846
  product_url: https://github.com/everycure-org/matrix-indication-list/releases/download/v1.4.1/indicationList.xlsx
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: dailymed
  - relation_type: prov:wasDerivedFrom
    source: ema
  - relation_type: prov:wasDerivedFrom
    source: pmda
  - relation_type: prov:used
    source: mondo
rrid: SCR_011215
synonyms:
- EMA
---
# European Medicines Agency

The European Medicines Agency publishes regulatory information on medicines
evaluated or monitored at the EU level. Its data products include searchable
medicine pages, downloadable medicine data tables, and public Article 57
authorised-medicine data used by downstream resources.