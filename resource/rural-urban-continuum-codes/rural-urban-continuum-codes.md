---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.ers.usda.gov/contact-us
  label: USDA Economic Research Service
creation_date: '2026-06-18T00:00:00Z'
description: The Rural-Urban Continuum Codes (RUCC) are a classification scheme from
  the USDA Economic Research Service that distinguishes US counties by their metropolitan
  or nonmetropolitan status and degree of urbanization. Metro counties are classified
  by the population size of their metro area, and nonmetro counties are classified
  by degree of urbanization and adjacency to a metro area. The codes provide a county-level
  measure of rurality widely used for socioeconomic and geographic analysis. RUCC
  serves as an upstream source for the Cancer Registry KG, supporting socioeconomic
  and geographic linkage.
domains:
- public health
- agriculture
- social determinants of health
homepage_url: https://www.ers.usda.gov/data-products/rural-urban-continuum-codes
id: rural-urban-continuum-codes
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: Rural-Urban Continuum Codes
products:
- category: GraphicalInterface
  description: USDA ERS Rural-Urban Continuum Codes data product page, providing documentation,
    methodology, and downloadable county-level RUCC datasets.
  format: http
  id: rural-urban-continuum-codes.ers-page
  name: USDA ERS Rural-Urban Continuum Codes data page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rural-urban-continuum-codes
  product_url: https://www.ers.usda.gov/data-products/rural-urban-continuum-codes
- category: Product
  description: Linked neighborhood concentrated disadvantage index (CDI) dataset for
    Louisiana and Kentucky census tracts, enabling socioeconomic analysis of cancer
    incidence patterns and disparities. Demonstrates knowledge graph capability for
    third-party data integration to explain variation in cancer outcomes.
  id: cancer-registry-kg.cdi
  name: Concentrated Disadvantage Index Integration
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cancer-registry-kg
  - relation_type: prov:hadPrimarySource
    source: us-census
  - relation_type: prov:hadPrimarySource
    source: rural-urban-continuum-codes
  product_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8324069/
  warnings:
  - File was not able to be retrieved when checked on 2026-03-30_ HTTP 405 error when
    accessing file
  - File was not able to be retrieved when checked on 2026-03-30_ HTTP 403 error when
    accessing file
- category: GraphProduct
  description: The Rural Resilience KG graph, a cross-domain RDF knowledge graph integrating
    health and justice data for rural resilience. It integrates justice/crime data
    from the National Incident-Based Reporting System (NIBRS), substance-use survey
    data from the National Survey on Drug Use and Health (NSDUH), mental health treatment
    providers from the National Directory of Mental Health Treatment Facilities, county
    rurality classifications from the USDA Rural-Urban Continuum Codes, and US administrative-area
    geography, served via the FRINK/Proto-OKN infrastructure. Distributed by the Proto-OKN
    FRINK platform as an HDT file; the product URL always resolves to the latest release.
  format: hdt
  id: ruralkg.graph
  name: Rural Resilience KG graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ruralkg
  - relation_type: prov:hadPrimarySource
    source: nibrs
  - relation_type: prov:hadPrimarySource
    source: nsduh
  - relation_type: prov:hadPrimarySource
    source: national-directory-mental-health-facilities
  - relation_type: prov:hadPrimarySource
    source: rural-urban-continuum-codes
  product_file_size: 9374918
  product_url: https://apps.okn.us/kgf/ruralkg/latest/export/data.hdt
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: us-census
rrid: SCR_027474
---
## Description

The **Rural-Urban Continuum Codes (RUCC)** are a county-level classification
scheme maintained by the **USDA Economic Research Service (ERS)**. They sort US
counties into a continuum that distinguishes metropolitan from nonmetropolitan
status and captures the degree of urbanization. Metro counties are grouped by
the population size of their metro area, while nonmetro counties are
distinguished by degree of urbanization and whether they are adjacent to a
metro area.

RUCC is a long-standing, widely adopted measure of rurality used in
socioeconomic and geographic research. In the KG-Registry it is recorded as an
upstream source of the **Cancer Registry KG**, where it supports socioeconomic
and geographic linkage of county-level data.

## Products

- **USDA ERS Rural-Urban Continuum Codes data page** — the official ERS data
  product page with documentation, methodology, and downloadable county-level
  RUCC datasets.