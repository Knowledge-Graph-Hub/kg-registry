---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.samhsa.gov/data
  label: Substance Abuse and Mental Health Services Administration (SAMHSA)
creation_date: '2026-07-03T00:00:00Z'
description: The National Survey on Drug Use and Health (NSDUH) is an annual survey
  sponsored by the Substance Abuse and Mental Health Services Administration (SAMHSA)
  that provides nationally representative data on the use of tobacco, alcohol, and
  illicit drugs, as well as substance use disorders, mental health, and related behaviors
  among the US civilian, noninstitutionalized population. NSDUH survey variables,
  answer options, and substance categories are widely reused for public health and
  behavioral health analysis.
domains:
- public health
- neuroscience
- mental disorders
homepage_url: https://www.samhsa.gov/data/data-we-collect/nsduh-national-survey-drug-use-and-health
id: nsduh
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: National Survey on Drug Use and Health
products:
- category: GraphicalInterface
  description: The SAMHSA NSDUH landing page, providing survey documentation, methodology,
    questionnaires, and access to public-use data files and reports.
  format: http
  id: nsduh.samhsa-page
  is_public: true
  name: SAMHSA NSDUH data page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nsduh
  product_url: https://www.samhsa.gov/data/data-we-collect/nsduh-national-survey-drug-use-and-health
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
rrid: SCR_007031
---
## Description

The **National Survey on Drug Use and Health (NSDUH)** is SAMHSA's annual
national survey on tobacco, alcohol, and illicit drug use, substance use
disorders, and mental health among the US civilian, noninstitutionalized
population.

In the KG-Registry, NSDUH is recorded as an upstream data source for the
**Rural Resilience KG**, whose substance-use categories and survey variables
are extracted from NSDUH.

## Products

- **SAMHSA NSDUH data page** — the official landing page for NSDUH
  documentation, methodology, and public-use data files.